'''ABB punkt 1 (requests direkt) + punkt 2 (robots.txt, CORS).'''
import json
import urllib.error
import urllib.request

BAS = 'https://startklart.ai'


def main():
    print('=== ABB.1 ===')
    r = urllib.request.urlopen(BAS + '/', timeout=30)
    html = r.read().decode('utf-8')
    print('GET / status=%s bytes=%d' % (r.status, len(html)))
    assert r.status == 200
    has_pilot = 'pilot' in html.lower()
    print('pilot-keyword=%s' % has_pilot)

    data = json.dumps({'kod': 'FELKOD_12345'}).encode()
    req = urllib.request.Request(
        BAS + '/api/pilot/kod', data=data,
        headers={'Content-Type': 'application/json'})
    try:
        urllib.request.urlopen(req, timeout=30)
        print('POST /api/pilot/kod felkod: INGEN fel (OJ)')
    except urllib.error.HTTPError as e:
        print('POST /api/pilot/kod felkod: %d' % e.code)
        assert e.code == 401

    req = urllib.request.Request(
        BAS + '/api/generate/eldstad', data=b'', method='POST')
    try:
        urllib.request.urlopen(req, timeout=30)
        print('POST /api/generate/eldstad utan cookie: INGEN fel (OJ)')
    except urllib.error.HTTPError as e:
        print('POST /api/generate/eldstad utan cookie: %d' % e.code)
        assert e.code == 401

    print('\n=== ABB.2 ===')
    r = urllib.request.urlopen(BAS + '/robots.txt', timeout=30)
    txt = r.read().decode('utf-8')
    ct = r.getheader('Content-Type') or ''
    print('GET /robots.txt status=%s CT=%s bytes=%d' % (r.status, ct, len(txt)))
    print(repr(txt))
    assert r.status == 200
    assert 'text/plain' in ct
    assert txt == 'User-agent: *\nDisallow: /\n'
    print('robots.txt OK')

    req = urllib.request.Request(BAS + '/health', method='OPTIONS')
    req.add_header('Origin', 'https://startklart.ai')
    req.add_header('Access-Control-Request-Method', 'GET')
    try:
        r = urllib.request.urlopen(req, timeout=30)
        aco = r.getheader('Access-Control-Allow-Origin')
        print('OPTIONS /health startklart.ai: status=%s aco=%s' % (r.status, aco))
    except urllib.error.HTTPError as e:
        aco = e.headers.get('Access-Control-Allow-Origin')
        print('OPTIONS /health startklart.ai: HTTP %d aco=%s' % (e.code, aco))
    assert aco == 'https://startklart.ai'

    req = urllib.request.Request(BAS + '/health', method='OPTIONS')
    req.add_header('Origin', 'https://evil.example')
    req.add_header('Access-Control-Request-Method', 'GET')
    try:
        r = urllib.request.urlopen(req, timeout=30)
        aco2 = r.getheader('Access-Control-Allow-Origin')
        print('OPTIONS /health evil: status=%s aco=%s' % (r.status, aco2))
    except urllib.error.HTTPError as e:
        aco2 = e.headers.get('Access-Control-Allow-Origin')
        print('OPTIONS /health evil: HTTP %d aco=%s' % (e.code, aco2))
    assert not aco2, 'evil fick aco: %s' % aco2
    print('CORS OK')


if __name__ == '__main__':
    main()
