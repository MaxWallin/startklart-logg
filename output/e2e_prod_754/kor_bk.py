'''Session 754 BNG (bk): /api/actions/kommunkrav/<kod> ska svara 200
(inte 422) for de 6 nya Fas B-kommunerna: 0184, 0380, 0183, 0139,
0187, 0191.
'''
import json
import os
import urllib.request
import urllib.error

BAS = 'https://startklart.ai'
HAR = os.path.dirname(os.path.abspath(__file__))

NYA_FAS_B = ['0184', '0380', '0183', '0139', '0187', '0191']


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


def main():
    cookie = _login_cookie()
    utfall = {}
    ok = True
    for kod in NYA_FAS_B:
        url = BAS + '/api/actions/kommunkrav/' + kod
        req = urllib.request.Request(url)
        req.add_header('Cookie', cookie)
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                status = r.status
                body = r.read().decode('utf-8')
                j = json.loads(body)
                utfall[kod] = {
                    'status': status,
                    'namn': j.get('namn'),
                    'har_fasad': 'fasadritning_niva_per_rokkanal' in j,
                    'bytes': len(body),
                }
                print('(bk) %s: status=%d namn=%s bytes=%d' % (
                    kod, status, j.get('namn'), len(body)))
        except urllib.error.HTTPError as e:
            body = e.read().decode('utf-8', 'replace')[:200]
            utfall[kod] = {'status': e.code, 'body': body}
            print('(bk) %s: status=%d FEL: %s' % (kod, e.code, body))
            ok = False

    med = os.path.join(HAR, 'bk_resultat.json')
    with open(med, 'w') as f:
        json.dump(utfall, f, indent=2, ensure_ascii=False)
    print('SKREV ' + med)

    for kod, info in utfall.items():
        if info['status'] != 200:
            print('(bk) %s FEL: status=%d (forvantat 200)' % (
                kod, info['status']))
            ok = False

    print('(bk) OK' if ok else '(bk) NEJ')


if __name__ == '__main__':
    main()
