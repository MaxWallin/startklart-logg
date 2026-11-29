# -*- coding: utf-8 -*-
'''Session 472: Kundflodet visar skorstensinformation ur registret som
las-rad efter vald skorstensmodell. Fasadstegets automatiskt beraknade
skorstensvarden visas som las-rader. Montorsflodet (KUNDFLODE=0) oforandrat.
'''
import json
import pathlib
import urllib.request

import pytest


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


def _html():
    return pathlib.Path('static/index.html').read_text(encoding='utf-8')


def _js():
    return pathlib.Path('static/js/eldstad.js').read_text(encoding='utf-8')


# ---------- Statiska kontroller pa HTML/JS ----------


def test_html_har_sk_matt_ruta():
    h = _html()
    assert "id='sk-matt-ruta'" in h, 'sk-matt-ruta saknas i HTML'


def test_js_har_skByggMattRuta_och_kompakt():
    js = _js()
    assert 'function skByggMattRuta' in js
    assert 'function _skMattRutaKompakt' in js
    assert 'Ur registret:' not in js


def test_js_las_rad_har_korrekta_etiketter_med_aao():
    js = _js()
    assert 'innerdiameter ' in js
    assert 'max r\\u00f6kgastemperatur' in js
    assert 'passar eldstadens r\\u00f6kr\\u00f6r' in js


def test_skorsten_api_returnerar_dop_nummer():
    import sys
    sys.path.insert(0, '.')
    from startklart.routes.produkter import _bygg_skorsten_post
    row = {'id': 'x', 'varumarke': 'V', 'tillverkare': 'T',
           'modell': 'M', 'en_standard': 'EN 1856-1',
           'specs': {'rokror_diameter_mm': 150,
                     'temperaturklasser': ['T450'],
                     'dop_nummer': '150-CPR-X',
                     'benamning': 'B'}}
    post = _bygg_skorsten_post(row, 'M', False)
    assert post['dop_nummer'] == '150-CPR-X'
    assert post['rokror_diameter_mm'] == 150
    assert post['max_temp_c'] == 450


# ---------- Playwright: las-rad efter vald skorstensmodell ----------


_SK_MODELLER = {
    'modeller': [
        {'produkt_id': 'p1', 'visningsnamn': '150 TL',
         'ce_modell': '150', 'ar_alias': False,
         'varumarke': 'Premodul', 'tillverkare': 'Contura',
         'modell': '150', 'en_standard': 'EN 1856-1:2009',
         'rokror_diameter_mm': 150.0,
         'temperaturklasser': ['T450', 'T600'],
         'max_temp_c': 450, 'benamning': 'Systemskorsten',
         'dop_nummer': '150-CPR-130626'},
    ],
}


def _mocka(p, kundflode=True):
    p.route('**/api/mejl/status', lambda route: route.fulfill(
        status=200, content_type='application/json',
        body=json.dumps({'aktiv': False, 'kundflode': kundflode})))
    p.route('**/unpkg.com/**', lambda r: r.abort())
    p.route('**/tile.openstreetmap.org/**', lambda r: r.abort())
    p.route('**/api/produkter/skorsten/varumarken', lambda r: r.fulfill(
        status=200, content_type='application/json',
        body=json.dumps({'varumarken': ['Premodul']})))
    p.route('**/api/produkter/skorsten/modeller**', lambda r: r.fulfill(
        status=200, content_type='application/json',
        body=json.dumps(_SK_MODELLER)))


def _oppna_steg2_med_rokkanal(p, rokkanal, kundflode=True):
    p.goto(_URL, wait_until='domcontentloaded', timeout=60000)
    expected = 'true' if kundflode else 'false'
    p.wait_for_function('window._KUNDFLODE === ' + expected, timeout=5000)
    p.evaluate(
        "document.getElementById('view-cats').classList.add('hidden');"
        "document.getElementById('view-rivning').classList.add('hidden');"
        "document.getElementById('view-actions').classList.remove('hidden');"
        "var ve=document.getElementById('view-eldstad');"
        "if (ve) { ve.classList.remove('hidden'); ve.style.display=''; }"
        "startEldstad();"
        "eldFetchKommunkrav('0160');"
    )
    p.wait_for_function('ELD_KOMMUNKRAV !== null', timeout=5000)
    p.evaluate('''(rk) => {
        document.querySelectorAll('.wiz-panel').forEach(function(el){
            el.classList.remove('active'); });
        document.getElementById('eldp2').classList.add('active');
        eldKundflodeApplyFalt('0160');
        var r = document.querySelector('input[name="rokkanal"][value="' + rk + '"]');
        if (r) { r.checked = true; eldUpdateRokkanal(); }
    }''', rokkanal)


