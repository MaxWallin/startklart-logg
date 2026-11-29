#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''EZ punkt 1-3: requests mot https://startklart.ai.'''
import io
import os
import re
import zipfile

import requests

BAS = 'https://startklart.ai'
HAR = os.path.dirname(os.path.abspath(__file__))
UT = HAR

_PILOTKOD_FIL = os.path.abspath(os.path.join(
    HAR, '..', '..', 'lokal_hemligt', 'pilotkod_e2e.txt'))

# Contura i8 (EN 16510-2-2:2022)
PRODUKT_ID_I8 = '54a0db16-be2f-4c88-b88f-0d122c5ded0d'


def las_pilotkod():
    with open(_PILOTKOD_FIL, 'r', encoding='utf-8') as fh:
        return fh.read().strip()


def _logga(prefix, msg):
    rad = prefix + ': ' + msg
    print(rad)
    return rad


def _planritning_text(zip_bytes):
    import fitz
    with zipfile.ZipFile(io.BytesIO(zip_bytes), 'r') as zf:
        namn = None
        for n in zf.namelist():
            if 'lanritning' in n or 'Planritning' in n:
                namn = n
                break
        if not namn:
            raise RuntimeError('ingen Planritning i zip: ' + str(zf.namelist()))
        data = zf.read(namn)
    doc = fitz.open(stream=data, filetype='pdf')
    texter = []
    for sida in doc:
        texter.append(sida.get_text())
    doc.close()
    return '\n'.join(texter)


def _hamta_zip(sess, api_svar):
    '''api_svar ar JSON-dict med nyckeln "zip" (relativ sokvag).'''
    zpath = api_svar.get('zip')
    if not zpath:
        return None
    r = sess.get(BAS + '/files/' + zpath, timeout=120)
    r.raise_for_status()
    return r.content


def punkt1(resultat):
    r = requests.get(BAS + '/', timeout=30)
    har_pilot = 'pilotruta' in r.text or 'eld-pilot' in r.text or 'pilot' in r.text.lower()
    resultat.append(_logga('P1_GET_ROOT', '%s len=%s pilot=%s' % (r.status_code, len(r.text), har_pilot)))

    r = requests.post(BAS + '/api/pilot/kod', json={'kod': 'ABC-FEL-99'}, timeout=30)
    resultat.append(_logga('P1_FEL_KOD', '%s %s' % (r.status_code, r.text[:120])))

    r = requests.post(BAS + '/api/generate/eldstad',
                       data={'kommun_kod': '0160', 'trakt': 'X', 'enhet': '1'},
                       timeout=30)
    resultat.append(_logga('P1_INGEN_COOKIE', '%s %s' % (r.status_code, r.text[:200])))


def _skaffa_session():
    s = requests.Session()
    s.get(BAS + '/', timeout=30)
    r = s.post(BAS + '/api/pilot/kod', json={'kod': las_pilotkod()}, timeout=30)
    if r.status_code != 200:
        raise RuntimeError('pilot/kod misslyckades: ' + str(r.status_code) + ' ' + r.text[:200])
    return s


def _bygg_lat_lon(sess, kommun_kod, trakt, block, enhet):
    r = sess.post(BAS + '/fastighet/search', json={
        'kommun_kod': kommun_kod, 'trakt': trakt, 'block': block, 'enhet': enhet
    }, timeout=60)
    r.raise_for_status()
    d = r.json()
    kandidater = [b for b in d.get('byggnader', [])
                   if b.get('on_property') and (b.get('andamal') or '').lower().startswith('bostad')]
    if not kandidater:
        kandidater = [b for b in d.get('byggnader', []) if b.get('on_property')]
    kandidater.sort(key=lambda b: b.get('area_kvm') or 0, reverse=True)
    if not kandidater:
        return None, None
    c = kandidater[0]['center']
    return c[0], c[1]


