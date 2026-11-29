#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''Session 391 slutsteg: skriv contura_68.csv och 391_kartlaggning_resultat.md.
Grupperar enligt G1 (stos 150 -> 150), G2 (annat matt), G3 (ingen uppgift),
G4 (kakelugn/kassett).'''
import csv
import json
import os

ROOT = os.path.dirname(os.path.abspath(__file__))

G4_KAKELUGNAR = {
    'Allmoge 520', 'Allmoge 521', 'Allmoge 523', 'Allmoge 524',
    'Carina 522', 'Sonya 503',  # 500-serien kassett
    'Duo 103', 'Herrg\u00e5rd Classic 201', 'Rustik 101', 'Safir Classic 205',  # 200-serien insats
}


def grupp(r):
    if r['modell'] in G4_KAKELUGNAR:
        return 'G4'
    if r['stos_mm'] == 150:
        return 'G1'
    if r['stos_mm'] is not None:
        return 'G2'
    return 'G3'


def main():
    with open(os.path.join(ROOT, 'stos_per_rad.json')) as f:
        rows = json.load(f)
    # CSV
    csv_path = os.path.join(ROOT, 'contura_68.csv')
    with open(csv_path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['grupp', 'id', 'modell', 'en_standard', 'dop_nummer',
                    'stos_mm', 'invandigt_utvandigt', 'kalla_url', 'citat'])
        for r in sorted(rows, key=lambda x: (grupp(x), x['modell'])):
            g = grupp(r)
            kalla = (r['kallor'][0] if r['kallor'] else '')
            # urval av citat: forsta raden, som mest upplysande
            citat = (r['rader'][0][:120] if r['rader'] else '')
            w.writerow([g, r['id'], r['modell'], r['en_standard'] or '', r['dop_nummer'] or '',
                        r['stos_mm'] or '', r['invandigt_utvandigt'] or '', kalla, citat])
    print('CSV:', csv_path)

    # Summering
    g_list = {'G1': [], 'G2': [], 'G3': [], 'G4': []}
    for r in rows:
        g_list[grupp(r)].append(r)

    lines = []
    lines.append('# Session 391 - Kartlaggning stosmatt for 68 Contura (ingen skrivning)')
    lines.append('')
    lines.append('Datum: 2026-11-04. Baslinje: cc12ea16e741e8e9bac2cc42dca5f26b28e4bb12 (main).')
    lines.append('Kalla: Contura-svar 2026-11-04 (inbox/dop/contura_svar_2026-11-04.md) + anvisningar pa www.contura.eu.')
    lines.append('')
    lines.append('## Sammanfattning')
    lines.append('')
    lines.append('| Grupp | Antal | Beskrivning |')
    lines.append('|-------|------:|-------------|')
    lines.append('| G1 | %d | Stos 150 mm -> rokrorsdiameter 150 mm (Contura-svar 2026-11-04) |' % len(g_list['G1']))
    lines.append('| G2 | %d | Annat stosmatt (125, 126, 200 mm) |' % len(g_list['G2']))
    lines.append('| G3 | %d | Ingen stosuppgift hittad |' % len(g_list['G3']))
    lines.append('| G4 | %d | Kakelugn/kassett (200- och 500-serien) - annan anslutning |' % len(g_list['G4']))
    lines.append('| Totalt | %d |  |' % sum(len(v) for v in g_list.values()))
    lines.append('')

    lines.append('## G1 - Stos 150 mm (%d modeller)' % len(g_list['G1']))
    lines.append('')
    lines.append('Forslag: skriv `specs.rokror_diameter_mm = 150` och `kalla_falt.rokror_diameter_mm = "Contura 2026-11-04 (stos enligt anvisning)"`. Samma monster som session 386/388.')
    lines.append('')
    lines.append('| Modell | id | Kalltext |')
    lines.append('|--------|----|----------|')
    for r in sorted(g_list['G1'], key=lambda x: x['modell']):
        k = (r['rader'][0] if r['rader'] else '').replace('|', '/')[:90]
        lines.append('| %s | %s | %s |' % (r['modell'], r['id'][:8], k))
    lines.append('')

    lines.append('## G2 - Annat stosmatt (%d modeller)' % len(g_list['G2']))
    lines.append('')
    lines.append('Varje rad ar en egen modell/DoP-kombination. Dessa ar INTE 150 mm. Rokrorsdiameter ska inte sattas till 150 utan en modell-specifik kalla.')
    lines.append('')
    lines.append('| Modell | id | stos_mm | inv/utv | Kalltext |')
    lines.append('|--------|----|---------|---------|----------|')
    for r in sorted(g_list['G2'], key=lambda x: (x['stos_mm'], x['modell'])):
        k = (r['rader'][0] if r['rader'] else '').replace('|', '/')[:90]
        lines.append('| %s | %s | %s | %s | %s |' % (r['modell'], r['id'][:8], r['stos_mm'], r['invandigt_utvandigt'] or '', k))
    lines.append('')

    lines.append('## G3 - Ingen stosuppgift hittad (%d modeller)' % len(g_list['G3']))
    if g_list['G3']:
        for r in sorted(g_list['G3'], key=lambda x: x['modell']):
            lines.append('- %s (%s)' % (r['modell'], r['id']))
    else:
        lines.append('')
        lines.append('(inga)')
    lines.append('')

    lines.append('## G4 - Kakelugn/kassett (%d modeller)' % len(g_list['G4']))
    lines.append('')
    lines.append('200- och 500-serien ar Conturakassetter som placeras i befintlig oppen spis / murad eldstad. Anvisningen anger krav pa skorsten (rokkanalens area/langd), men ingen separat stosdiameter som vanliga braskaminer har. Motivering: dessa produkter har `kalla_falt` som delar DoP-nummer pa seriens standardblad (C200-CPR-130625-SE-1, C500-CPR-130625-SE-1) och de har inte stos_ytterdiameter_mm i registret.')
    lines.append('')
    lines.append('| Modell | id | en_standard | dop_nummer |')
    lines.append('|--------|----|-------------|------------|')
    for r in sorted(g_list['G4'], key=lambda x: x['modell']):
        lines.append('| %s | %s | %s | %s |' % (r['modell'], r['id'][:8], r['en_standard'] or '', r['dop_nummer'] or ''))
    lines.append('')

    lines.append('## Forslag pa skript (G1, kraver Max godkanner)')
    lines.append('')
    lines.append('Likande `scripts/skriv_rokror_388.py`:')
    lines.append('- Urval: de %d G1-produkterna (ids finns i `output/kartlaggning_391/contura_68.csv`).' % len(g_list['G1']))
    lines.append('- UPDATE: `specs.rokror_diameter_mm = 150` och `kalla_falt.rokror_diameter_mm = "Contura 2026-11-04 (stos enligt anvisning)"`.')
    lines.append('- Dry-run default; skrivning kraver `--apply --bekrafta %d`.' % len(g_list['G1']))
    lines.append('- Rorer inte flaggor; inga raderade falt.')
    lines.append('')
    lines.append('G2/G3/G4 kraver separat utredning per modell.')
    lines.append('')
    lines.append('## Kallor')
    lines.append('')
    lines.append('- `inbox/dop/contura_svar_2026-11-04.md` - Conturas mejlsvar.')
    lines.append('- `inbox/dop/contura_iav_281/` - cachade anvisningar for Style-serien.')
    lines.append('- `inbox/dop/contura_anvisning*.jsonl` - tidigare extraherade utdrag.')
    lines.append('- `output/kartlaggning_391/cache_pdf/` - nya anvisningar hamtade session 391 (30+ PDF, 2 s mellan anrop).')
    lines.append('- `output/kartlaggning_391/stos_per_rad.json` - detaljerad kallstrukur per produkt.')

    out = '/Users/max/StartKlart/output/spec/391_kartlaggning_resultat.md'
    with open(out, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines))
    print('MD:', out)


if __name__ == '__main__':
    main()
