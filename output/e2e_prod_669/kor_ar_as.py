'''639d (ar), (as) - rivningens klassning till servern.

(ar) POST /api/rivning/klassificera UTAN cookie: 401.
     MED e2e-cookie: for 5 rader ur fixturen (en fri, en anm, en lov,
     en okand, en med kulturhist) ar svaret identiskt med fixturens
     utdata.
(as) GET /static/js/rivning.js?v=<cacheversion> fran produktionen
     innehaller inte '50.0', 'Rivningslov kr' eller 'Avgift tas ut'
     och innehaller '/api/rivning/klassificera'.
'''
import json
import os
import re
import sys
import urllib.request
import urllib.error

BAS = 'https://startklart.ai'
HAR = os.path.dirname(os.path.abspath(__file__))


def _cookie():
    kod = open(os.path.join(HAR, '..', '..', 'lokal_hemligt',
                             'pilotkod_e2e.txt')).read().strip()
    data = json.dumps({'kod': kod}).encode('utf-8')
    req = urllib.request.Request(
        BAS + '/api/pilot/kod', data=data,
        headers={'Content-Type': 'application/json'})
    r = urllib.request.urlopen(req, timeout=30)
    sc = r.getheader('Set-Cookie') or ''
    return sc.split(';')[0]


def _post(url, body, cookie=None):
    data = json.dumps(body).encode('utf-8')
    req = urllib.request.Request(
        url, data=data, headers={'Content-Type': 'application/json'})
    if cookie:
        req.add_header('Cookie', cookie)
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.read()


def _get(url, cookie=None):
    req = urllib.request.Request(url)
    if cookie:
        req.add_header('Cookie', cookie)
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.read()


def _valj_5_rader(fix):
    val = {'fri': None, 'anm': None, 'lov': None, 'okand': None,
           'kulturhist': None}
    for rad in fix:
        lt = rad.get('legal_type')
        if val[lt] is None and lt in val:
            val[lt] = rad
    for rad in fix:
        if rad.get('kulturhist') and val['kulturhist'] is None:
            val['kulturhist'] = rad
            break
    return [val[k] for k in ('fri', 'anm', 'lov', 'okand', 'kulturhist')]


def main():
    resultat = {}

    print('=== (ar) POST /api/rivning/klassificera ===')
    fix_path = os.path.join(HAR, '..', '..', 'tests', 'fixtures',
                             'rivning_klassning_638.json')
    fix = json.loads(open(fix_path).read())
    print('fixture rader: %d' % len(fix))

    body0 = {'inom': True, 'area': None, 'lovfri': False,
             'kulturhist': False}
    st0, _ = _post(BAS + '/api/rivning/klassificera', body0)
    print('(ar) utan cookie -> %s' % st0)
    assert st0 == 401, '(ar) utan cookie status %s' % st0
    print('(ar) OK: 401 utan cookie')
    resultat['ar_utan_cookie'] = st0

    cookie = _cookie()
    rader = _valj_5_rader(fix)
    assert all(r is not None for r in rader), '(ar) kunde inte valja 5 rader'
    jfr = []
    for r in rader:
        req_body = {'inom': r['inom'], 'area': r['area'],
                    'lovfri': r['lovfri'], 'kulturhist': r['kulturhist']}
        st, body = _post(BAS + '/api/rivning/klassificera', req_body,
                          cookie=cookie)
        assert st == 200, '(ar) status %s body=%s' % (st, body[:200])
        svar = json.loads(body.decode('utf-8'))
        matchar = (svar.get('resultat') == r['legal_type']
                   and svar.get('docs') == r['docs'])
        jfr.append({'in': req_body, 'svar_resultat': svar.get('resultat'),
                    'svar_docs': svar.get('docs'),
                    'facit_legal': r['legal_type'],
                    'facit_docs': r['docs'],
                    'match': matchar})
        assert matchar, '(ar) svar resultat=%s docs=%s != facit legal=%s docs=%s' % (
            svar.get('resultat'), svar.get('docs'), r['legal_type'], r['docs'])
    print('(ar) OK: 5 rader identiska med fixturens utdata')
    resultat['ar_rader'] = jfr

    print('\n=== (as) GET /static/js/rivning.js ===')
    idx_path = os.path.join(HAR, '..', '..', 'static', 'index.html')
    idx_html = open(idx_path, encoding='utf-8').read()
    m = re.search(r"rivning\.js\?v=([^'\"&]+)", idx_html)
    assert m, '(as) hittar ingen rivning.js?v= i lokal index.html'
    v_server = m.group(1)
    print('(as) cacheversion fran lokal main: %s' % v_server)
    st, body = _get(BAS + '/static/js/rivning.js?v=' + v_server)
    assert st == 200, '(as) status %s' % st
    txt = body.decode('utf-8')
    checks = {
        'has_api': '/api/rivning/klassificera' in txt,
        'no_50_0': '50.0' not in txt,
        'no_rivningslov_kr': 'Rivningslov kr' not in txt,
        'no_avgift_tas_ut': 'Avgift tas ut' not in txt,
    }
    print('(as) kontroller: %s' % checks)
    assert all(checks.values()), '(as) misslyckades: %s' % checks
    print('(as) OK: innehaller /api/rivning/klassificera, saknar gamla textstrangarna')
    resultat['as'] = {'cacheversion': v_server, 'bytes': len(body),
                      **checks}

    with open(os.path.join(HAR, 'ar_as_resultat.json'), 'w',
              encoding='utf-8') as f:
        json.dump(resultat, f, ensure_ascii=False, indent=2)
    print('\n=== (ar)-(as) klara ===')


if __name__ == '__main__':
    main()
