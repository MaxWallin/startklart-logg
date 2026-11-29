#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''Hamta sitemap och plocka ut IAV PDF-URLer.'''
import json
import os
import re
import urllib.request

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sitemap_iav_urls.json')


def main():
    req = urllib.request.Request('https://www.contura.eu/file/sitemap.xml',
                                 headers={'User-Agent': 'Mozilla/5.0 StartKlart-session-391'})
    with urllib.request.urlopen(req, timeout=60) as resp:
        data = resp.read().decode('utf-8')
    urls = re.findall(r'<loc>([^<]*iav[^<]*)</loc>', data, re.IGNORECASE)
    with open(OUT, 'w') as f:
        json.dump(urls, f, ensure_ascii=False, indent=2)
    print('IAV-URL:', len(urls), '->', OUT)


if __name__ == '__main__':
    main()
