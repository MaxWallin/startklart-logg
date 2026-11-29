'''Session 699 BHF (bh): A-matt > 6,0 m valideras pa servern via
/api/eldstad/fasad_forhandsvisning.

Polygon: rektangel 10 x 8 m.
Placement: (2,0 ; 2,0).
Genomforing (9,5 ; 7,0) -> L ca 9,0 m -> 400 "A-m\u00e5ttet f\u00e5r vara h\u00f6gst 6,0 m".
Genomforing (4,0 ; 4,0) -> L ca 2,83 m -> 200.
'''
import json
import os
import ssl
import sys
import urllib.parse
import urllib.request
import urllib.error

BAS = 'https://startklart.ai'
HAR = os.path.dirname(os.path.abspath(__file__))


def _las_kod():
    sti = os.path.join(HAR, '..', '..', 'lokal_hemligt', 'pilotkod_e2e.txt')
    return open(sti).read().strip()


def _login_cookie():
    kod = _las_kod()
    data = json.dumps({'kod': kod}).encode('utf-8')
    req = urllib.request.Request(
        BAS + '/api/pilot/kod', data=data,
        headers={'Content-Type': 'application/json'})
    r = urllib.request.urlopen(req, timeout=30)
    sc = r.getheader('Set-Cookie') or ''
    return sc.split(';')[0]


def _rektangel(l=10.0, b=8.0, x0=674000.0, y0=6590000.0):
    return [
        [x0, y0], [x0 + l, y0], [x0 + l, y0 + b], [x0, y0 + b],
    ]


def _anropa(cookie, placement, genomforing):
    poly = _rektangel()
    fields = [
        ('kommun_kod', '0160'),
        ('beteckning', 'LAH\u00c4LL 12:9'),
        ('rokkanal_typ', 'invandig'),
        ('polygon_json', json.dumps(poly)),
        ('placement_x', str(placement[0]).replace('.', ',')),
        ('placement_y', str(placement[1]).replace('.', ',')),
        ('takform', 'sadeltak'),
        ('vagghojd_m', '2,7'),
        ('taklutning_grader', '27'),
        ('genomforing_x', str(genomforing[0]).replace('.', ',')),
        ('genomforing_y', str(genomforing[1]).replace('.', ',')),
    ]
    body = '&'.join(
        urllib.parse.quote(k, safe='') + '='
        + urllib.parse.quote(v, safe='')
        for k, v in fields
    ).encode('ascii')
    req = urllib.request.Request(
        BAS + '/api/eldstad/fasad_forhandsvisning', data=body)
    req.add_header('Content-Type',
                    'application/x-www-form-urlencoded')
    req.add_header('Cookie', cookie)
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.getcode(), json.loads(r.read().decode('utf-8'))
    except urllib.error.HTTPError as e:
        rad = e.read().decode('utf-8', errors='replace')
        try:
            data = json.loads(rad)
        except Exception:
            data = {'detail': rad}
        return e.code, data


def main():
    cookie = _login_cookie()
    utfall = {}

    kod_over, data_over = _anropa(
        cookie, placement=(2.0, 2.0), genomforing=(9.5, 7.0))
    utfall['over_6m'] = {
        'status': kod_over,
        'detail': data_over.get('detail') if isinstance(data_over, dict)
        else None,
    }
    print('(bh) over 6m: status=%s detail=%r' % (
        kod_over, utfall['over_6m']['detail']))
    forvantat_detail = 'A-m\u00e5ttet f\u00e5r vara h\u00f6gst 6,0 m'
    if kod_over != 400 or utfall['over_6m']['detail'] != forvantat_detail:
        print('(bh) FEL: forvantat 400 + "%s"' % forvantat_detail)
        sys.exit(1)
    print('(bh) OK: 400 + ratt text')

    kod_under, data_under = _anropa(
        cookie, placement=(2.0, 2.0), genomforing=(4.0, 4.0))
    utfall['under_6m'] = {
        'status': kod_under,
        'a_matt_m': data_under.get('a_matt_m') if isinstance(data_under, dict)
        else None,
    }
    print('(bh) under 6m: status=%s a_matt_m=%s' % (
        kod_under, utfall['under_6m']['a_matt_m']))
    if kod_under != 200:
        print('(bh) FEL: forvantat 200')
        sys.exit(1)
    print('(bh) OK: 200')

    med = os.path.join(HAR, 'bh_resultat.json')
    with open(med, 'w') as f:
        json.dump(utfall, f, indent=2)
    print('SKREV ' + med)


if __name__ == '__main__':
    main()