def _form_a():
    return {
        'kommun_kod': '0160',
        'trakt': 'LAH\u00c4LL',
        'block': '12',
        'enhet': '9',
        'eldstad_typ': 'braskamin',
        'antal_vaningar': '1',
        'eldstad_vaning': 'bottenvaning',
        'rokkanal_typ': 'invandig',
        'typ': 'braskamin',
        'produkt_id': PRODUKT_ID_I8,
        'tillverkare': 'NIBE AB',
        'modell': 'i8',
        'rokror_diameter_mm': '150',
        'barande_konstruktion': 'betongplatta',
        'forbranningsluft': 'rumsluft',
        'innervagg_finns': 'ja',
        'innervagg_sidor': 'framfor,vanster',
        'innervagg_brannbar': 'ja',
        'montor_firma': 'Testfirma AB',
    }


def _form_b():
    return {
        'kommun_kod': '0188',
        'trakt': 'MARUM',
        'block': '8',
        'enhet': '32',
        'eldstad_typ': 'braskamin',
        'antal_vaningar': '1',
        'eldstad_vaning': 'bottenvaning',
        'rokkanal_typ': 'invandig',
        'typ': 'braskamin',
        'produkt_id': PRODUKT_ID_I8,
        'tillverkare': 'NIBE AB',
        'modell': 'i8',
        'barande_konstruktion': 'betongplatta',
        'forbranningsluft': 'rumsluft',
        'innervagg_finns': 'nej',
        'montor_firma': 'Testfirma AB',
    }


def _form_c():
    f = _form_a()
    del f['rokror_diameter_mm']
    return f


def _form_d():
    f = _form_a()
    f['vagg_bak_finns'] = 'ja'
    return f


