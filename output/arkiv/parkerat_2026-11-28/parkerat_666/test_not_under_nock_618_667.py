# -*- coding: utf-8 -*-
'''Session 618: Not 1 ar neutral (BFS 2024:7) och saknar hanvisning till
tillverkarnas anvisningar / fall. Varningsraden om monteringsanvisningen
syns i webben nar skorstenens topp ligger under nock for NY skorsten.
Befintlig: ingen rad. Topp >= nock: ingen rad.'''
import json
import os
import urllib.request

import pymupdf
import pytest
from fastapi.testclient import TestClient
from shapely.geometry import Polygon as _Pg

from startklart.generators.fasadritning import rita_fasadritning
from startklart.routes.eldstad import _bygg_fasad_dict
from startklart.server import app


_LAHALL_SW = [
    [674206.87, 6591241.42], [674206.96, 6591240.79],
    [674206.34, 6591239.72], [674206.66, 6591238.13],
    [674207.61, 6591237.46], [674208.36, 6591233.28],
    [674207.79, 6591232.32], [674208.17, 6591230.71],
    [674209.15, 6591229.98], [674209.32, 6591229.24],
    [674216.95, 6591230.81], [674214.53, 6591242.91],
]


def _rita_lahall(lut, placement=(9.8, 2.11), vagg=2.7):
    poly = _Pg([(c[0], c[1]) for c in _LAHALL_SW])
    d = _bygg_fasad_dict(
        poly, placement[0], placement[1], 'T\u00e4by', 'LAH\u00c4LL 12:9',
        'invandig', 'sadeltak', vagg, float(lut), None, None, None)
    pdf, _png, meta = rita_fasadritning(d)
    return pdf, meta


def _pdf_text(pdf_bytes):
    doc = pymupdf.open(stream=pdf_bytes, filetype='pdf')
    text = ''.join(p.get_text() for p in doc)
    doc.close()
    return text


def test_not1_saknar_tillverkarnas_anvisningar_fall():
    pdf, meta = _rita_lahall(27.0)
    txt = _pdf_text(pdf).replace('\n', ' ').replace('\u00a0', ' ')
    not1_idx = txt.find('Not 1')
    assert not1_idx >= 0, txt
    not1_block = txt[not1_idx:not1_idx + 400]
    assert 'tillverkarnas anvisningar (fall' not in not1_block, not1_block
    assert 'Till\u00e5tet enligt' not in not1_block, not1_block


def test_not1_har_neutral_bfs_text_fall2():
    pdf, meta = _rita_lahall(27.0)
    assert meta['nvi_fall'] == 2
    norm = _pdf_text(pdf).replace('\n', ' ').replace('\u00a0', ' ').replace('  ', ' ')
    expected = ('Not 1 Skorstenen n\u00e5r inte nock (0,60 m under). '
                'Kravet i BFS 2024:7 4 kap. 16 \u00a7 '
                '(minst 1,0 m \u00f6ver takt\u00e4ckningen) uppfylls: '
                '1,2 m \u00f6ver takt\u00e4ckningen.')
    assert expected in norm, norm


