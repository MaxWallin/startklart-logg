# -*- coding: utf-8 -*-
import json as _json
import os as _os

from ..kommuner.profil import alla_profiler as _alla_profiler

_BYGGR_DIR = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)),
                            '..', 'data', 'byggr')

_BILAGOR_NORRTALJE_RIVNING = {
    'format': 'separata',
    'notering': (
        'Marksektionsritning (f\u00e4lt 3) genereras ej av StartKlart \u2014 '
        'ladda upp manuellt om tillg\u00e4nglig'
    ),
    'falt': [
        {
            'id': 'splan',
            'etikett': 'Situationsplan i skala 1:400, 1:500 eller 1:1000',
            'dokument': ['situationsplan'],
            'skalor': [400, 500, 1000],
            'lage': 'kravs',
            'lage_kalla': None,
        },
        {
            'id': 'kplan',
            'etikett': 'Kontrollplan',
            'dokument': ['kontrollplan'],
            'skalor': None,
            'lage': 'kravs',
            'lage_kalla': None,
        },
        {
            'id': 'marksek',
            'etikett': 'Marksektionsritning i skala 1:100',
            'dokument': [],
            'skalor': [100],
            'lage': 'ej_tillamplig',
            'lage_kalla': None,
        },
        {
            'id': 'splan_karta',
            'etikett': 'Situationsplan/karta som redovisar s\u00f6kt omr\u00e5det',
            'dokument': ['rivningsplan'],
            'skalor': None,
            'lage': 'kravs',
            'lage_kalla': None,
        },
        {
            'id': 'ovriga',
            'etikett': '\u00d6vriga bilagor',
            'dokument': ['fasad_foto'],
            'skalor': None,
            'lage': 'kravs',
            'lage_kalla': None,
        },
    ],
    'samlad_etikett': None,
    'filtyper': ['pdf', 'gif', 'jpeg', 'jpg', 'png', 'tif', 'tiff', 'doc', 'docx'],
    'max_mb': None,
    'kalla': {
        'url': 'https://service.norrtalje.se/PBL',
        'datum': '2026-09-25',
        'beskrivning': 'Norrt\u00e4lje ByggR BankID-genomg\u00e5ng session 47',
    },
}

_BILAGOR_NORRTALJE_KOMPBYGGNAD = {
    'format': 'separata',
    'notering': (
        'Sektionsritning (f\u00e4lt 3) genereras ej av StartKlart \u2014 '
        'ladda upp manuellt om tillg\u00e4nglig'
    ),
    'falt': [
        {
            'id': 'splan',
            'etikett': 'Situationsplan i skala 1:400, 1:500 eller 1:1000',
            'dokument': ['situationsplan'],
            'skalor': [400, 500, 1000],
            'lage': 'kravs',
            'lage_kalla': None,
        },
        {
            'id': 'plan',
            'etikett': 'Planritning i skala 1:100',
            'dokument': ['planritning'],
            'skalor': [100],
            'lage': 'kravs',
            'lage_kalla': None,
        },
        {
            'id': 'sek',
            'etikett': 'Sektionsritning i skala 1:50 eller 1:100',
            'dokument': [],
            'skalor': [50, 100],
            'lage': 'ej_tillamplig',
            'lage_kalla': None,
        },
        {
            'id': 'fasad',
            'etikett': 'Fasadritning i skala 1:100',
            'dokument': ['fasad'],
            'skalor': [100],
            'lage': 'kravs',
            'lage_kalla': None,
        },
        {
            'id': 'ovriga',
            'etikett': '\u00d6vriga bilagor',
            'dokument': [],
            'skalor': None,
            'lage': 'ej_tillamplig',
            'lage_kalla': None,
        },
    ],
    'samlad_etikett': None,
    'filtyper': ['pdf', 'gif', 'jpeg', 'jpg', 'png', 'tif', 'tiff', 'doc', 'docx'],
    'max_mb': None,
    'kalla': {
        'url': 'https://service.norrtalje.se/PBL',
        'datum': '2026-09-25',
        'beskrivning': 'Norrt\u00e4lje ByggR BankID-genomg\u00e5ng session 47',
    },
}

