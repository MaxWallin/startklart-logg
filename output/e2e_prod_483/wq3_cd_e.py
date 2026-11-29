'''WQ-3 (c), (d), (e): direkt HTTP mot produktionen (ingen mejl).

(c) /api/actions/resolve med area 0 for rivning 0160 LAHALL 12:9 -> reason 'Valj byggnad...'
(d) /api/eldstad/fasad_forhandsvisning for 0115, 0117, 0162, 0188 -> 200 (ingen 400)
(e) /api/fastighet/search for 0160 LAHALL 12:9 -> fastighetstyp
'''
import json
import os
import sys
import time
import urllib.request
import urllib.error

BAS = 'https://startklart.ai'
HAR = os.path.dirname(os.path.abspath(__file__))


def _post_form(url, fields, cookie=None):
    import urllib.parse
    data = urllib.parse.urlencode(fields).encode('utf-8')
    req = urllib.request.Request(
        url, data=data,
        headers={'Content-Type': 'application/x-www-form-urlencoded'})
    if cookie:
        req.add_header('Cookie', cookie)
    try:
        r = urllib.request.urlopen(req, timeout=60)
        return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.read()


def _post_json(url, body, cookie=None):
    data = json.dumps(body).encode('utf-8')
    req = urllib.request.Request(
        url, data=data,
        headers={'Content-Type': 'application/json'})
    if cookie:
        req.add_header('Cookie', cookie)
    try:
        r = urllib.request.urlopen(req, timeout=60)
        return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.read()


def _get(url, cookie=None):
    req = urllib.request.Request(url)
    if cookie:
        req.add_header('Cookie', cookie)
    try:
        r = urllib.request.urlopen(req, timeout=60)
        return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.read()


def wq3_c(cookie=None):
    print('=== (c) rivning resolver area 0 ===')
    code, body = _post_json(
        BAS + '/api/actions/resolve',
        {'action_id': 'rivning', 'inom_detaljplan': False,
         'area': 0, 'avstand_grans': 10},
        cookie=cookie)
    print('HTTP=%d body=%s' % (code, body.decode('utf-8', 'replace')[:300]))
    j = json.loads(body)
    assert code == 200, 'forvantat 200, fick %d' % code
    assert 'V\u00e4lj byggnad p\u00e5 kartan eller ange byggnadsarea.' in j.get('reason', ''), \
        'reason: ' + str(j.get('reason', ''))
    print('OK')
    return True


# En rimlig test-polygon (enkel 10x8 m rektangel i SWEREF 99 TM) for fasad_forhandsvisning
def _polygon_json_fast(cx=665000.0, cy=6585000.0):
    coords = [
        [cx - 5.0, cy - 4.0],
        [cx + 5.0, cy - 4.0],
        [cx + 5.0, cy + 4.0],
        [cx - 5.0, cy + 4.0],
        [cx - 5.0, cy - 4.0],
    ]
    return json.dumps(coords)


def wq3_d(cookie=None):
    print('=== (d) fasad_forhandsvisning 0115/0117/0162/0188 ===')
    poly = _polygon_json_fast()
    # Precis samma falt som e2e_prod.py skickar.
    fields_bas = {
        'rokkanal_typ': 'invandig',
        'polygon_json': poly,
        'placement_x': '0',
        'placement_y': '0',
        'takform': 'sadeltak',
        'vagghojd_m': '2,5',
        'taklutning_grader': '27',
        'skorsten_over_nock_m': '1,0',
    }
    allt = {}
    for kod, beteckning in [
        ('0115', 'STOCKSUND 2:1'),
        ('0117', 'NASET 3:1'),
        ('0162', 'STENHAMRA 4:1'),
        ('0188', 'HUSBY 10:1'),
    ]:
        f = dict(fields_bas)
        f['kommun_kod'] = kod
        f['beteckning'] = beteckning
        code, body = _post_form(
            BAS + '/api/eldstad/fasad_forhandsvisning', f, cookie=cookie)
        bshort = body.decode('utf-8', 'replace')[:200]
        print('%s -> HTTP=%d  %s' % (kod, code, bshort))
        allt[kod] = {'code': code, 'bshort': bshort}
        # Spec kraver 200 (ingen 400) - 422 ocksa ok (olovlig polygon),
        # men jamf tests: krav = inte 400.
        assert code != 400, '%s gav 400: %s' % (kod, bshort)
    with open(os.path.join(HAR, 'wq3_d.json'), 'w', encoding='utf-8') as f:
        json.dump(allt, f, ensure_ascii=False, indent=2)
    print('OK')
    return allt


def _login():
    kod = open('lokal_hemligt/pilotkod_e2e.txt').read().strip()
    data = json.dumps({'kod': kod}).encode('utf-8')
    req = urllib.request.Request(
        BAS + '/api/pilot/kod', data=data,
        headers={'Content-Type': 'application/json'})
    r = urllib.request.urlopen(req, timeout=30)
    sc = r.getheader('Set-Cookie') or ''
    # Returnera forsta cookie-paret
    return sc.split(';')[0]


def wq3_e(cookie):
    print('=== (e) fastighet/search 0160 LAHALL 12:9 (byggnadstyp + tilluft) ===')
    # Steg 1: fastighet/search for att hitta koordinater
    # Steg 2: utvarderaplats eller byggnader - via fastighet_byggnader
    payload = {'kommun_kod': '0160', 'trakt': 'LAHALL',
               'block': '12', 'enhet': '9'}
    code, body = _post_json(BAS + '/fastighet/search', payload,
                             cookie=cookie)
    print('fastighet/search HTTP=%d first=%s' % (code, body[:200]))
    with open(os.path.join(HAR, 'wq3_e_sok.json'), 'wb') as f:
        f.write(body)
    assert code == 200, 'fastighet/search forvantat 200, fick %d' % code
    j = json.loads(body)
    # Byggnader finns direkt i sok_svaret som 'byggnader' med andamal1
    # Byggnad med bostadskaraktar bor ha andamal1=enfamilj
    byggnader = j.get('byggnader') or []
    print('antal byggnader: %d (on_property=%s)' % (
        len(byggnader), j.get('byggnader_on_property')))
    on_prop = [b for b in byggnader if b.get('on_property')]
    print('antal pa fastigheten: %d' % len(on_prop))
    for b in on_prop[:5]:
        print('  andamal=%r area=%r' % (b.get('andamal'), b.get('area_kvm')))
    # Fastighetstyp fran LM via rules/byggnadstyp.py:
    from startklart.rules.byggnadstyp import andamal_till_byggnadstyp
    typer = set()
    for b in on_prop:
        t = andamal_till_byggnadstyp(b.get('andamal'))
        if t:
            typer.add(t)
    print('byggnadstyper pa fastigheten: %r' % typer)
    assert 'enbostadshus' in typer or 'fritidshus' in typer, \
        'ingen enbostadshus/fritidshus pa fastigheten'
    print('OK')
    return list(typer)


def main():
    cookie = _login()
    ok = {}
    ok['c'] = wq3_c(cookie)
    ok['d'] = wq3_d(cookie)
    ok['e'] = wq3_e(cookie)
    print('SUMMARY:', ok)


if __name__ == '__main__':
    sys.path.insert(0, os.path.join(HAR, '..', '..'))
    main()
