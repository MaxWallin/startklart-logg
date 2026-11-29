'''XS punkt 3 (c) kor om efter fix.'''
import json
import os
import sys
import urllib.request

BAS = 'https://startklart.ai'
HAR = os.path.dirname(os.path.abspath(__file__))


def _cookie():
    kod = open(os.path.join(HAR, '..', '..', 'lokal_hemligt', 'pilotkod_e2e.txt')).read().strip()
    data = json.dumps({'kod': kod}).encode('utf-8')
    req = urllib.request.Request(
        BAS + '/api/pilot/kod', data=data,
        headers={'Content-Type': 'application/json'})
    r = urllib.request.urlopen(req, timeout=30)
    sc = r.getheader('Set-Cookie') or ''
    return sc.split(';')[0]


def hamta(cookie, varumarke):
    url = BAS + '/api/produkter/skorsten/modeller?varumarke=' + urllib.parse.quote(varumarke)
    req = urllib.request.Request(url)
    req.add_header('Cookie', cookie)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode('utf-8'))


def main():
    cookie = _cookie()
    import urllib.parse
    for varumarke in ('NVI', 'Schiedel'):
        data = hamta(cookie, varumarke)
        modeller = data.get('modeller', []) if isinstance(data, dict) else data
        print('=== varumarke=%s (%d modeller) ===' % (varumarke, len(modeller)))
        for p in modeller:
            print(' - %s | %s | %s' % (
                p.get('modell', ''), p.get('visningsnamn', ''),
                p.get('en_standard', '')))
    data_nvi = hamta(cookie, 'NVI')
    nvi_modeller = data_nvi.get('modeller', [])
    full_nvi = ' | '.join(
        (p.get('modell', '') or '') + '/' + (p.get('visningsnamn', '') or '')
        for p in nvi_modeller)
    print('full_nvi=%r' % full_nvi)
    assert 'NVI 3000 T450' in full_nvi, 'NVI 3000 T450 saknas'
    assert 'Combi' in full_nvi, 'Combi saknas'

    data_sch = hamta(cookie, 'Schiedel')
    sch = data_sch.get('modeller', [])
    full_s = ' | '.join(
        (p.get('modell', '') or '') + '/' + (p.get('visningsnamn', '') or '')
        for p in sch)
    print('full_s=%r' % full_s)
    assert 'PERMETER 25' not in full_s, 'Permeter 25 i registret'
    assert 'Bet.' not in full_s, 'Bet. i registret'
    assert 'SMOOTH AIR' not in full_s, 'Smooth AIR i registret'
    assert 'PERMETER SMOOTH 150' in full_s, 'Smooth 150 saknas'
    print('(c) OK')


if __name__ == '__main__':
    main()
