# -*- coding: utf-8 -*-
'''651: Skydd C2a - konstruktionshandling-beslutet pa servern.'''
import json
import os

import pytest
from fastapi.testclient import TestClient

from startklart.rules.konstruktionshandling import berakna


_ROT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
_FIX = os.path.join(_ROT, 'tests', 'fixtures', 'konstruktionshandling_651.json')
_JS = os.path.join(_ROT, 'static', 'js', 'eldstad.js')


def _las_facit():
    with open(_FIX, 'r', encoding='utf-8') as fh:
        return json.load(fh)


def test_fixture_finns():
    rader = _las_facit()
    assert rader, 'ingen facit'
    assert len(rader) >= 30


@pytest.mark.parametrize('rad', _las_facit())
def test_python_matchar_facit(rad):
    svar = berakna(rad['vikt_kg'], rad['rokkanal_typ'], rad['tung_eldstad'])
    assert svar['visa'] == rad['visa'], (
        'input=%s forvantat visa=%s fick=%s'
        % (rad, rad['visa'], svar['visa'])
    )
    assert svar['text'] == rad['text'], (
        'input=%s forvantat text=%r fick=%r'
        % (rad, rad['text'], svar['text'])
    )


def test_route_401_utan_pilotkod(monkeypatch):
    monkeypatch.setenv('PILOTSPARR', '1')
    from startklart.server import app
    with TestClient(app) as c:
        r = c.post('/api/eldstad/konstruktionshandling',
                   json={'vikt_kg': 500.0, 'rokkanal_typ': 'invandig'})
        assert r.status_code == 401
        assert r.json() == {'pilot': 'kod_kravs'}


def test_route_utan_pilotsparr(monkeypatch):
    monkeypatch.setenv('PILOTSPARR', '0')
    from startklart.server import app
    with TestClient(app) as c:
        r = c.post('/api/eldstad/konstruktionshandling',
                   json={'vikt_kg': 500.0, 'rokkanal_typ': 'invandig'})
        assert r.status_code == 200
        d = r.json()
        assert d['visa'] is True
        assert '400' in d['text']


def test_route_alla_facit_rader_200(monkeypatch):
    monkeypatch.setenv('PILOTSPARR', '0')
    from startklart.server import app
    rader = _las_facit()
    with TestClient(app) as c:
        for rad in rader:
            body = {'rokkanal_typ': rad['rokkanal_typ']}
            if rad['vikt_kg'] is not None:
                body['vikt_kg'] = rad['vikt_kg']
            if rad['tung_eldstad'] is not None:
                body['tung_eldstad'] = rad['tung_eldstad']
            r = c.post('/api/eldstad/konstruktionshandling', json=body)
            assert r.status_code == 200, rad
            d = r.json()
            assert d['visa'] == rad['visa'], rad
            assert d['text'] == rad['text'], rad


def test_js_saknar_viktgrans_och_tung_eldstad_konstant():
    with open(_JS, 'r', encoding='utf-8') as fh:
        js = fh.read()
    assert 'TUNG_ELDSTAD' not in js, 'TUNG_ELDSTAD finns kvar i eldstad.js'
    assert 'vikt > ' not in js, 'viktgrans (vikt > ...) finns kvar i eldstad.js'
    assert '_trosk = 400' not in js, '_trosk = 400 finns kvar i eldstad.js'
    assert 'parseInt(ELD_TUNG_ELDSTAD_KG' not in js, 'ELD_TUNG_ELDSTAD_KG anvands fortfarande'


def test_route_banner_text_okand_vikt(monkeypatch):
    monkeypatch.setenv('PILOTSPARR', '0')
    from startklart.server import app
    from startklart.rules.konstruktionshandling import BANNER_TEXT_OKAND_VIKT
    with TestClient(app) as c:
        r = c.post('/api/eldstad/konstruktionshandling', json={})
        assert r.status_code == 200
        d = r.json()
        assert d['visa'] is False
        assert d['banner_text_okand_vikt'] == BANNER_TEXT_OKAND_VIKT
        assert '400 kg' in d['banner_text_okand_vikt']


def test_berakna_alltid_banner_text():
    svar = berakna(None, 'invandig', None)
    assert 'banner_text_okand_vikt' in svar
    svar2 = berakna(500.0, 'invandig', None)
    assert 'banner_text_okand_vikt' in svar2
    svar3 = berakna(None, 'utanpaliggande', None)
    assert 'banner_text_okand_vikt' in svar3