def punkt2(resultat):
    s = _skaffa_session()

    # (a) 0160 med innervagg
    lat_a, lon_a = _bygg_lat_lon(s, '0160', 'LAH\u00c4LL', '12', '9')
    resultat.append(_logga('P2A_BYGG_CENTER', '%s %s' % (lat_a, lon_a)))
    form_a = _form_a()
    form_a['building_lat'] = str(lat_a)
    form_a['building_lon'] = str(lon_a)
    form_a['placement_x'] = '2.0'
    form_a['placement_y'] = '2.0'
    r = s.post(BAS + '/api/generate/eldstad', data=form_a, timeout=180)
    resultat.append(_logga('P2A_STATUS', str(r.status_code)))
    if r.status_code == 200:
        api_svar = r.json()
        resultat.append(_logga('P2A_ZIP_PATH', str(api_svar.get('zip'))))
        resultat.append(_logga('P2A_ZIP_BYTES', str(api_svar.get('zip_bytes'))))
        resultat.append(_logga('P2A_ZIP_COUNT', str(api_svar.get('zip_count'))))
        try:
            content = _hamta_zip(s, api_svar)
            with open(os.path.join(UT, 'zip_a.zip'), 'wb') as fh:
                fh.write(content)
            with zipfile.ZipFile(io.BytesIO(content), 'r') as zf:
                namn = zf.namelist()
            resultat.append(_logga('P2A_ZIP_STORLEK', str(len(content))))
            resultat.append(_logga('P2A_ZIP_FILER', str(namn)))
            txt = _planritning_text(content)
            har_rad = 'Innerv\u00e4gg inom 1 m fr\u00e5n eldstaden: framf\u00f6r, v\u00e4nster' in txt
            resultat.append(_logga('P2A_HAR_INNERV_RAD', str(har_rad)))
            matcher = re.findall(r'\d+,\d+\s*m\b', txt)
            resultat.append(_logga('P2A_METER_ETIKETTER', '%s st: %s' % (len(matcher), matcher[:20])))
            har_avstand = 'Avst\u00e5nd till v\u00e4gg' in txt
            resultat.append(_logga('P2A_HAR_AVSTAND_RUBRIK', str(har_avstand)))
            with open(os.path.join(UT, 'planritning_a.txt'), 'w', encoding='utf-8') as fh:
                fh.write(txt)
        except Exception as e:
            resultat.append(_logga('P2A_PLAN_FEL', str(e)))
    else:
        resultat.append(_logga('P2A_BODY', r.text[:500]))

    # (b) 0188 utan rokrorsdiameter, innervagg nej
    lat_b, lon_b = _bygg_lat_lon(s, '0188', 'MARUM', '8', '32')
    resultat.append(_logga('P2B_BYGG_CENTER', '%s %s' % (lat_b, lon_b)))
    form_b = _form_b()
    form_b['building_lat'] = str(lat_b)
    form_b['building_lon'] = str(lon_b)
    form_b['placement_x'] = '2.0'
    form_b['placement_y'] = '2.0'
    r = s.post(BAS + '/api/generate/eldstad', data=form_b, timeout=180)
    resultat.append(_logga('P2B_STATUS', str(r.status_code)))
    if r.status_code == 200:
        api_svar = r.json()
        resultat.append(_logga('P2B_ZIP_PATH', str(api_svar.get('zip'))))
        resultat.append(_logga('P2B_ZIP_BYTES', str(api_svar.get('zip_bytes'))))
        resultat.append(_logga('P2B_ZIP_COUNT', str(api_svar.get('zip_count'))))
        try:
            content = _hamta_zip(s, api_svar)
            with open(os.path.join(UT, 'zip_b.zip'), 'wb') as fh:
                fh.write(content)
            with zipfile.ZipFile(io.BytesIO(content), 'r') as zf:
                namn = zf.namelist()
            resultat.append(_logga('P2B_ZIP_STORLEK', str(len(content))))
            resultat.append(_logga('P2B_ZIP_FILER', str(namn)))
            txt = _planritning_text(content)
            har_ingen = 'Ingen innerv\u00e4gg inom 1 m' in txt
            resultat.append(_logga('P2B_HAR_INGEN_INNERV', str(har_ingen)))
            with open(os.path.join(UT, 'planritning_b.txt'), 'w', encoding='utf-8') as fh:
                fh.write(txt)
        except Exception as e:
            resultat.append(_logga('P2B_FEL', str(e)))
    else:
        resultat.append(_logga('P2B_BODY', r.text[:500]))

    # (c) 0160 utan rokror_diameter_mm -> 400
    form_c = _form_c()
    form_c['building_lat'] = str(lat_a)
    form_c['building_lon'] = str(lon_a)
    form_c['placement_x'] = '2.0'
    form_c['placement_y'] = '2.0'
    r = s.post(BAS + '/api/generate/eldstad', data=form_c, timeout=60)
    resultat.append(_logga('P2C_STATUS', str(r.status_code)))
    resultat.append(_logga('P2C_BODY', r.text[:300]))

    # (d) vagg_bak_finns -> ignoreras eller 4xx, aldrig 500
    form_d = _form_d()
    form_d['building_lat'] = str(lat_a)
    form_d['building_lon'] = str(lon_a)
    form_d['placement_x'] = '2.0'
    form_d['placement_y'] = '2.0'
    r = s.post(BAS + '/api/generate/eldstad', data=form_d, timeout=180)
    resultat.append(_logga('P2D_STATUS', str(r.status_code)))
    if r.status_code >= 500:
        resultat.append(_logga('P2D_BODY_FEL', r.text[:500]))


