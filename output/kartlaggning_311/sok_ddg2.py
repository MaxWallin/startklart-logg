#!/usr/bin/env python3
import re
import time
import urllib.parse
import requests

UA = 'StartKlart-kartlaggning (info@startklart.ai)'
H = {'User-Agent': UA}

FRAGOR = [
    'vallentuna eldstad kamin',
    'vallentuna anmalan eldstad planritning',
    'norrtalje eldstad kamin skorsten',
    'norrtalje anmalan eldstad planritning',
]


def sok(fraga):
    url = 'https://html.duckduckgo.com/html/'
    r = requests.post(url, headers=H, data={'q': fraga}, timeout=20)
    hits = re.findall(r'href=\"([^\"]+)\"[^>]*class=\"result__url\"', r.text)
    hits += re.findall(r'<a[^>]*class=\"result__a\"[^>]*href=\"([^\"]+)\"', r.text)
    out = []
    for h in hits:
        if h.startswith('//'):
            h = 'https:' + h
        pr = urllib.parse.urlparse(h)
        q = urllib.parse.parse_qs(pr.query)
        if 'uddg' in q:
            h = q['uddg'][0]
        out.append(h)
    return out


for q in FRAGOR:
    print(f'=== {q} ===')
    tr = sok(q)
    for u in tr[:15]:
        print(u)
    time.sleep(1.5)
