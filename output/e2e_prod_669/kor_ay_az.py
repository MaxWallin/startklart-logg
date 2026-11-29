'''669: (ay) Med e2e-cookie: POST /api/eldstad/fasad_forhandsvisning for
0160 LAHALL 12:9 ny skorsten over nock och under nock; meta innehaller
bfs_skorsten_rad och mynning_rad; texterna ar lika med
tests/fixtures/fasad_text_666.json for motsvarande fall; (b) mynning_rad
innehaller "NVI 3000".

(az) Serverad static/js/eldstad.js (?v=20261127i) saknar "BFS 2024",
"NVI 3000", "Premodul", "4 kap. 16".
'''
import json
import os
import sys
import urllib.parse
import urllib.request

BAS = 'https://startklart.ai'
HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, '..', '..'))

from startklart.rules.fasad_text import bygg_fasad_texter  # noqa: E402

CACHEVERSION = '20261127i'

NVI3000_ID = '5d2268ef-2d06-467a-b86d-269decc8b6a1'

_LAHALL_SW = [
    [674206.87, 6591241.42], [674206.96, 6591240.79],
    [674206.34, 6591239.72], [674206.66, 6591238.13],
    [674207.61, 6591237.46], [674208.36, 6591233.28],
    [674207.79, 6591232.32], [674208.17, 6591230.71],
    [674209.15, 6591229.98], [674209.32, 6591229.24],
    [674216.95, 6591230.81], [674214.53, 6591242.91],
]


def _login_cookie():
    kod = open(os.path.join(HAR, '..', '..', 'lokal_hemligt',
                            'pilotkod_e2e.txt')).read().strip()
    data = json.dumps({'kod': kod}).encode('utf-8')
    req = urllib.request.Request(
        BAS + '/api/pilot/kod', data=data,
        headers={'Content-Type': 'application/json'})
    r = urllib.request.urlopen(req, timeout=30)
    sc = r.getheader('Set-Cookie') or ''
    return sc.split(';')[0]


def _preview(cookie, placement_x, placement_y,
             genomforing_x, genomforing_y):
    fields = [
        ('kommun_kod', '0160'),
        ('beteckning', 'LAH\u00c4LL 12:9'),
        ('rokkanal_typ', 'invandig'),
        ('polygon_json', json.dumps(_LAHALL_SW)),
        ('placement_x', str(placement_x)),
        ('placement_y', str(placement_y)),
        ('takform', 'sadeltak'),
        ('vagghojd_m', '2,70'),
        ('taklutning_grader', '27'),
        ('nockhojd_m', '4,92'),
        ('skorsten_bredd_m', '0,25'),
        ('sk_produkt_id', NVI3000_ID),
        ('genomforing_x', str(genomforing_x)),
        ('genomforing_y', str(genomforing_y)),
    ]
    body = '&'.join(
        urllib.parse.quote(k, safe='') + '=' + urllib.parse.quote(v, safe='')
        for k, v in fields
    ).encode('ascii')
    req = urllib.request.Request(
        BAS + '/api/eldstad/fasad_forhandsvisning', data=body)
    req.add_header('Content-Type',
                   'application/x-www-form-urlencoded')
    req.add_header('Cookie', cookie)
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode('utf-8'))


def _get(url, cookie=None):
    req = urllib.request.Request(url)
    if cookie:
        req.add_header('Cookie', cookie)
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.status, r.read()


def _hitta_fixture(fixture, rokkanal_typ, hojd, fall, over_nock):
    for post in fixture:
        inp = post['in']
        if inp['rokkanal_typ'] != rokkanal_typ:
            continue
        if inp.get('hojd') is None or inp.get('fall') is None:
            continue
        if inp.get('topp') is None or inp.get('nock') is None:
            continue
        if abs(float(inp['hojd']) - float(hojd)) > 0.001:
            continue
        if int(inp['fall']) != int(fall):
            continue
        fixture_over_nock = float(inp['topp']) > float(inp['nock'])
        if fixture_over_nock != over_nock:
            continue
        return post
    return None