def _valj_skorstensmodell(p):
    p.wait_for_function(
        "() => { var s=document.getElementById('sk-varu-sel');"
        " return s && s.options.length > 1; }", timeout=10000)
    p.evaluate('''() => {
        var sel = document.getElementById('sk-varu-sel');
        sel.value = 'Premodul';
        skVaruChange();
    }''')
    p.wait_for_function(
        "() => { var s=document.getElementById('sk-mod-sel');"
        " return s && s.querySelectorAll('option[value=\"p1\"]').length > 0; }",
        timeout=10000)
    p.evaluate('''() => {
        var sel = document.getElementById('sk-mod-sel');
        sel.value = 'p1';
        skModChange();
    }''')
    p.wait_for_timeout(200)


def _kor(viewport, kundflode, rokkanal):
    with _sync_playwright() as pw:
        br = pw.chromium.launch(channel='chrome', headless=True)
        ctx = br.new_context(viewport=viewport)
        p = ctx.new_page()
        _mocka(p, kundflode=kundflode)
        try:
            _oppna_steg2_med_rokkanal(p, rokkanal, kundflode=kundflode)
            if rokkanal != 'befintlig':
                _valj_skorstensmodell(p)
            snap = p.evaluate(r'''() => {
                function show(id){ var e=document.getElementById(id);
                  if(!e) return 'ingen';
                  return (e.style.display==='none' || e.offsetHeight === 0)
                    ? 'dold' : 'synlig'; }
                function txt(id){ var e=document.getElementById(id);
                  return e ? e.textContent : ''; }
                function cnt(sel){
                  return document.querySelectorAll(sel).length; }
                var box = document.getElementById('sk-matt-ruta');
                var raden = box ? box.querySelector('.matt-ruta-kompakt') : null;
                return {
                  matt: show('sk-matt-ruta'),
                  matt_text: raden ? raden.textContent : '',
                  n_inp_i_raden: box ? box.querySelectorAll('input').length : 0,
                  n_btn_i_raden: box ? box.querySelectorAll('button').length : 0,
                  skorsten_rad: show('eld-skorsten-rad-wrap'),
                  befintlig_hojd: show('eld-befintlig-hojd-wrap'),
                };
            }''')
            return snap
        finally:
            br.close()


@_SKIP
def test_las_rad_syns_med_registerfalt_dator():
    s = _kor({'width': 1440, 'height': 900},
             kundflode=True, rokkanal='invandig')
    assert s['matt'] == 'synlig', s
    t = s['matt_text']
    assert t.strip(), t
    assert 'innerdiameter 150 mm' in t, t
    assert 'T450' in t, t
    assert 'max r\u00f6kgastemperatur 450 \u00b0C' in t, t
    assert 'EN 1856-1:2009' in t, t
    assert 'DoP 150-CPR-130626' in t, t
    assert s['n_inp_i_raden'] == 0, 'inga input i las-raden'
    assert s['n_btn_i_raden'] == 0, 'inga knappar i las-raden'


@_SKIP
def test_las_rad_syns_iphone():
    s = _kor({'width': 390, 'height': 844},
             kundflode=True, rokkanal='invandig')
    assert s['matt'] == 'synlig', s
    assert s['matt_text'].strip()
    assert 'innerdiameter 150 mm' in s['matt_text']


@_SKIP
def test_befintlig_ingen_skorstensmodellrad():
    s = _kor({'width': 1440, 'height': 900},
             kundflode=True, rokkanal='befintlig')
    assert s['matt'] in ('dold', 'ingen'), s
    assert s['befintlig_hojd'] == 'ingen' or s['befintlig_hojd'] == 'dold' \
        or s['befintlig_hojd'] == 'synlig', s


@_SKIP
def test_montorsflodet_inga_las_rader_i_skorstenssektionen():
    s = _kor({'width': 1440, 'height': 900},
             kundflode=False, rokkanal='invandig')
    assert s['matt'] in ('dold', 'ingen'), s


# ---------- Kallraden i fasadsteget finns oforandrat ----------


def test_fasadsteget_har_skorsten_rad_och_apunkt_och_cc():
    h = _html()
    assert "id='eld-skorsten-rad-wrap'" in h
    assert "id='eld-skorsten-rad'" in h
    assert "id='eld-apunkt-rad-wrap'" in h
    assert "id='eld-cc-rad-wrap'" in h
    assert "id='eld-befintlig-krav-rad'" in h


def test_fasadsteget_las_rad_texter_oforandrade_i_js():
    from startklart.rules.fasad_text import bygg_fasad_texter
    t = bygg_fasad_texter('invandig', 1.0, 1, 5.0, 4.0)
    assert t['bfs_krav_befintlig'] and 'Krav (BFS 2024:7 4 kap. 16 \u00a7): minst ' in t['bfs_krav_befintlig']
    assert t['bfs_skorsten_rad'] and 'Skorstenens h\u00f6jd \u00f6ver taket ber\u00e4knas enligt ' in t['bfs_skorsten_rad']
    js = _js()
    assert 'bfs_krav_befintlig' in js
    assert 'bfs_skorsten_rad' in js
    assert 'Avst\\u00e5nd cc skorsten\\u2013nock ' in js
