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
    if not (utan or tung):
        return {'visa': False, 'text': ''}
    if utan:
        return {'visa': True, 'text': UTANPALIGGANDE_TEXT}
    return {'visa': True, 'text': TUNG_TEXT}