def main():
    print('\n=== (ay) POST /api/eldstad/fasad_forhandsvisning: '
          'ny skorsten over/under nock ===')

    cookie = _login_cookie()
    print('(ay) login ok')

    fixt_sok = os.path.join(HAR, '..', '..', 'tests', 'fixtures',
                            'fasad_text_666.json')
    fixture = json.load(open(fixt_sok, 'r', encoding='utf-8'))
    assert isinstance(fixture, list) and len(fixture) > 0

    scenarier = [
        ('over_nock', 6.2, 2.5, 6.2, 4.0),
        ('under_nock', 3.0, 3.0, 1.5, 3.0),
    ]
    ay_resultat = []
    for namn, px, py, gx, gy in scenarier:
        sv = _preview(cookie, px, py, gx, gy)
        meta = sv.get('meta', {})
        hojd = meta.get('nvi_min_over_taktackning_m')
        fall = meta.get('nvi_fall')
        topp = meta.get('skorsten_topp_m')
        nock = meta.get('nockhojd_m')
        print('(ay.%s) meta: hojd=%s fall=%s topp=%s nock=%s' % (
            namn, hojd, fall, topp, nock))
        assert meta.get('bfs_skorsten_rad'), (
            '(ay.%s) bfs_skorsten_rad saknas' % namn)
        assert 'bfs_skorsten_rad' in meta, (
            '(ay.%s) bfs_skorsten_rad nyckel saknas' % namn)
        assert 'mynning_rad' in meta, (
            '(ay.%s) mynning_rad nyckel saknas' % namn)
        forvantade = bygg_fasad_texter('invandig', hojd, fall, topp, nock)
        for nyckel in ('bfs_skorsten_rad', 'bfs_varning_ny',
                       'bfs_krav_befintlig', 'bfs_varning_befintlig',
                       'mynning_rad'):
            assert meta.get(nyckel) == forvantade[nyckel], (
                '(ay.%s) %s mismatch: server=%r local=%r' % (
                    namn, nyckel, meta.get(nyckel), forvantade[nyckel]))
        over_nock = float(topp) > float(nock)
        print('(ay.%s) OK: texter matchar bygg_fasad_texter, over_nock=%s'
              % (namn, over_nock))
        fix = _hitta_fixture(fixture, 'invandig', hojd, fall, over_nock)
        if fix:
            for nyckel in ('bfs_skorsten_rad', 'bfs_varning_ny',
                           'bfs_krav_befintlig',
                           'bfs_varning_befintlig',
                           'mynning_rad'):
                assert meta.get(nyckel) == fix['texter'][nyckel], (
                    '(ay.%s) %s != fixturrad %s' % (
                        namn, nyckel, fix['namn']))
            print('(ay.%s) OK: texter matchar fixturrad %s'
                  % (namn, fix['namn']))
        else:
            print('(ay.%s) INGEN fixturrad for hojd=%s fall=%s over_nock=%s'
                  ' (inte krav)' % (namn, hojd, fall, over_nock))
        ay_resultat.append({
            'namn': namn, 'hojd': hojd, 'fall': fall, 'topp': topp,
            'nock': nock, 'over_nock': over_nock,
            'bfs_skorsten_rad': meta.get('bfs_skorsten_rad'),
            'mynning_rad': meta.get('mynning_rad'),
            'fixtur_namn': fix['namn'] if fix else None,
        })

    over = ay_resultat[0]
    under = ay_resultat[1]
    assert over['over_nock'] is True, '(ay a) forvantat over nock'
    assert under['over_nock'] is False, '(ay b) forvantat under nock'
    assert under['mynning_rad'] and 'NVI 3000' in under['mynning_rad'], (
        '(ay b) mynning_rad saknar NVI 3000: %r' % under['mynning_rad'])
    print('(ay) OK: (a) over nock, (b) under nock mynning_rad har "NVI 3000"')

    print('\n=== (az) serverad eldstad.js saknar BFS/NVI/Premodul-strangar ===')
    st_js, b_js = _get(BAS + '/js/eldstad.js?v=' + CACHEVERSION)
    assert st_js == 200
    js = b_js.decode('utf-8')
    for forbjuden in ('BFS 2024', 'NVI 3000', 'Premodul', '4 kap. 16'):
        assert forbjuden not in js, (
            '(az) eldstad.js innehaller forbjuden %r' % forbjuden)
    print('(az) OK: eldstad.js saknar "BFS 2024", "NVI 3000", "Premodul",'
          ' "4 kap. 16"')

    out = {
        'ay': ay_resultat,
        'az': 'OK',
    }
    with open(os.path.join(HAR, 'ay_az_resultat.json'), 'w',
              encoding='utf-8') as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    print('\n(ay)+(az) klara, sparat i ay_az_resultat.json')


if __name__ == '__main__':
    main()
