# -*- coding: utf-8 -*-
'''Session 546: matpunkt for takbelaggning = skorstenens verkliga bredd.

Ritningen, NVI-kravet och meta ska alla matta taktackningen vid skorstenens
verkliga bredd (anvandare > Neon > standard 0,25). Skarmbildens fall har
sadeltak 27 grader, vagghojd 2,70, befintlig uppmatt 1,0 m, skorstenbredd
0,25 m, cc ca 0,77 m: ritningens 'Skorsten over taktackning',
ANMARKNINGAR-raden och meta skorsten_over_takbelaggning_m blir alla 1,0 m,
och uppfyllt-bedomningen laser samma takbelaggningshojd. NVI 3000 (bredd
0,224 m som finns i Neon) ger en annan takbelaggningshojd an standarden
0,25, vilket bevisar att matpunkten verkligen foljer bredden.'''
import io

import pymupdf

from startklart.generators.fasadritning import rita_fasadritning


def _bas(**kw):
    bas = dict(
        kommunnamn='T\u00e4by', beteckning='T\u00e4by Lah\u00e4ll 12:9',
        langd_m=10.0, bredd_m=8.70, takform='sadeltak',
        vagghojd_m=2.70, taklutning_grader=27.0, nockhojd_m=4.92,
        skorsten_over_nock_m=None,
        skorsten_x_m=5.0, skorsten_y_m=3.58,
        polygon=[(0, 0), (10, 0), (10, 8.70), (0, 8.70)],
        skorsten_punkt=(5.0, 3.58),
        rokkanal_typ='befintlig', _utanpa_nearest=None,
        befintlig_skorsten_hojd_over_tak_m=1.0,
        skorsten_bredd_m=0.25,
    )
    bas.update(kw)
    return bas


def _pdf_text(pdf_bytes):
    doc = pymupdf.open(stream=pdf_bytes, filetype='pdf')
    text = ''.join(p.get_text() for p in doc)
    doc.close()
    return text


def test_meta_skorsten_over_taktackning_ar_1_0():
    _, _, meta = rita_fasadritning(_bas())
    assert meta['skorsten_over_takbelaggning_m'] == 1.0


def test_ritning_skorsten_over_takbelaggning_ar_1_00():
    pdf_b, _, _ = rita_fasadritning(_bas())
    text = _pdf_text(pdf_b)
    assert 'Skorsten \u00f6ver takbel\u00e4ggning 1,00 m' in text


def test_anmarkningar_skorsten_over_taktackning_ar_1_0():
    pdf_b, _, meta = rita_fasadritning(_bas())
    text = _pdf_text(pdf_b)
    hojd = meta['nvi_min_over_taktackning_m']
    assert hojd == 1.0
    assert ('minst 1,0 m \u00f6ver takt\u00e4ckningen') in text
    assert '1,0 m \u00f6ver takt\u00e4ckningen (uppm\u00e4tt)' in text


def test_uppfyllt_laser_samma_takhojd_som_ritningen():
    _, _, meta = rita_fasadritning(_bas())
    assert meta['uppfyllt'] is True
    assert -0.005 <= meta['marginal_m'] <= 0.005
    assert meta['skorsten_over_takbelaggning_m'] == 1.0


def test_nvi3000_0_224_ger_annan_takhojd_an_0_25():
    _, _, meta_std = rita_fasadritning(_bas(skorsten_bredd_m=0.25))
    _, _, meta_nvi = rita_fasadritning(
        _bas(skorsten_bredd_m=0.224,
              befintlig_skorsten_hojd_over_tak_m=None,
              rokkanal_typ='invandig',
              skorsten_over_nock_m=1.5))
    _, _, meta_std_ref = rita_fasadritning(
        _bas(skorsten_bredd_m=0.25,
              befintlig_skorsten_hojd_over_tak_m=None,
              rokkanal_typ='invandig',
              skorsten_over_nock_m=1.5))
    tb_nvi = round(meta_nvi['nockhojd_m']
                    + meta_nvi['skorsten_over_nock_m']
                    - meta_nvi['skorsten_over_takbelaggning_m'], 3)
    tb_std = round(meta_std_ref['nockhojd_m']
                    + meta_std_ref['skorsten_over_nock_m']
                    - meta_std_ref['skorsten_over_takbelaggning_m'], 3)
    assert tb_nvi != tb_std


def test_cc_omkring_0_77():
    _, _, meta = rita_fasadritning(_bas())
    assert abs(meta['avstand_cc_nock_m'] - 0.77) < 0.01
