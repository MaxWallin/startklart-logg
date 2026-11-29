# -*- coding: utf-8 -*-
'''Session 651: visa-beslut for eldstadens konstruktionshandling.

Flyttad fran static/js/eldstad.js (eldUpdateKonstruktionshandling).
Regeln: visa ruta om rokkanal_typ == 'utanpaliggande' ELLER eldstaden ar tung.
'tung' bestams av tung_eldstad om angiven, annars av vikt_kg > TUNG_ELDSTAD_KG.
'''
from .produktdata import TUNG_ELDSTAD_KG

UTANPALIGGANDE_TEXT = (
    'Konstruktionshandling tillkommer \u2014 utanp\u00e5liggande skorsten.'
)
TUNG_TEXT = (
    'Konstruktionshandling tillkommer \u2014 eldstadens vikt \u00e4r '
    '\u00f6ver 400 kg.'
)
BANNER_TEXT_OKAND_VIKT = (
    'Om eldstaden v\u00e4ger mer \u00e4n 400 kg m\u00e5ste du bifoga en '
    'konstruktionshandling till din ans\u00f6kan till kommunen.'
)


def _ar_tung(vikt_kg, tung_eldstad):
    if tung_eldstad is not None:
        return bool(tung_eldstad)
    if vikt_kg is None:
        return False
    try:
        return float(vikt_kg) > TUNG_ELDSTAD_KG
    except (TypeError, ValueError):
        return False


def berakna(vikt_kg, rokkanal_typ, tung_eldstad=None):
    utan = rokkanal_typ == 'utanpaliggande'
    tung = _ar_tung(vikt_kg, tung_eldstad)
    svar = {'banner_text_okand_vikt': BANNER_TEXT_OKAND_VIKT}
    if not (utan or tung):
        svar['visa'] = False
        svar['text'] = ''
        return svar
    svar['visa'] = True
    svar['text'] = UTANPALIGGANDE_TEXT if utan else TUNG_TEXT
    return svar