def test_not1_har_neutral_bfs_text_lien_motsvarande():
    pdf, meta = _rita_lahall(26.0)
    assert meta['nvi_fall'] == 2, meta
    assert meta['skorsten_over_nock_m'] < 0, meta
    under_cm = int(round(abs(meta['skorsten_over_nock_m']) * 100))
    under_str = ('%d,%02d' % (under_cm // 100, under_cm % 100))
    norm = _pdf_text(pdf).replace('\n', ' ').replace('\u00a0', ' ').replace('  ', ' ')
    expected = ('Not 1 Skorstenen n\u00e5r inte nock (' + under_str
                + ' m under). Kravet i BFS 2024:7 4 kap. 16 \u00a7 '
                '(minst 1,0 m \u00f6ver takt\u00e4ckningen) uppfylls: '
                '1,2 m \u00f6ver takt\u00e4ckningen.')
    assert expected in norm, (expected, norm)
    assert 'tillverkarnas anvisningar (fall' not in norm, norm


_LAHALL_FORHANDS_POLY = [
    [100000.0, 200000.0], [100012.4, 200000.0],
    [100012.4, 200008.7], [100000.0, 200008.7],
]


def test_api_meta_har_topp_och_nock_for_fall2_under_nock():
    c = TestClient(app)
    r = c.post('/api/eldstad/fasad_forhandsvisning', data={
        'kommun_kod': '0160', 'beteckning': 'LAHALL 12:9',
        'rokkanal_typ': 'invandig',
        'polygon_json': json.dumps(_LAHALL_FORHANDS_POLY),
        'placement_x': '6.2', 'placement_y': '0.69',
        'takform': 'sadeltak', 'vagghojd_m': '2,75',
        'taklutning_grader': '27,0',
    })
    assert r.status_code == 200, r.text
    m = r.json()['meta']
    assert isinstance(m.get('skorsten_topp_m'), (int, float)), m
    assert isinstance(m.get('nockhojd_m'), (int, float)), m
    assert float(m['skorsten_topp_m']) < float(m['nockhojd_m']), m


_URL = 'http://localhost:8000'

try:
    from playwright.sync_api import sync_playwright as _sync_playwright
    _HAS_PW = True
except ImportError:
    _HAS_PW = False


def _server_up():
    if not _HAS_PW:
        return False
    try:
        urllib.request.urlopen(_URL + '/health', timeout=2)
        return True
    except Exception:
        return False


_SKIP = pytest.mark.skipif(not _server_up(),
                           reason='kravs: localhost:8000 + playwright')


def _outdir():
    d = os.path.join(os.path.dirname(__file__), '..', 'output',
                     'korningar', '618')
    os.makedirs(d, exist_ok=True)
    return d


def _vis_monterings_rad(bredd, hojd, rad_syns_namn, rokkanal='invandig',
                         topp=3.5, nock=4.0):
    from startklart.rules.fasad_text import bygg_fasad_texter
    t = bygg_fasad_texter(rokkanal, 1.2, 2, topp, nock)
    mynning = t['mynning_rad']
    with _sync_playwright() as pw:
        br = pw.chromium.launch(channel='chrome', headless=True)
        try:
            ctx = br.new_context(viewport={'width': bredd, 'height': hojd})
            p = ctx.new_page()
            p.goto(_URL, wait_until='networkidle')
            p.evaluate('() => { startEldstad(); eldWizStep(2); }')
            p.evaluate(
                '(args) => {'
                ' document.querySelectorAll(".wiz-panel").forEach('
                'function(e){e.classList.remove("active");});'
                ' document.getElementById("eldp2").classList.add("active");'
                ' document.getElementById("eld-fasad-sec").style.display = "";'
                ' var r = document.querySelector('
                '  "input[name=\\"rokkanal\\"][value=\\"" + args.rk + "\\"]");'
                ' if (r) { r.checked = true; eldUpdateRokkanal(); }'
                ' _eldFasadJust = {'
                '  vagghojd:false, taklutning:false, nockhojd:false,'
                '  skorsten:false, skorstenbredd:false };'
                ' _eldFasadNvi = { fall:2, hojd:1.2, topp:args.topp,'
                '  nock:args.nock, uppfyllt:true, motivering:null };'
                ' _eldFasadTexter = { bfs_skorsten_rad:null,'
                '  bfs_varning_ny:null, bfs_krav_befintlig:null,'
                '  bfs_varning_befintlig:null, mynning_rad:args.mynning };'
                ' _eldFasadVisaSkorstenVarning();'
                '}', {'rk': rokkanal, 'topp': topp, 'nock': nock,
                      'mynning': mynning})
            syns = p.evaluate(
                '() => { var e='
                'document.getElementById("eld-skorsten-monterings-rad");'
                ' if (!e) return false;'
                ' var s = window.getComputedStyle(e);'
                ' return s.display !== "none"'
                '   && e.textContent.indexOf("monteringsanvisning") >= 0;'
                '}')
            p.screenshot(path=os.path.join(_outdir(), rad_syns_namn),
                         full_page=True)
            return syns
        finally:
            br.close()


@_SKIP
def test_monterings_rad_syns_ny_under_nock():
    syns = _vis_monterings_rad(375, 812, 'ny_under_nock.png',
                                rokkanal='invandig',
                                topp=3.5, nock=4.0)
    assert syns, 'raden om monteringsanvisning ska synas'


@_SKIP
def test_monterings_rad_dold_befintlig():
    syns = _vis_monterings_rad(375, 812, 'befintlig_under_nock.png',
                                rokkanal='befintlig',
                                topp=3.5, nock=4.0)
    assert not syns, 'raden ska inte synas for befintlig'


@_SKIP
def test_monterings_rad_dold_topp_over_nock():
    syns = _vis_monterings_rad(375, 812, 'ny_over_nock.png',
                                rokkanal='invandig',
                                topp=4.2, nock=4.0)
    assert not syns, 'raden ska inte synas nar topp >= nock'
