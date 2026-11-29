'''Probe for lamplig (px, py, gx, gy) som ger fall 1 (o) och fall 2 (p)
med a_matt_m ~ 1.5 for produktionen.'''
import json
import os
import sys
import urllib.parse
import urllib.request

BAS = 'https://startklart.ai'
HAR = os.path.dirname(os.path.abspath(__file__))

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


def _preview(cookie, px, py, gx, gy):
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
        ('skorsten_bredd_m', '0,25'),
        ('sk_produkt_id', NVI3000_ID),
        ('genomforing_x', str(gx)),
        ('genomforing_y', str(gy)),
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


def main():
    cookie = _login_cookie()
    tester = [
        ('px=2.0 py=3.0 gx=2.0 gy=4.5', 2.0, 3.0, 2.0, 4.5),
        ('px=2.0 py=4.5 gx=2.0 gy=3.0', 2.0, 4.5, 2.0, 3.0),
        ('px=2.0 py=3.0 gx=2.0 gy=1.5', 2.0, 3.0, 2.0, 1.5),
        ('px=2.0 py=3.0 gx=3.5 gy=3.0', 2.0, 3.0, 3.5, 3.0),
        ('px=3.0 py=3.0 gx=1.5 gy=3.0', 3.0, 3.0, 1.5, 3.0),
    ]
    for namn, px, py, gx, gy in tester:
        pv = _preview(cookie, px, py, gx, gy)
        m = pv.get('meta', {})
        print(namn, '-> fall=%s a_matt=%s topp=%.2f over_tak=%s over_nock=%s'
              ' skorsten_x=%s skorsten_y=%s' % (
                  m.get('nvi_fall'), m.get('a_matt_m'),
                  float(m.get('skorsten_topp_m', 0)),
                  m.get('skorsten_over_takbelaggning_m'),
                  m.get('skorsten_over_nock_m'),
                  m.get('skorsten_x_m'),
                  m.get('skorsten_y_m')))


if __name__ == '__main__':
    main()
