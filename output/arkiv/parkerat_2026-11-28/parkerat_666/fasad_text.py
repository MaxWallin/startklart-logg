# -*- coding: utf-8 -*-
'''Session 666 (skydd C2c): BFS 2024:7 och NVI/Premodul-mynningstexter byggs
pa servern. Funktionen tar rokkanal_typ och metadatafalten som returneras
fran fasadritning_meta och levererar fardiga strangar for fasad_forhandsvisning-
routen. Klienten (static/js/eldstad.js) laser strangarna och bestammer bara
synlighet.'''


def _fmt_komma(x, dec):
    try:
        v = float(x)
    except (TypeError, ValueError):
        return ''
    return (('%.' + str(dec) + 'f') % v).replace('.', ',')


def _ar_tal(v):
    if isinstance(v, bool):
        return False
    return isinstance(v, (int, float))


def bygg_fasad_texter(rokkanal_typ, hojd, fall, topp, nock):
    skorsten_rad = None
    varning_ny = None
    krav_befintlig = None
    varning_befintlig = None
    mynning_rad = None
    if _ar_tal(hojd) and _ar_tal(fall):
        h = _fmt_komma(hojd, 1)
        f = str(int(fall)) if float(fall).is_integer() else str(fall)
        skorsten_rad = (
            'Skorstenens h\u00f6jd \u00f6ver taket ber\u00e4knas enligt '
            'BFS 2024:7 4 kap. 16 \u00a7: ' + h
            + ' m \u00f6ver takt\u00e4ckningen (fall ' + f
            + ' enligt tillverkarnas anvisningar).')
        krav_befintlig = (
            'Krav (BFS 2024:7 4 kap. 16 \u00a7): minst ' + h
            + ' m \u00f6ver takt\u00e4ckningen (fall ' + f
            + ' enligt tillverkarnas anvisningar).')
    if _ar_tal(hojd):
        hT = _fmt_komma(hojd, 1)
        varning_ny = (
            'Under kravet (BFS 2024:7 4 kap. 16 \u00a7): minst ' + hT
            + ' m \u00f6ver takt\u00e4ckningen enligt tillverkarnas '
            'anvisningar.')
        varning_befintlig = (
            'Skorstenen uppfyller inte kravet '
            '(BFS 2024:7 4 kap. 16 \u00a7, minst '
            + hT + ' m \u00f6ver takt\u00e4ckningen). Fr\u00e5ga kommunen '
            'om den godtar befintlig skorsten eller om den m\u00e5ste '
            'h\u00f6jas.')
    if (rokkanal_typ != 'befintlig' and _ar_tal(topp) and _ar_tal(nock)
            and float(topp) < float(nock)):
        mynning_rad = (
            'Flera skorstenstillverkare (bl.a. NVI 3000, Premodul) '
            'anger att mynningen ska n\u00e5 \u00f6ver nock. '
            'Kontrollera monteringsanvisningen f\u00f6r den skorsten '
            'du monterar.')
    return {
        'bfs_skorsten_rad': skorsten_rad,
        'bfs_varning_ny': varning_ny,
        'bfs_krav_befintlig': krav_befintlig,
        'bfs_varning_befintlig': varning_befintlig,
        'mynning_rad': mynning_rad,
    }