def punkt3(resultat):
    s = _skaffa_session()
    r = s.get(BAS + '/', timeout=30)
    html = r.text
    with open(os.path.join(UT, 'index.html'), 'w', encoding='utf-8') as fh:
        fh.write(html)

    # eldp1 ar en <div class='wiz-panel ...' id='eldp1'>. Nasta wiz-panel ar eldp2.
    m = re.search(r"<div class=['\"]wiz-panel[^'\"]*['\"] id=['\"]eldp1['\"]", html)
    eldp1 = ''
    if m:
        start = m.start()
        m2 = re.search(r"<div class=['\"]wiz-panel[^'\"]*['\"] id=['\"]eldp2['\"]", html)
        end = m2.start() if m2 else len(html)
        eldp1 = html[start:end]
    resultat.append(_logga('P3_HTML_eld_map_in_eldp1', str('eld-map' in eldp1)))
    resultat.append(_logga('P3_HTML_eld_bygg_grid_in_eldp1', str('eld-bygg-grid' in eldp1)))
    resultat.append(_logga('P3_HTML_eld_antal_van_in_eldp1', str('eld-antal-van' in eldp1)))
    resultat.append(_logga('P3_HTML_eldp1_len', str(len(eldp1))))
    resultat.append(_logga('P3_HTML_ingen_eld_cv_bldg', str('eld-cv-bldg' not in html)))

    # utanpaliggande: input med name='rokkanal' value='utanpaliggande' disabled
    m = re.search(r"<input[^>]*name=['\"]rokkanal['\"][^>]*value=['\"]utanpaliggande['\"][^>]*>", html)
    if m:
        tag = m.group(0)
        resultat.append(_logga('P3_HTML_utanp_tag', tag))
        resultat.append(_logga('P3_HTML_utanpaliggande_disabled', str('disabled' in tag)))

    resultat.append(_logga('P3_HTML_kommer_snart', str('Kommer snart' in html)))
    resultat.append(_logga('P3_HTML_zooma_ut', str('Zooma ut' in html)))

    r = s.get(BAS + '/static/js/eldstad.js', timeout=30)
    js = r.text
    resultat.append(_logga('P3_ELD_JS_STATUS', str(r.status_code)))
    resultat.append(_logga('P3_ELD_JS_HAR_INNERVAGG_SIDOR', str('innervagg_sidor' in js)))
    resultat.append(_logga('P3_ELD_JS_HAR_VAGG_BAK_FINNS', str('vagg_bak_finns' in js)))

    r = s.get(BAS + '/static/js/ui.js', timeout=30)
    uijs = r.text
    resultat.append(_logga('P3_UI_JS_STATUS', str(r.status_code)))
    # komma till kolon: nummerFiltrera konverterar ',' till ':' via ut += ':'
    rader = []
    for ln in uijs.splitlines():
        if "ut += ':'" in ln:
            rader.append(ln.strip())
    resultat.append(_logga('P3_UI_JS_KOMMA_KOLON_RADER', str(rader[:5])))
    # Dessutom: hela nummerFiltrera-funktionen hanterar bade ',' och ':'
    resultat.append(_logga('P3_UI_JS_HAR_NUMMERFILTRERA', str('function nummerFiltrera' in uijs)))

    # Fastighetssok via POST (route utan /api-prefix)
    r1 = s.post(BAS + '/fastighet/search', json={
        'kommun_kod': '0160', 'trakt': 'LAH\u00c4LL', 'block': '12', 'enhet': '9'
    }, timeout=60)
    resultat.append(_logga('P3_FAST_0160_STATUS', str(r1.status_code)))
    try:
        j1 = r1.json()
        b1 = j1.get('byggnader') if isinstance(j1, dict) else None
        resultat.append(_logga('P3_FAST_0160_BYGG',
                                str(len(b1) if isinstance(b1, list) else j1)[:200]))
    except Exception as e:
        resultat.append(_logga('P3_FAST_0160_FEL', str(e)))

    r2 = s.post(BAS + '/fastighet/search', json={
        'kommun_kod': '0162', 'trakt': 'MENJA', 'block': '', 'enhet': '6'
    }, timeout=60)
    resultat.append(_logga('P3_FAST_0162_STATUS', str(r2.status_code)))
    try:
        j2 = r2.json()
        b2 = j2.get('byggnader') if isinstance(j2, dict) else None
        resultat.append(_logga('P3_FAST_0162_BYGG',
                                str(len(b2) if isinstance(b2, list) else j2)[:200]))
    except Exception as e:
        resultat.append(_logga('P3_FAST_0162_FEL', str(e)))


def main():
    resultat = []
    punkt1(resultat)
    punkt2(resultat)
    punkt3(resultat)
    with open(os.path.join(UT, 'ez_requests.log'), 'w', encoding='utf-8') as fh:
        for r in resultat:
            fh.write(r + '\n')
    print('--- SAMMANFATTNING ---')
    for r in resultat:
        print(r)


if __name__ == '__main__':
    main()
