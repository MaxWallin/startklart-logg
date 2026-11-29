#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''Hittar 2 villa-kandidater per kommun via Lantmateriet-modulen.'''
import os, sys, csv, random
sys.path.insert(0, '/Users/max/StartKlart')

import geopandas as gpd

from startklart.deps import lm

KOMMUNER = ['0191', '0139', '0184', '0183', '0114', '0187', '0380']
UT = '/Users/max/StartKlart/output/kartlaggning_694/testfastigheter_forslag.csv'
LOG = '/Users/max/StartKlart/output/kartlaggning_694/testfastigheter_logg.txt'
DATA_DIR = '/Users/max/StartKlart/startklart/data'

ANROP = 0
LOGG = []

def log(msg):
    print(msg)
    LOGG.append(msg)

def ladda(sub, kod):
    global ANROP
    cache = os.path.join(DATA_DIR, '%s_%s' % (sub, kod))
    om_cache = os.path.isdir(cache)
    if sub == 'fi':
        p = lm.download_fastighetsindelning(kod)
    else:
        p = lm.download_byggnader(kod)
    if not om_cache:
        ANROP += 1
        log('  anrop LM %s %s (nytt)' % (sub, kod))
    return p


def hitta_kandidater(kod, n=2):
    fi_path = ladda('fi', kod)
    bg_path = ladda('byggnad', kod)

    fi = gpd.read_file(fi_path, layer='registerenhetsomradesyta')
    fi = fi[fi['objekttyp'] == 'fastighetsomr\u00e5de'].copy()
    fi = fi.reset_index(drop=True)
    bg = gpd.read_file(bg_path, layer='byggnad')
    smahus = bg[bg['andamal1'].astype(str).str.contains(
        'Sm\u00e5hus friliggande', na=False)].copy()
    log('  fi fastighetsomrade=%d, smahus friliggande=%d' % (len(fi), len(smahus)))

    if len(smahus) == 0 or len(fi) == 0:
        return []

    fi_sindex = fi.sindex

    kandidater = []
    inds = list(range(len(smahus)))
    random.seed(694 + int(kod))
    random.shuffle(inds)

    tried = 0
    for i in inds:
        if len(kandidater) >= n or tried >= 1500:
            break
        tried += 1
        row = smahus.iloc[i]
        g = row.geometry
        if g is None or g.is_empty:
            continue
        c = g.representative_point()
        matches_idx = list(fi_sindex.intersection((c.x, c.y, c.x, c.y)))
        if not matches_idx:
            continue
        hit_rows = fi.iloc[matches_idx]
        hit = hit_rows[hit_rows.geometry.apply(
            lambda poly: poly is not None and poly.contains(c))]
        if hit.empty:
            continue
        frow = hit.iloc[0]
        import math
        trakt_raw = frow.get('trakt')
        block_raw = frow.get('block')
        enhet_raw = frow.get('enhet')
        def _s(v):
            if v is None:
                return ''
            if isinstance(v, float) and math.isnan(v):
                return ''
            return str(v).strip()
        trakt = _s(trakt_raw)
        block = _s(block_raw)
        enhet = _s(enhet_raw)
        if enhet.endswith('.0'):
            enhet = enhet[:-2]
        if block.endswith('.0'):
            block = block[:-2]
        if not trakt:
            continue
        if block and block != '0':
            beteckning = trakt + ' ' + block + ':' + enhet
        else:
            beteckning = trakt + ' ' + enhet

        fastighet_geom = frow.geometry
        bg_in = smahus[smahus.geometry.intersects(fastighet_geom)]
        if len(bg_in) != 1:
            continue

        bya = float(g.area)
        bygg_typ = str(row.get('objekttyp') or '').strip()

        if any(k['fastighet'] == beteckning for k in kandidater):
            continue

        kandidater.append({
            'kommun_kod': kod,
            'fastighet': beteckning,
            'adress': '',
            'byggnadstyp': bygg_typ or 'Smahus friliggande',
            'bya': round(bya, 1),
            'kalla': 'LM GPKG',
        })

    log('  provade=%d, valda=%d' % (tried, len(kandidater)))
    return kandidater


def main():
    os.makedirs(os.path.dirname(UT), exist_ok=True)
    alla = []
    for kod in KOMMUNER:
        log('== %s ==' % kod)
        try:
            k = hitta_kandidater(kod, 2)
            for r in k:
                log('    %s | %s | BYA %s m^2' % (r['fastighet'], r['byggnadstyp'], r['bya']))
            alla += k
        except Exception as e:
            log('  FEL %s: %s' % (kod, e))

    log('LM-anrop (nya nedladdningar): %d' % ANROP)

    with open(UT, 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f, delimiter=';')
        w.writerow(['kommun_kod', 'fastighet', 'adress', 'byggnadstyp', 'bya', 'kalla'])
        for r in alla:
            w.writerow([r['kommun_kod'], r['fastighet'], r['adress'],
                        r['byggnadstyp'], r['bya'], r['kalla']])
    with open(LOG, 'w', encoding='utf-8') as f:
        f.write('\n'.join(LOGG) + '\n')
    log('CSV -> %s' % UT)
    log('%d rader totalt' % len(alla))


if __name__ == '__main__':
    main()
