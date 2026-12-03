# -*- coding: utf-8 -*-
'''Session 745: regenerera kundguide-textdump i output/kartlaggning_745/
for alla kommuner som ingick i 744 + nya 0114 Upplands Vasby.

Produktionslikt arcname_map: basename(src) -> arcname_i_zip
(i stallet for 744:s inverterade mapping som visade interna id:n).'''
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, ROOT)

from startklart.generators.kundguide import _bygg_steg, _bygg_noter, _undertext
from startklart.mejl.upload import upload_rader, etjanst_lank
from startklart.kommuner.profil import ProfilFel, rensa_cache, las_profil

KOMMUNER = [
    ('0114', 'Upplands V\u00e4sby'),
    ('0380', 'Uppsala'),
    ('0191', 'Sigtuna'),
    ('0184', 'Solna'),
    ('0183', 'Sundbyberg'),
    ('0139', 'Upplands-Bro'),
    ('0187', 'Vaxholm'),
    ('0186', 'Liding\u00f6'),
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


def _standard_dokument(tmpdir):
    '''Returnera dokument med realistiska temp-sokvagar (basename != arcname).

    I produktionen ar `dokument[nyckel]` en sokvag till en temp-fil vars
    basename inte ar zip-arcnamnet; arcname_map oversatter temp-basename ->
    zip-arcname. 744:s gen_guide.py vande mappen bakfram och visade interna
    nycklar som filnamn - detta ar den ratta riktningen.'''
    return {
        'situationsplan': os.path.join(tmpdir, 'situationsplan.pdf'),
        'planritning': os.path.join(tmpdir, 'planritning.pdf'),
        'dop_eldstad': os.path.join(tmpdir, 'dop_eldstad.pdf'),
        'dop_skorsten': os.path.join(tmpdir, 'dop_skorsten.pdf'),
        'kontrollplan': os.path.join(tmpdir, 'kontrollplan.pdf'),
    }


def _standard_arcname_map():
    return {
        'situationsplan.pdf': '1_Situationsplan.pdf',
        'planritning.pdf': '2_Planritning.pdf',
        'dop_eldstad.pdf': '3_Prestandadeklaration_eldstad.pdf',
        'dop_skorsten.pdf': '3b_Prestandadeklaration_skorsten.pdf',
        'kontrollplan.pdf': '4_Kontrollplan.pdf',
    }


def generera(kod, namn, output_dir, tmpdir):
    rensa_cache()
    dokument = _standard_dokument(tmpdir)
    arcname_map = _standard_arcname_map()
    out = []
    out.append('# Kundguide (standardfall ny braskamin + ny invandig skorsten)')
    out.append('Kommun: %s (%s)' % (namn, kod))
    try:
        steg, ej_ver = _bygg_steg(
            kod, 'eldstad', dokument, arcname_map, [],
            rokkanal_typ='invandig', kundflode=True,
            firma='din mont\u00f6r',
        )
        bilagor, _ = upload_rader(
            kod, 'eldstad', dokument, arcname_map, 'invandig',
        )
        try:
            _prof = las_profil(kod)
            _prof_noter = (_prof.get('eldstad') or {}).get('kundguide_noter') or []
        except ProfilFel:
            _prof_noter = []
        noter_samman = []
        for _n in _prof_noter:
            if _n not in noter_samman:
                noter_samman.append(_n)
        noter = _bygg_noter('eldstad', noter_samman, firma='din mont\u00f6r',
                            kundflode=True, utan_montor=False)
        undertext = _undertext('eldstad', namn, '')
        url = etjanst_lank(kod) or ''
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
    except ProfilFel as err:
        out.append('')
        out.append('STATUS: profil saknas - kundguiden kan inte genereras')
        out.append('ORSAK: %s' % err)
    except Exception as err:
        out.append('')
        out.append('STATUS: fel vid generering')
        out.append('ORSAK: %r' % err)

    path = os.path.join(output_dir, 'guide_%s.txt' % kod)
    with open(path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(out) + '\n')
    return path


def main():
    import tempfile
    tmpdir = tempfile.mkdtemp(prefix='gen_guide_745_')
    out_dir = os.path.join(ROOT, 'output', 'kartlaggning_745')
    os.makedirs(out_dir, exist_ok=True)
    for kod, namn in KOMMUNER:
        try:
            p = generera(kod, namn, out_dir, tmpdir)
            print('OK %s -> %s' % (kod, p))
        except Exception as e:
            print('FEL %s: %r' % (kod, e))


if __name__ == '__main__':
    main()
