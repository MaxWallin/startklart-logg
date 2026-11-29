#!/usr/bin/env python3
'''Sok via DuckDuckGo HTML for att hitta ratt sidor pa osteraker/vallentuna/norrtalje.'''
import re
import sys
import time
import urllib.parse
import requests

UA = 'StartKlart-kartlaggning (info@startklart.ai)'
H = {'User-Agent': UA}

FRAGOR = [
    ('osteraker.se', 'site:osteraker.se eldstad rokkanal'),
    ('osteraker.se', 'site:osteraker.se anmalan eldstad kamin'),
    ('vallentuna.se', 'site:vallentuna.se eldstad rokkanal'),
    ('vallentuna.se', 'site:vallentuna.se anmalan eldstad kamin planritning'),
    ('norrtalje.se', 'site:norrtalje.se eldstad rokkanal'),
    ('norrtalje.se', 'site:norrtalje.se anmalan eldstad planritning'),
]


def sok(fraga):
    url = 'https://html.duckduckgo.com/html/'
    r = requests.post(url, headers=H, data={'q': fraga}, timeout=20)
    hits = re.findall(r'result__url[^>]*href=\"([^\"]+)\"', r.text)
    cleaned = []
    for h in hits[:15]:
        if h.startswith('//'):
            h = 'https:' + h
        pr = urllib.parse.urlparse(h)
        q = urllib.parse.parse_qs(pr.query)
        if 'uddg' in q:
            h = q['uddg'][0]
        cleaned.append(h)
    return cleaned


def main():
    for doman, fraga in FRAGOR:
        print(f'=== {fraga} ===')
        try:
            tr = sok(fraga)
            for u in tr:
                if doman in u:
                    print(u)
        except Exception as e:
            print(f'FEL: {e}')
        time.sleep(1.5)


if __name__ == '__main__':
    main()
