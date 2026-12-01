# -*- coding: utf-8 -*-
'''Session 717b: generera lasbar textdump av kundguidens steg for 10 kommuner.
Standardfall: Contura 556 Style + NVI 2000 utanpaliggande ny skorsten i
enbostadshus. Entreprenor "Eldab AB". Ingen PDF skrivs.
Laser profilen + byggr/*.json via befintliga funktioner.'''
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, ROOT)

from startklart.generators.kundguide import _bygg_steg, _bygg_noter, _undertext
from startklart.mejl.upload import upload_rader, etjanst_lank

KOMMUNER = [
    ('0160', 'T\u00e4by'),
    ('0115', 'Vallentuna'),
    ('0188', 'Norrt\u00e4lje'),
    ('0117', '\u00d6ster\u00e5ker'),
    ('0162', 'Danderyd'),
    ('0123', 'J\u00e4rf\u00e4lla'),
    ('0163', 'Sollentuna'),
    ('0186', 'Liding\u00f6'),
    ('2380', '\u00d6stersund'),
    ('2580', 'Lule\u00e5'),
]


def _tabell_text(tabell):
    rader = ['    Huvud: %s | %s' % tuple(tabell.get('huvud', ('?', '?')))]
    for r in tabell.get('rader', []):
        if len(r) >= 2:
            etikett = r[0]
            innehall = r[1]
            if isinstance(innehall, list):
                bitar = []
                for f in innehall:
                    if isinstance(f, dict):
                        bitar.append('[%s]' % (f.get('text') or f.get('etikett') or ''))
                    else:
                        bitar.append(str(f))
                vardestr = '; '.join(bitar)
            else:
                vardestr = str(innehall)
            rader.append('    - %s: %s' % (etikett, vardestr))
    return '\n'.join(rader)


def _steg_text(steg):
    ut = []
    for i, s in enumerate(steg, 1):
        rubrik = s.get('rubrik', '')
        text = (s.get('text') or '').replace('<b>', '').replace('</b>', '')
        ut.append('%d. %s' % (i, rubrik))
        if text:
            ut.append('   %s' % text)
        if 'tabell' in s:
            ut.append(_tabell_text(s['tabell']))
    return '\n'.join(ut)


def _standard_dokument():
    '''Standardfall: ny braskamin + ny skorsten. Dokument som ett riktigt
    arende skulle ha i zip.'''
    return {
        'situationsplan': '/tmp/1_Situationsplan.pdf',
        'planritning': '/tmp/2_Planritning.pdf',
        'fasad': '/tmp/fasad.pdf',
        'dop_eldstad': '/tmp/3_Prestandadeklaration_eldstad.pdf',
        'dop_skorsten': '/tmp/3b_Prestandadeklaration_skorsten.pdf',
        'kontrollplan': '/tmp/4_Kontrollplan.pdf',
    }


def _standard_etjanst_falt(kod):
    '''Realistiska indata: Contura 556 Style (163 kg) + NVI 2000 utanpaliggande,
    Eldab AB installatorer, enbostadshus. Kommunen 0123 saknar installator
    som falt, men vardet skadar inte nagra tester - _sok_i_falt matchar bara
    nar kallan finns i profilen.'''
    return [
        {'etikett': 'M\u00e4rke och modell p\u00e5 eldstaden',
         'varde': 'Contura 556 Style'},
        {'etikett': 'M\u00e4rke och modell p\u00e5 r\u00f6kkanalen',
         'varde': 'NVI 2000'},
        {'etikett': 'Vikt p\u00e5 eldstaden', 'varde': '163 kg'},
        {'etikett': 'Vilken slags konstruktion eldstaden placeras p\u00e5',
         'varde': 'Platta p\u00e5 mark'},
        {'etikett': 'Vem eller vilket f\u00f6retag som utf\u00f6r installationen',
         'varde': 'Eldab AB'},
    ]


def _standard_arcname_map():
    return {
        '1_Situationsplan.pdf': 'situationsplan',
        '2_Planritning.pdf': 'planritning',
        '3_Prestandadeklaration_eldstad.pdf': 'dop_eldstad',
        '4_Kontrollplan.pdf': 'kontrollplan',
        'fasad.pdf': 'fasad',
    }


def generera(kod, namn, output_dir):
    dokument = _standard_dokument()
    arcname_map = _standard_arcname_map()
    etjanst_falt = _standard_etjanst_falt(kod)
    steg, ej_ver = _bygg_steg(
        kod, 'eldstad', dokument, arcname_map, etjanst_falt,
        rokkanal_typ='utanpaliggande', kundflode=True,
        firma='Eldab AB',
    )
    bilagor, _ = upload_rader(
        kod, 'eldstad', dokument, arcname_map, 'utanpaliggande',
    )
    noter = _bygg_noter('eldstad', [], firma='Eldab AB',
                        kundflode=True, utan_montor=False)
    undertext = _undertext('eldstad', namn, '')
    url = etjanst_lank(kod) or ''

    out = []
    out.append('# Kundguide (Contura 556 Style + NVI 2000 utanpaliggande '
               'ny skorsten, enbostadshus, Eldab AB)')
    out.append('Kommun: %s (%s)' % (namn, kod))
    out.append('E-tjanst: %s' % url)
    out.append('Undertext: %s' % ' | '.join(undertext))
    out.append('')
    out.append('## Bilagor (upload_rader)')
    for b in bilagor:
        rad = '- id=%s etikett=%s lage=%s' % (
            b.get('id') or '?', b.get('etikett', ''), b.get('lage', '?'),
        )
        filer = b.get('filer') or []
        bitar = []
        for f in filer:
            if isinstance(f, dict):
                bitar.append('[%s]' % (f.get('text') or ''))
            else:
                bitar.append(str(f))
        if bitar:
            rad += ' filer=%s' % '; '.join(bitar)
        out.append(rad)
    out.append('')
    out.append('## Steg')
    out.append(_steg_text(steg))
    out.append('')
    out.append('## Noter')
    for n in noter:
        out.append('- %s' % n)
    if ej_ver:
        out.append('')
        out.append('## Ej verifierade')
        for e in ej_ver:
            out.append('- %s' % e)

    path = os.path.join(output_dir, 'guide_%s.txt' % kod)
    with open(path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(out) + '\n')
    return path


def main():
    out_dir = os.path.join(ROOT, 'output', 'kartlaggning_717b')
    os.makedirs(out_dir, exist_ok=True)
    for kod, namn in KOMMUNER:
        try:
            p = generera(kod, namn, out_dir)
            print('OK %s -> %s' % (kod, p))
        except Exception as e:
            print('FEL %s: %r' % (kod, e))


if __name__ == '__main__':
    main()