_BILAGOR_TABY_RIVNING = {
    'format': 'separata',
    'falt': [
        {
            'id': 'splan',
            'pbl_id': 'TAB-BYGG-PBL_1156_field',
            'etikett': 'Situationsplan',
            'dokument': ['situationsplan'],
            'skalor': [400, 500, 1000],
            'lage': 'kravs',
            'lage_kalla': None,
        },
        {
            'id': 'fotografi',
            'pbl_id': 'TAB-BYGG-PBL_1160_field',
            'etikett': 'Fotografi',
            'dokument': ['fasad_foto'],
            'skalor': None,
            'lage': 'kravs',
            'lage_kalla': None,
        },
        {
            'id': 'rivningsplan',
            'pbl_id': 'TAB-BYGG-PBL_1164_field',
            'etikett': 'Rivningsplan',
            'dokument': ['rivningsplan'],
            'skalor': None,
            'lage': 'kravs',
            'lage_kalla': None,
        },
        {
            'id': 'ovriga',
            'pbl_id': 'TAB-BYGG-PBL_1121_field',
            'etikett': '\u00d6vriga bilagor',
            'dokument': ['kontrollplan'],
            'skalor': None,
            'lage': 'kravs',
            'lage_kalla': None,
        },
    ],
    'samlad_etikett': None,
    'filtyper': ['pdf', 'gif', 'jpeg', 'jpg', 'png', 'tif', 'tiff', 'doc', 'docx'],
    'max_mb': None,
    'kalla': {
        'url': 'https://service.taby.se/TAB-BYGG-PBL',
        'datum': '2026-09-26',
        'beskrivning': 'T\u00e4by ByggR BankID-genomg\u00e5ng session 54b',
    },
}

_BILAGOR_DEFAULT_ELDSTAD = {
    'format': 'bada',
    'notering': 'Kommunens bilagekrav ej kartlagda \u2014 kontrollera e-tj\u00e4nsten',
    'falt': [
        {
            'id': 'splan',
            'etikett': 'Situationsplan',
            'dokument': ['situationsplan'],
            'skalor': [400, 500, 1000],
            'lage': 'kravs',
            'lage_kalla': None,
        },
        {
            'id': 'plan',
            'etikett': 'Planritning',
            'dokument': ['planritning'],
            'skalor': [100],
            'lage': 'kravs',
            'lage_kalla': None,
        },
        {
            'id': 'fasad',
            'etikett': 'Fasadritning',
            'dokument': ['fasad'],
            'skalor': [100],
            'lage': 'kravs',
            'lage_kalla': None,
        },
        {
            'id': 'ovriga',
            'etikett': '\u00d6vriga bilagor',
            'dokument': ['dop_eldstad', 'dop_skorsten', 'kontrollplan', 'konstruktionshandling'],
            'skalor': None,
            'lage': 'kravs',
            'lage_kalla': None,
        },
    ],
    'samlad_etikett': 'Handlingspaket (alla handlingar i en PDF)',
    'filtyper': ['pdf', 'jpg', 'png'],
    'max_mb': None,
    'kalla': None,
}

_BILAGOR_DEFAULT_RIVNING = {
    'format': 'bada',
    'notering': 'Kommunens bilagekrav ej kartlagda \u2014 kontrollera e-tj\u00e4nsten',
    'falt': [
        {
            'id': 'splan',
            'etikett': 'Situationsplan',
            'dokument': ['situationsplan'],
            'skalor': [400, 500, 1000],
            'lage': 'kravs',
            'lage_kalla': None,
        },
        {
            'id': 'kplan',
            'etikett': 'Kontrollplan',
            'dokument': ['kontrollplan'],
            'skalor': None,
            'lage': 'kravs',
            'lage_kalla': None,
        },
        {
            'id': 'rivplan',
            'etikett': 'Rivningsplan',
            'dokument': ['rivningsplan'],
            'skalor': None,
            'lage': 'kravs',
            'lage_kalla': None,
        },
        {
            'id': 'ovriga',
            'etikett': '\u00d6vriga bilagor',
            'dokument': ['fasad_foto'],
            'skalor': None,
            'lage': 'kravs',
            'lage_kalla': None,
        },
    ],
    'samlad_etikett': 'Handlingspaket (alla handlingar i en PDF)',
    'filtyper': ['pdf', 'jpg', 'png'],
    'max_mb': None,
    'kalla': None,
}

_BILAGOR_DEFAULT_KOMPBYGGNAD = {
    'format': 'bada',
    'notering': 'Kommunens bilagekrav ej kartlagda \u2014 kontrollera e-tj\u00e4nsten',
    'falt': [
        {
            'id': 'splan',
            'etikett': 'Situationsplan',
            'dokument': ['situationsplan'],
            'skalor': [400, 500, 1000],
            'lage': 'kravs',
            'lage_kalla': None,
        },
        {
            'id': 'plan',
            'etikett': 'Planritning',
            'dokument': ['planritning'],
            'skalor': [100],
            'lage': 'kravs',
            'lage_kalla': None,
        },
        {
            'id': 'fasad',
            'etikett': 'Fasadritning',
            'dokument': ['fasad'],
            'skalor': [100],
            'lage': 'kravs',
            'lage_kalla': None,
        },
        {
            'id': 'ovriga',
            'etikett': '\u00d6vriga bilagor',
            'dokument': [],
            'skalor': None,
            'lage': 'ej_tillamplig',
            'lage_kalla': None,
        },
    ],
    'samlad_etikett': 'Handlingspaket (alla handlingar i en PDF)',
    'filtyper': ['pdf', 'jpg', 'png'],
    'max_mb': None,
    'kalla': None,
}

