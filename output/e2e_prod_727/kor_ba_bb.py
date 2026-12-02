'''672 (ba) POST /api/eldstad/fasadval utan pilotcookie = 401; med e2e-cookie
for 0115 och 2321 och varje rokkanal (invandig, utanpaliggande, befintlig)
= raden i tests/fixtures/fasadniva_670.json.
(bb) Serverad static/js/eldstad.js (?v=20261128a) saknar 'niva_per_rokkanal',
'fasadritning_niva' och 'Kommunen beg'.
'''
import json
import os
import sys
import urllib.error
import urllib.request

BAS = 'https://startklart.ai'
HAR = os.path.dirname(os.path.abspath(__file__))
CACHEVERSION = '20261128a'


def _login_cookie():
    kod = open(os.path.join(HAR, '..', '..', 'lokal_hemligt',
                             'pilotkod_e2e.txt')).read().strip()
    data = json.dumps({'kod': kod}).encode('utf-8')
    req = urllib.request.Request(
        BAS + '/api/pilot/kod',
        data=data,
        headers={'Content-Type': 'application/json'},
    )
    r = urllib.request.urlopen(req, timeout=30)
    sc = r.getheader('Set-Cookie') or ''
    return sc.split(';')[0]


def _post_fasadval(cookie, kommun_kod, rokkanal_typ):
    data = json.dumps({
        'kommun_kod': kommun_kod,
        'rokkanal_typ': rokkanal_typ,
    }).encode('utf-8')
    req = urllib.request.Request(
        BAS + '/api/eldstad/fasadval',
        data=data,
        headers={'Content-Type': 'application/json', 'Cookie': cookie},
    )
    with urllib.request.urlopen(req, timeout=30) as svar:
        return svar.status, json.loads(svar.read().decode('utf-8'))


def _post_fasadval_utan_cookie(kommun_kod, rokkanal_typ):
    data = json.dumps({
        'kommun_kod': kommun_kod,
        'rokkanal_typ': rokkanal_typ,
    }).encode('utf-8')
    req = urllib.request.Request(
        BAS + '/api/eldstad/fasadval',
        data=data,
        headers={'Content-Type': 'application/json'},
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as svar:
            return svar.status
    except urllib.error.HTTPError as fel:
        return fel.code


def _get(url):
    req = urllib.request.Request(url)
    with urllib.request.urlopen(req, timeout=30) as svar:
        return svar.status, svar.read().decode('utf-8')


def main():
    print('=== (ba) POST /api/eldstad/fasadval ===')
    status_utan = _post_fasadval_utan_cookie('0115', 'invandig')
    assert status_utan == 401, '(ba) utan cookie ej 401: %s' % status_utan
    print('(ba) utan cookie -> 401 OK')

    cookie = _login_cookie()
    print('(ba) login ok')

    fixture_fil = os.path.join(HAR, '..', '..', 'tests', 'fixtures',
                               'fasadniva_670.json')
    fixture = json.load(open(fixture_fil, encoding='utf-8'))
    index = {}
    for rad in fixture:
        index[(rad['kommun_kod'], rad['rokkanal_typ'])] = rad

    resultat_ba = []
    for kommun_kod in ('0115', '2321'):
        for rokkanal_typ in ('invandig', 'utanpaliggande', 'befintlig'):
            status, data = _post_fasadval(cookie, kommun_kod, rokkanal_typ)
            vantat = index[(kommun_kod, rokkanal_typ)]
            avvikelser = []
            for nyckel in ('visa_fasad', 'fasad_kravs', 'hint_text'):
                om_v = vantat.get(nyckel)
                om_s = data.get(nyckel)
                if om_v != om_s:
                    avvikelser.append('%s: v=%r s=%r' % (nyckel, om_v, om_s))
            rad_resultat = {
                'kommun_kod': kommun_kod,
                'rokkanal_typ': rokkanal_typ,
                'status': status,
                'visa_fasad': data.get('visa_fasad'),
                'fasad_kravs': data.get('fasad_kravs'),
                'hint_text_lika': not avvikelser,
                'avvikelser': avvikelser,
            }
            resultat_ba.append(rad_resultat)
            assert status == 200, '(ba) %s %s status=%s' % (
                kommun_kod, rokkanal_typ, status)
            assert not avvikelser, '(ba) %s %s avvikelser: %s' % (
                kommun_kod, rokkanal_typ, avvikelser)
            print('(ba) %s %s OK: visa_fasad=%s fasad_kravs=%s' % (
                kommun_kod, rokkanal_typ,
                data.get('visa_fasad'), data.get('fasad_kravs')))

    print()
    print('=== (bb) serverad eldstad.js saknar niva_per_rokkanal/fasadritning_niva/Kommunen beg ===')
    url = BAS + '/js/eldstad.js?v=' + CACHEVERSION
    st, body = _get(url)
    assert st == 200, '(bb) eldstad.js status=%s' % st
    forbjudna = ['niva_per_rokkanal', 'fasadritning_niva', 'Kommunen beg']
    funna = [s for s in forbjudna if s in body]
    assert not funna, '(bb) forbjuden strang i eldstad.js: %s' % funna
    print('(bb) OK: saknar %s (bytes=%d)' % (forbjudna, len(body)))

    resultat = {
        'ba': resultat_ba,
        'bb': {
            'cacheversion': CACHEVERSION,
            'bytes': len(body),
            'saknar': forbjudna,
        },
    }
    with open(os.path.join(HAR, 'ba_bb_resultat.json'), 'w', encoding='utf-8') as f:
        json.dump(resultat, f, ensure_ascii=False, indent=2)
    print()
    print('(ba)+(bb) klara, sparat i ba_bb_resultat.json')


if __name__ == '__main__':
    main()
