#!/usr/bin/env python3
'''Hamta sidor om eldstad/planritning fran pilotkommunernas webbplatser.'''
import os
import re
import sys
import time
import hashlib
import urllib.parse
from pathlib import Path
import requests
from html.parser import HTMLParser

UA = 'StartKlart-kartlaggning (info@startklart.ai)'
HEADERS = {'User-Agent': UA}
ROT = Path(__file__).parent
HTML_DIR = ROT / 'html'
PDF_DIR = ROT / 'pdf'

NYCKEL = re.compile(r'(eldstad|kamin|skorsten|rokkanal|r\u00f6kkanal|checklista|exempelritning|ritningskrav|planritning)', re.I)

STARTER = [
    ('taby', '0160', 'https://www.taby.se/bygga-bo-och-miljo/bygga-riva-och-forandra/behover-jag-bygglov/eldstad-kamin-och-skorsten'),
    ('danderyd', '0162', 'https://www.danderyd.se/bygga-bo-och-miljo/bygga-andra-riva/checklistor/checklista-eldstad-och-rokkanal/'),
    ('osteraker_service', '0117', 'https://service.osteraker.se/oversikt/getflowform/5/413'),
    ('osteraker', '0117', 'https://www.osteraker.se/'),
    ('vallentuna', '0115', 'https://www.vallentuna.se/'),
    ('norrtalje', '0188', 'https://www.norrtalje.se/'),
]

MAX_DJUP = 2
MAX_SIDOR = 25
TIDSGRANS = 20


class LankParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.lankar = []
        self.text_bits = []
        self._i_tag = None
        self._pending_href = None
        self._pending_text = []
        self._skipp = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in ('script', 'style', 'noscript'):
            self._skipp = True
            return
        if tag == 'a' and a.get('href'):
            self._pending_href = a['href']
            self._pending_text = []
        self._i_tag = tag

    def handle_endtag(self, tag):
        if tag in ('script', 'style', 'noscript'):
            self._skipp = False
            return
        if tag == 'a' and self._pending_href is not None:
            text = ' '.join(''.join(self._pending_text).split())
            self.lankar.append((self._pending_href, text))
            self._pending_href = None
            self._pending_text = []

    def handle_data(self, data):
        if self._skipp:
            return
        d = data.strip()
        if d:
            self.text_bits.append(d)
            if self._pending_href is not None:
                self._pending_text.append(d)


def filnamn_fran_url(url, suffix):
    h = hashlib.sha256(url.encode('utf-8')).hexdigest()[:12]
    safe = re.sub(r'[^a-zA-Z0-9_.-]', '_', urllib.parse.urlparse(url).path)[-60:]
    return f'{h}_{safe}{suffix}' if safe else f'{h}{suffix}'


def hamta_en(url, timeout=TIDSGRANS):
    r = requests.get(url, headers=HEADERS, timeout=timeout, allow_redirects=True)
    return r


def spara_html_text(url, html_bytes, kommun):
    parser = LankParser()
    try:
        text = html_bytes.decode('utf-8', errors='replace')
        parser.feed(text)
    except Exception as e:
        return [], f'parsefel: {e}'
    text_renat = '\n'.join(parser.text_bits)
    namn = filnamn_fran_url(url, '.txt')
    path = HTML_DIR / kommun / namn
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f'# {url}\n\n{text_renat}', encoding='utf-8')
    return parser.lankar, None


def kor_kommun(namn, kod, start_url, logg):
    doman = urllib.parse.urlparse(start_url).netloc
    kö = [(start_url, 0)]
    seen = set()
    hamtade = 0
    while kö and hamtade < MAX_SIDOR:
        url, djup = kö.pop(0)
        if url in seen:
            continue
        seen.add(url)
        try:
            r = hamta_en(url)
        except Exception as e:
            logg.append((namn, url, 'FEL', str(e)[:120]))
            continue
        ct = r.headers.get('Content-Type', '').lower()
        storlek = len(r.content)
        logg.append((namn, url, r.status_code, f'{ct}; {storlek}B'))
        if r.status_code != 200:
            time.sleep(1.1)
            continue
        if 'application/pdf' in ct or url.lower().endswith('.pdf'):
            namn_pdf = filnamn_fran_url(url, '.pdf')
            path = PDF_DIR / namn / namn_pdf
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(r.content)
            hamtade += 1
            time.sleep(1.1)
            continue
        if 'text/html' in ct or ct == '':
            lankar, fel = spara_html_text(url, r.content, namn)
            hamtade += 1
            if fel:
                logg.append((namn, url, 'PARSEFEL', fel))
            if djup < MAX_DJUP:
                for href, text in lankar:
                    if not NYCKEL.search(text) and not NYCKEL.search(href):
                        continue
                    full = urllib.parse.urljoin(url, href)
                    full = full.split('#')[0]
                    pdom = urllib.parse.urlparse(full).netloc
                    if pdom != doman and 'skr.se' not in pdom:
                        continue
                    if full not in seen and len(kö) < 60:
                        kö.append((full, djup + 1))
        time.sleep(1.1)
    return hamtade


def main():
    logg = []
    for namn, kod, url in STARTER:
        n = kor_kommun(namn, kod, url, logg)
        print(f'{namn} ({kod}): {n} sidor', flush=True)
    rad = []
    for n, u, s, e in logg:
        rad.append(f'{n}\t{s}\t{u}\t{e}')
    (ROT / 'hamtlogg.tsv').write_text('\n'.join(rad), encoding='utf-8')


if __name__ == '__main__':
    main()
