# -*- coding: utf-8 -*-
'''Bygg facit for C2b: 33 fall (11 kommuner x 3 rokkanaltyper).

Hamtar kommunkrav fran /api/actions/kommunkrav/<kod> via TestClient och
kor den nuvarande JS-logiken via node. Skriver tests/fixtures/fasadniva_670.json.
'''
import json
import os
import subprocess
import sys

_ROT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
sys.path.insert(0, _ROT)

os.environ['PILOTSPARR'] = '0'

from fastapi.testclient import TestClient
from startklart.server import app

KOMMUNER = ['0115', '0117', '0123', '0160', '0162', '0163', '0186',
            '0188', '2321', '2380', '2580']
TYPER = ['invandig', 'utanpaliggande', 'befintlig']


def main():
    data = []
    with TestClient(app) as c:
        for k in KOMMUNER:
            r = c.get('/api/actions/kommunkrav/' + k)
            r.raise_for_status()
            krav = r.json()
            for t in TYPER:
                data.append({'kommun_kod': k, 'rokkanal_typ': t,
                             'kommunkrav': krav})
    js = os.path.join(os.path.dirname(__file__), 'gen_facit.js')
    res = subprocess.run(['node', js], input=json.dumps(data),
                         capture_output=True, text=True, check=True)
    facit = json.loads(res.stdout)
    if len(facit) != 33:
        raise SystemExit('fel antal rader: %d' % len(facit))
    fix = os.path.join(_ROT, 'tests', 'fixtures', 'fasadniva_670.json')
    with open(fix, 'w', encoding='utf-8') as fh:
        json.dump(facit, fh, ensure_ascii=False, indent=2)
    print('skrev', fix, len(facit), 'rader')


if __name__ == '__main__':
    main()