_DEFAULT_ELDSTAD = {
    'fasad_rokkanal_typer': ['invandig', 'utanpaliggande'],
    'fasad_text': 'fasadritning som visar skorstenens h\u00f6jd \u00f6ver tak och nock',
    'fasad_kalla': None,
    'dop_skorsten': {'niva': 'valfri', 'kalla': None},
    'bilagor': _BILAGOR_DEFAULT_ELDSTAD,
}

_TABY_RIVNING = {
    'bilagor': _BILAGOR_TABY_RIVNING,
}

_NORRTALJE_RIVNING = {
    'bilagor': _BILAGOR_NORRTALJE_RIVNING,
}

_DEFAULT_RIVNING = {
    'bilagor': _BILAGOR_DEFAULT_RIVNING,
}

_NORRTALJE_KOMPBYGGNAD = {
    'bilagor': _BILAGOR_NORRTALJE_KOMPBYGGNAD,
}

_DEFAULT_KOMPBYGGNAD = {
    'bilagor': _BILAGOR_DEFAULT_KOMPBYGGNAD,
}

def _eldstad_ur_profiler():
    res = {}
    for kod, profil in _alla_profiler().items():
        if profil.get('pilot'):
            res[kod] = profil['eldstad']
    return res


_KRAV = {
    'eldstad': _eldstad_ur_profiler(),
    'rivning': {
        '0160': _TABY_RIVNING,
        '0188': _NORRTALJE_RIVNING,
    },
    'komplementbyggnad': {
        '0188': _NORRTALJE_KOMPBYGGNAD,
    },
}

_DEFAULTS = {
    'eldstad': _DEFAULT_ELDSTAD,
    'rivning': _DEFAULT_RIVNING,
    'komplementbyggnad': _DEFAULT_KOMPBYGGNAD,
}


def krav_for(kommun_kod, arendetyp):
    """Returns requirement dict for the given municipality and action type.

    Bilage-falt semantics for lage + belagg_typ combinations:
      lage='kravs',  belagg_typ='citat'   — municipality explicitly lists it;
                                             numbered in ZIP (1_Situationsplan.pdf).
      lage='valfri', belagg_typ='citat'   — municipality has field but not required;
                                             StartKlart generates file, unnumbered in ZIP.
      lage='valfri', belagg_typ='internt' — StartKlart does NOT generate a file
                                             (technical limitation); field appears in
                                             etjanst_underlag so customer sees it; no
                                             file added to ZIP.
      lage='ej_tillamplig', belagg_typ='franvaro'  — municipality does not list it
                                             (absence is the evidence); excluded from
                                             ZIP and etjanst API response entirely.
      lage='ej_tillamplig', belagg_typ='internt'   — reserved; prefer valfri+internt
                                             unless field truly must be hidden.
    """
    default = _DEFAULTS.get(arendetyp, _DEFAULT_ELDSTAD)
    krav = _KRAV.get(arendetyp, {}).get(kommun_kod, default)

    json_path = _os.path.join(_BYGGR_DIR, '%s.json' % kommun_kod)
    if not _os.path.exists(json_path):
        return krav

    try:
        with open(json_path, encoding='utf-8') as _fh:
            byggr = _json.load(_fh)
    except (ValueError, TypeError, OSError):
        return krav
    bilagelagen = byggr.get('bilagelagen', {}) if arendetyp == 'eldstad' else {}
    if not bilagelagen or 'bilagor' not in krav:
        return krav

    krav = dict(krav)
    bilagor = dict(krav['bilagor'])
    krav['bilagor'] = bilagor

    existing_ids = {f.get('id') for f in bilagor.get('falt', [])}
    falt_ny = []
    for fdef in bilagor.get('falt', []):
        fid = fdef.get('id')
        if fid in bilagelagen:
            fdef = dict(fdef)
            fdef['lage'] = bilagelagen[fid]['lage']
            fdef['lage_kalla'] = bilagelagen[fid].get('lage_kalla')
        falt_ny.append(fdef)

    for fid, lag in bilagelagen.items():
        if fid not in existing_ids:
            falt_ny.append({'id': fid, 'etikett': fid, 'dokument': [fid],
                            'skalor': None, 'lage': lag['lage'],
                            'lage_kalla': lag.get('lage_kalla')})

    bilagor['falt'] = falt_ny
    return krav
