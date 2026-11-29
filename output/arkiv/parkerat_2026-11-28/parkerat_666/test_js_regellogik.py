# -*- coding: utf-8 -*-
'''Session 666: regellogik och regeltexter far inte ligga i static/js/.
Spar for BFS 2024:7, NVI 3000, Premodul och gamla TUNG_ELDSTAD-konstanter.'''
import glob
import os

_JS_GLOB = os.path.join(os.path.dirname(__file__), '..', 'static', 'js',
                        '*.js')

_FORBJUDET = (
    'BFS 2024:7',
    'NVI 3000',
    'Premodul',
    'ELD_TUNG_ELDSTAD_KG',
    'TUNG_ELDSTAD',
)


def test_ingen_regel_i_js():
    traffar = []
    for sokvag in sorted(glob.glob(_JS_GLOB)):
        with open(sokvag, encoding='utf-8') as fh:
            text = fh.read()
        for mark in _FORBJUDET:
            if mark in text:
                traffar.append((os.path.basename(sokvag), mark))
    assert not traffar, traffar
