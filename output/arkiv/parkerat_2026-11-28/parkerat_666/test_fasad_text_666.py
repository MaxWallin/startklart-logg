# -*- coding: utf-8 -*-
'''Session 666: BFS/NVI-texterna byggs pa servern. Facit kommer fran
Node-kornen i output/korningar/666/gen_facit.js. Modulen ska leverera
exakt samma strangar, och routen ska returnera dem.'''
import json
import os

from fastapi.testclient import TestClient

from startklart.rules.fasad_text import bygg_fasad_texter
from startklart.server import app

_FACIT = os.path.join(os.path.dirname(__file__), 'fixtures',
                       'fasad_text_666.json')


def _las_facit():
    with open(_FACIT, encoding='utf-8') as fh:
        return json.load(fh)


def test_bygg_fasad_texter_matchar_facit_exakt():
    rader = _las_facit()
    assert rader, 'facit tomt'
    for rad in rader:
        inp = rad['in']
        ut = bygg_fasad_texter(
            inp['rokkanal_typ'], inp['hojd'], inp['fall'],
            inp['topp'], inp['nock'])
        for nyckel in ('bfs_skorsten_rad', 'bfs_varning_ny',
                        'bfs_krav_befintlig', 'bfs_varning_befintlig',
                        'mynning_rad'):
            assert ut[nyckel] == rad['texter'][nyckel], (
                rad['namn'], nyckel, ut[nyckel], rad['texter'][nyckel])


_LAHALL_POLY = [
    [100000.0, 200000.0], [100012.4, 200000.0],
    [100012.4, 200008.7], [100000.0, 200008.7],
]


def test_route_returnerar_servertexter_for_ny_invandig():
    c = TestClient(app)
    r = c.post('/api/eldstad/fasad_forhandsvisning', data={
        'kommun_kod': '0160', 'beteckning': 'LAHALL 12:9',
        'rokkanal_typ': 'invandig',
        'polygon_json': json.dumps(_LAHALL_POLY),
        'placement_x': '6.2', 'placement_y': '0.69',
        'takform': 'sadeltak', 'vagghojd_m': '2,75',
        'nockhojd_m': '4,92',
    })
    assert r.status_code == 200, r.text
    m = r.json()['meta']
    for nyckel in ('bfs_skorsten_rad', 'bfs_varning_ny',
                    'bfs_krav_befintlig', 'bfs_varning_befintlig'):
        assert nyckel in m and isinstance(m[nyckel], str) and m[nyckel], (
            nyckel, m.get(nyckel))
    assert 'BFS 2024:7 4 kap. 16 \u00a7' in m['bfs_skorsten_rad']
    assert '\u00f6ver takt\u00e4ckningen' in m['bfs_skorsten_rad']
    assert 'mynning_rad' in m


def test_route_befintlig_ger_ingen_mynning_rad():
    c = TestClient(app)
    r = c.post('/api/eldstad/fasad_forhandsvisning', data={
        'kommun_kod': '0160', 'beteckning': 'LAHALL 12:9',
        'rokkanal_typ': 'befintlig',
        'polygon_json': json.dumps(_LAHALL_POLY),
        'placement_x': '6.2', 'placement_y': '0.69',
        'takform': 'sadeltak', 'vagghojd_m': '2,75',
        'nockhojd_m': '4,92',
    })
    assert r.status_code == 200, r.text
    m = r.json()['meta']
    assert m.get('mynning_rad') is None, m.get('mynning_rad')
