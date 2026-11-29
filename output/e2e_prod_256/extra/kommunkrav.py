#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''Hamta /api/actions/kommunkrav/<kod> for de fem pilotkommunerna.'''
import json

import requests


KODER = ['0160', '0188', '0115', '0117', '0162']
BAS = 'https://startklart.ai'


def main():
    for kod in KODER:
        url = '%s/api/actions/kommunkrav/%s' % (BAS, kod)
        r = requests.get(url, timeout=20)
        body = r.text
        d = json.loads(body)
        print('=== %s ===' % kod)
        print('etjanst_url:', (d.get('etjanst_url') or '')[:120])
        print('fasadritning_niva_per_rokkanal:', d.get('fasadritning_niva_per_rokkanal'))
        print('kommun_namn:', d.get('kommun_namn') or d.get('kommunnamn'))
        with open('output/e2e_prod_256/extra/kommunkrav_%s.json' % kod, 'w', encoding='utf-8') as f:
            f.write(body)


if __name__ == '__main__':
    main()
