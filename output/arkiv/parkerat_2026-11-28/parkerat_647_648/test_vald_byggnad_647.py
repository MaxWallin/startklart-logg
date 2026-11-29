# -*- coding: utf-8 -*-
'''Session 647: Steg 1-rutan "Vald byggnad" visar bara byggnadstyp + BYA,
och BYA-hjalptexten ar kort pa bada stallena.'''
import pathlib


_ROOT = pathlib.Path(__file__).resolve().parent.parent
_HTML = (_ROOT / 'static' / 'index.html').read_text(encoding='utf-8')
_MAPJS = (_ROOT / 'static' / 'js' / 'map.js').read_text(encoding='utf-8')

_NY_BYA = ('Byggnadsarea (BYA) \u00e4r husets yta p\u00e5 marken. '
           'Den kan skilja sig n\u00e5got fr\u00e5n boarean.')


def test_sbc_bya_hint_har_ny_kort_text():
    i = _HTML.index("id='sbc-bya-hint'")
    j = _HTML.index('</div>', i)
    block = _HTML[i:j]
    assert _NY_BYA in block, 'sbc-bya-hint saknar ny text'


def test_eld_sel_bya_hint_har_ny_kort_text():
    i = _HTML.index("id='eld-sel-bya-hint'")
    j = _HTML.index('</div>', i)
    block = _HTML[i:j]
    assert _NY_BYA in block, 'eld-sel-bya-hint saknar ny text'


def test_bya_hintar_namner_inte_byggnadsregister():
    for nyckel in ("id='sbc-bya-hint'", "id='eld-sel-bya-hint'"):
        i = _HTML.index(nyckel)
        j = _HTML.index('</div>', i)
        block = _HTML[i:j]
        assert 'byggnadsregister' not in block, nyckel + ' namner byggnadsregister'
        assert 'kartpolygonen' not in block, nyckel + ' namner kartpolygonen'


def test_eld_sel_sub_visar_byggnadsarea_efter_dot():
    i = _MAPJS.index("getElementById('eld-sel-sub')")
    kropp = _MAPJS[i:i + 400]
    assert "m\\u00b2 byggnadsarea" in kropp, (
        'eld-sel-sub ska visa "m\u00b2 byggnadsarea"')
    assert '\\u00b7' in kropp, 'eld-sel-sub ska anvanda mellanrumspunkt'


def test_eldstad_js_rorer_inte_de_borttagna_raderna():
    js = (_ROOT / 'static' / 'js' / 'eldstad.js').read_text(encoding='utf-8')
    i = js.index('function eldOnBldgSelected')
    j = js.index('\nfunction ', i + 1)
    kropp = js[i:j]
    assert 'eld-sel-narmaste-bostad' not in kropp, (
        'eldOnBldgSelected ror inte narmaste-bostad-raden')
    assert 'eld-sel-lm-kalla' not in kropp, (
        'eldOnBldgSelected ror inte lm-kalla')
    assert 'eld-sel-fastighetstyp' not in kropp, (
        'eldOnBldgSelected ror inte fastighetstyp-las-raden')


def test_rutan_visar_inte_hamtat_automatiskt_fran_lantmateriet_som_synlig_rad():
    i = _HTML.index("id='eld-sel-lm-kalla'")
    j = _HTML.index('>', i)
    tagg = _HTML[i:j]
    assert 'display:none' in tagg, 'lm-kalla ska vara dold i utgangslaget'
