# -*- coding: utf-8 -*-
'''Session 687: A-matt hogst 6,0 m valideras pa servern.'''
import json

import pytest
from fastapi import HTTPException
from fastapi.testclient import TestClient
from shapely.geometry import box

from startklart.routes.eldstad import _parse_genomforing
from startklart.server import app


_A_MATT_TEXT = 'A-m\u00e5ttet f\u00e5r vara h\u00f6gst 6,0 m'
_POLY = box(0.0, 0.0, 10.0, 8.0)


def test_direkt_L_3m_ok():
    gx, gy = _parse_genomforing(_POLY, '5.0', '4.0', 'invandig',
                                 placement_x=2.0, placement_y=4.0)
    assert (gx, gy) == (5.0, 4.0)


def test_direkt_L_6m_ok():
    gx, gy = _parse_genomforing(_POLY, '8.0', '4.0', 'invandig',
                                 placement_x=2.0, placement_y=4.0)
    assert (gx, gy) == (8.0, 4.0)


def test_direkt_L_6_004_ok():
    gx, gy = _parse_genomforing(_POLY, '8.004', '4.0', 'invandig',
                                 placement_x=2.0, placement_y=4.0)
    assert abs(gx - 8.004) < 1e-9
    assert gy == 4.0


def test_direkt_L_6_01_ger_400_med_exakt_text():
    with pytest.raises(HTTPException) as exc:
        _parse_genomforing(_POLY, '8.01', '4.0', 'invandig',
                          placement_x=2.0, placement_y=4.0)
    assert exc.value.status_code == 400
    assert exc.value.detail == _A_MATT_TEXT


def test_direkt_L_9m_inom_byggnad_ger_400():
    with pytest.raises(HTTPException) as exc:
        _parse_genomforing(_POLY, '9.5', '4.0', 'invandig',
                          placement_x=0.5, placement_y=4.0)
    assert exc.value.status_code == 400
    assert exc.value.detail == _A_MATT_TEXT


def test_direkt_utanpaliggande_L_9m_ger_none():
    res = _parse_genomforing(_POLY, '9.5', '4.0', 'utanpaliggande',
                              placement_x=0.5, placement_y=4.0)
    assert res == (None, None)


def test_direkt_utan_placement_som_idag():
    gx, gy = _parse_genomforing(_POLY, '9.5', '4.0', 'invandig')
    assert (gx, gy) == (9.5, 4.0)


def test_endpoint_L_9m_inom_byggnad_ger_400_med_text():
    c = TestClient(app)
    poly = [[100000.0, 200000.0], [100010.0, 200000.0],
            [100010.0, 200008.0], [100000.0, 200008.0]]
    r = c.post('/api/eldstad/fasad_forhandsvisning', data={
        'kommun_kod': '0160',
        'beteckning': 'LAHALL 12:9',
        'rokkanal_typ': 'invandig',
        'polygon_json': json.dumps(poly),
        'placement_x': '0.5', 'placement_y': '4.0',
        'genomforing_x': '9.5', 'genomforing_y': '4.0',
        'takform': 'sadeltak', 'vagghojd_m': '2,6',
        'taklutning_grader': '27', 'nockhojd_m': '4,5',
    })
    assert r.status_code == 400, r.text
    assert r.json()['detail'] == _A_MATT_TEXT


from startklart.routes import eldstad as _eldmod
from startklart.routes.eldstad import _klampa_placement_till_inre

_POLY_HOG = box(0.0, 0.0, 10.0, 20.0)
_POLY_HOG_WORLD = [[100000.0, 200000.0], [100010.0, 200000.0],
                    [100010.0, 200020.0], [100000.0, 200020.0]]
_PX_IN_689 = 0.05
_PY_IN_689 = 10.0


def test_689_klampning_pavisas():
    nx, ny, klampad = _klampa_placement_till_inre(
        _POLY_HOG, _PX_IN_689, _PY_IN_689)
    assert klampad is True
    assert abs(nx - _PX_IN_689) > 0.01 or abs(ny - _PY_IN_689) > 0.01
    assert (nx, ny) == (0.55, 10.0)


def test_689_endpoint_L6_fran_oklampad_passerar_a_matt():
    import math
    nx, ny, klampad = _klampa_placement_till_inre(
        _POLY_HOG, _PX_IN_689, _PY_IN_689)
    assert klampad is True
    assert math.hypot(_PX_IN_689 - nx, 16.0 - ny) > 6.005
    c = TestClient(app)
    r = c.post('/api/eldstad/fasad_forhandsvisning', data={
        'kommun_kod': '0160',
        'beteckning': 'LAHALL 12:9',
        'rokkanal_typ': 'invandig',
        'polygon_json': json.dumps(_POLY_HOG_WORLD),
        'placement_x': str(_PX_IN_689), 'placement_y': str(_PY_IN_689),
        'genomforing_x': str(_PX_IN_689), 'genomforing_y': '16.0',
        'takform': 'sadeltak', 'vagghojd_m': '2,6',
        'taklutning_grader': '27', 'nockhojd_m': '4,5',
    })
    assert r.json().get('detail') != _A_MATT_TEXT, r.text


def test_689_endpoint_L6_5_fran_oklampad_ger_400():
    c = TestClient(app)
    r = c.post('/api/eldstad/fasad_forhandsvisning', data={
        'kommun_kod': '0160',
        'beteckning': 'LAHALL 12:9',
        'rokkanal_typ': 'invandig',
        'polygon_json': json.dumps(_POLY_HOG_WORLD),
        'placement_x': str(_PX_IN_689), 'placement_y': str(_PY_IN_689),
        'genomforing_x': str(_PX_IN_689), 'genomforing_y': '16.5',
        'takform': 'sadeltak', 'vagghojd_m': '2,6',
        'taklutning_grader': '27', 'nockhojd_m': '4,5',
    })
    assert r.status_code == 400, r.text
    assert r.json()['detail'] == _A_MATT_TEXT


def test_689_anroparen_skickar_oklampade_varden(monkeypatch):
    kall = {}

    def fejk(_poly, _gx, _gy, _rt, placement_x=None, placement_y=None):
        kall['placement_x'] = placement_x
        kall['placement_y'] = placement_y
        return 1.0, 1.0
    monkeypatch.setattr(_eldmod, '_parse_genomforing', fejk)
    c = TestClient(app)
    c.post('/api/eldstad/fasad_forhandsvisning', data={
        'kommun_kod': '0160',
        'beteckning': 'LAHALL 12:9',
        'rokkanal_typ': 'invandig',
        'polygon_json': json.dumps(_POLY_HOG_WORLD),
        'placement_x': str(_PX_IN_689), 'placement_y': str(_PY_IN_689),
        'genomforing_x': str(_PX_IN_689), 'genomforing_y': '16.0',
        'takform': 'sadeltak', 'vagghojd_m': '2,6',
        'taklutning_grader': '27', 'nockhojd_m': '4,5',
    })
    assert kall.get('placement_x') == pytest.approx(_PX_IN_689)
    assert kall.get('placement_y') == pytest.approx(_PY_IN_689)
