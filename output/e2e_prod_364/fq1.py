import urllib.request
import urllib.error
import json

BAS = 'https://startklart.ai'


def hamta(url, data=None, cookies=None):
    req = urllib.request.Request(url)
    if cookies:
        req.add_header('Cookie', cookies)
    if data is not None:
        req.add_header('Content-Type', 'application/json')
        payload = json.dumps(data).encode('utf-8')
    else:
        payload = None
    try:
        resp = urllib.request.urlopen(req, data=payload, timeout=20)
        return resp.status, resp.read().decode('utf-8', 'replace')
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode('utf-8', 'replace')


status, body = hamta(BAS + '/')
print('GET /', status, 'pilotruta=', 'pilotkod' in body.lower() or 'pilot' in body.lower())
print('innehall-kortfattat:', body[:120].replace('\n', ' '))

status, body = hamta(BAS + '/api/pilot/kod', data={'kod': 'FEL-KOD-123'})
print('POST /api/pilot/kod FELKOD ->', status, 'kort:', body[:120])

status, body = hamta(BAS + '/api/generate/eldstad', data={})
print('POST /api/generate/eldstad utan cookie ->', status)
