'''679 (bc) GET /api/actions/kommunkrav/0160, /2321 och /2580 med e2e-cookie:
200 och json == {}.
(bd) GET /api/actions/kommunkrav/_grund: 404.
'''
import json
import os
import urllib.error
import urllib.request

BAS = 'https://startklart.ai'
HAR = os.path.dirname(os.path.abspath(__file__))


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


def _get(url, cookie=None):
    headers = {}
    if cookie:
        headers['Cookie'] = cookie
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=30) as svar:
            return svar.status, svar.read().decode('utf-8')
    except urllib.error.HTTPError as fel:
        return fel.code, fel.read().decode('utf-8')


def main():
    cookie = _login_cookie()
    print('login ok')

    print('=== (bc) GET /api/actions/kommunkrav/<kod> == {} ===')
    resultat_bc = {}
    for kod in ('0160', '2321', '2580'):
        url = BAS + '/api/actions/kommunkrav/' + kod
        st, body = _get(url, cookie)
        data = json.loads(body) if st == 200 else None
        resultat_bc[kod] = {'status': st, 'json': data}
        assert st == 200, '(bc) %s status=%s' % (kod, st)
        assert data == {}, '(bc) %s json != {}: %r' % (kod, data)
        print('(bc) %s OK: status=200 json={}' % kod)

    print()
    print('=== (bd) GET /api/actions/kommunkrav/_grund -> 404 ===')
    url = BAS + '/api/actions/kommunkrav/_grund'
    st, body = _get(url, cookie)
    resultat_bd = {'status': st}
    assert st == 404, '(bd) status=%s (forvantat 404)' % st
    print('(bd) OK: status=404')

    resultat = {'bc': resultat_bc, 'bd': resultat_bd}
    with open(os.path.join(HAR, 'bc_bd_resultat.json'), 'w', encoding='utf-8') as f:
        json.dump(resultat, f, ensure_ascii=False, indent=2)
    print()
    print('(bc)+(bd) klara, sparat i bc_bd_resultat.json')


if __name__ == '__main__':
    main()
