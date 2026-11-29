'''Probe for (m): hitta placement som ger cc skorsten-nock ~ 3,66 m, fall 2.'''
import json
import os
import sys
import urllib.parse
import urllib.request

BAS = 'https://startklart.ai'
HAR = os.path.dirname(os.path.abspath(__file__))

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


def _preview(cookie, px, py):
    fields = [
        ('kommun_kod', '0160'),
        ('beteckning', 'LAH\u00c4LL 12:9'),
        ('rokkanal_typ', 'invandig'),
        ('polygon_json', json.dumps(_LAHALL_SW)),
        ('placement_x', str(px)),
        ('placement_y', str(py)),
        ('takform', 'sadeltak'),
        ('vagghojd_m', '2,70'),
        ('taklutning_grader', '27'),
        ('nockhojd_m', '4,92'),
    ]
    body = '&'.join(
        urllib.parse.quote(k, safe='') + '=' + urllib.parse.quote(v, safe='')
        for k, v in fields
    ).encode('ascii')
    req = urllib.request.Request(
        BAS + '/api/eldstad/fasad_forhandsvisning', data=body)
    req.add_header('Content-Type', 'application/x-www-form-urlencoded')
    req.add_header('Cookie', cookie)
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode('utf-8'))


def main():
    cookie = _login_cookie()
    kandidater = []
    for px in (2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0):
        for py in (0.3, 0.7, 1.0, 1.5, 2.0, 2.5, 3.0):
            try:
                r = _preview(cookie, px, py)
                m = r.get('meta', {}) or {}
                cc = m.get('avstand_cc_nock_m')
                fall = m.get('nvi_fall')
                topp = m.get('skorsten_topp_m')
                over_tak = m.get('skorsten_over_takbelaggning_m')
                nock = m.get('nockhojd_m')
                if cc is None:
                    continue
                print('px=%s py=%s fall=%s cc=%s topp=%s over_tak=%s nock=%s'
                      % (px, py, fall, cc, topp, over_tak, nock))
                if fall == 2 and 3.5 <= float(cc) <= 3.85:
                    kandidater.append(
                        (abs(float(cc) - 3.66), px, py, cc, topp, over_tak,
                         nock, fall))
            except Exception as exc:
                print('px=%s py=%s FEL %s' % (px, py, exc))
    kandidater.sort()
    print('\nkandidater (narmast 3,66):')
    for k in kandidater[:5]:
        print(k)
    if kandidater:
        print('\nBAST:', kandidater[0])


if __name__ == '__main__':
    main()
