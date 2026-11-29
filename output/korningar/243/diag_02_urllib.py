import sys, os, urllib.request, ssl
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

urls = ['https://example.com/', 'https://www.lantmateriet.se/']
ctx = ssl.create_default_context()
for u in urls:
    try:
        req = urllib.request.Request(u, headers={'User-Agent': 'StartKlart/243'})
        r = urllib.request.urlopen(req, timeout=30, context=ctx)
        print(u, 'HTTP', r.status, 'bytes=', len(r.read()))
    except Exception as e:
        print(u, 'ERR', type(e).__name__, str(e)[:200])
