#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''Session 391: manuell komplettering av stos_per_rad.json for de 7 tydliga
men svarextraherade modellerna (TL Style, i51, i8 Cosi).'''
import csv
import json
import os

ROOT = os.path.dirname(os.path.abspath(__file__))


MANUELL = {
    # id -> (mm, inv/utv, kalla-url, citat)
    # 510 TL Style x2 (Premodul 150 enligt Contura-svar 2026-11-04)
    'b10dd17f-f3cb-4f14-a8b5-19fdf225ffc1': (150, 'utvandigt',
        'https://www.contura.eu/download/18.2454657e177887517b51f53/1788430943973/iav_contura_510tl_style_global.pdf',
        'lamplig dimension pa rokkanalen ar \u00d8130 till \u00d8150 mm (TL Style: Premodul 150)'),
    'bff834bf-8ede-40a7-a1c0-37772ae29813': (150, 'utvandigt',
        'https://www.contura.eu/download/18.2454657e177887517b51f53/1788430943973/iav_contura_510tl_style_global.pdf',
        'lamplig dimension pa rokkanalen ar \u00d8130 till \u00d8150 mm (TL Style: Premodul 150)'),
    # 556 TL Style x2
    'bc6ba815-4079-4791-a906-b3eb9787c9c0': (150, 'utvandigt',
        'https://www.contura.eu/download/18.2454657e177887517b51f54/1788430944087/iav_contura_556tl_style_global.pdf',
        'TL Style: Premodul 150 enligt Contura-svar 2026-11-04'),
    'c8bbec52-0f38-403c-8cb1-f20fa7fb324f': (150, 'utvandigt',
        'https://www.contura.eu/download/18.2454657e177887517b51f54/1788430944087/iav_contura_556tl_style_global.pdf',
        'TL Style: Premodul 150 enligt Contura-svar 2026-11-04'),
    # i51 x2 - anvisning (no-sprak): Tilkoblingsstussens diameter O 150 mm utv.
    'd523573f-5548-4abc-a47e-4fa45be70cf5': (150, 'utvandigt',
        'https://www.contura.eu/download/18.7dceffdb17b8178063c97e0/1644221436261/iav_Contura_i51_plat_sten_no.pdf',
        'Tilkoblingsstussens diameter \u00d8 150 mm utv. (NO-anvisning, sida 5)'),
    '7a6df768-ec25-4a6e-ac2d-999b303d583d': (150, 'utvandigt',
        'https://www.contura.eu/download/18.7dceffdb17b8178063c97e0/1644221436261/iav_Contura_i51_plat_sten_no.pdf',
        'Tilkoblingsstussens diameter \u00d8 150 mm utv. (NO-anvisning, sida 5)'),
    # i8 Cosi (icke-Low) - anvisning: A. Utv. O150 mm
    'f532b978-f4e8-4bdd-b8e8-f377c0378f7c': (150, 'utvandigt',
        'https://www.contura.eu/download/18.741cb2161771c39fba0689a/1793092844468/iav_contura_i8_cosi_high_global.pdf',
        'A. Utv. \u00d8150 mm (anvisning, sida 3)'),
}


def main():
    with open(os.path.join(ROOT, 'stos_per_rad.json')) as f:
        rows = json.load(f)
    per_id = {r['id']: r for r in rows}
    for pid, (mm, iv, u, citat) in MANUELL.items():
        if pid not in per_id:
            continue
        rec = per_id[pid]
        if rec['stos_mm'] is None:
            rec['stos_mm'] = mm
            rec['invandigt_utvandigt'] = iv
            rec['kallor'].append('MANUELL: ' + u)
            rec['rader'].append(citat)
    with open(os.path.join(ROOT, 'stos_per_rad.json'), 'w') as f:
        json.dump(rows, f, ensure_ascii=False, indent=2)
    kanda = sum(1 for r in rows if r['stos_mm'])
    print('EFTER MANUELL: kanda=%d okanda=%d' % (kanda, 68 - kanda))


if __name__ == '__main__':
    main()
