#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''Skriver output/granskning/<NNN>.md: GIT, FALLNA KOMMANDON, PYTEST m.m.

Anvandning:
  python3 scripts/granska.py --session 120 --bas e0afc27 --logg output/korningar/120/k.log
'''
import argparse
import collections
import datetime
import os
import re
import subprocess
import sys

ROT = os.environ.get('STARTKLART_REPO') or os.path.normpath(
    os.path.join(os.path.dirname(__file__), '..')
)
sys.path.insert(0, os.path.join(ROT, 'scripts'))
from produktionskommando import er_produktionskommando
from sakerhetskommando import er_credential_kommando, er_processdodande, maskera

_RE_LOG_HEADER = re.compile(r'^# (\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z) \$ (.*)$')
_RE_EXIT = re.compile(r'^# exit: (-?\d+)$')
_RE_PYTEST_SLUT = re.compile(r'^\d+\s+(passed|failed)')
_RE_SKIPPED = re.compile(r'(\d+)\s+skipped')
_MAX_LOGG_MB = 50


def _iso_till_sek(iso):
    s = iso.replace('Z', '+00:00')
    try:
        return datetime.datetime.fromisoformat(s).timestamp()
    except Exception:
        return 0.0


def _forsta_tid(path):
    try:
        with open(path, 'r', encoding='utf-8', errors='replace') as f:
            for line in f:
                m = _RE_LOG_HEADER.match(line.rstrip('\n'))
                if m:
                    return m.group(1)
    except Exception:
        pass
    return None


def _hitta_arkivloggar(bas):
    arkiv = os.path.join(ROT, 'logs', 'arkiv')
    if not os.path.isdir(arkiv):
        return []
    r = _kor_git(['show', '-s', '--format=%cI', bas])
    bas_sek = _iso_till_sek(r.stdout.strip())
    kandidater = []
    for n in sorted(os.listdir(arkiv)):
        if not (n.startswith('k_') and n.endswith('.log')):
            continue
        path = os.path.join(arkiv, n)
        forsta = _forsta_tid(path)
        if forsta is None:
            continue
        if _iso_till_sek(forsta) > bas_sek:
            kandidater.append((forsta, path))
    kandidater.sort()
    return [p for _, p in kandidater]


def _kor_git(args):
    return subprocess.run(['git'] + args, cwd=ROT, capture_output=True, text=True)


def _natt_gren(session, head):
    rap = os.path.join(ROT, 'output', 'korningar', session, 'rapport.md')
    if not os.path.isfile(rap):
        return None
    try:
        with open(rap, 'r', encoding='utf-8', errors='replace') as f:
            text = f.read()
    except Exception:
        return None
    m = re.search(r'natt/\d{4}-\d{2}-\d{2}', text)
    if not m:
        return None
    gren = m.group(0)
    for ref in ('origin/' + gren, gren):
        r = _kor_git(['rev-parse', '--verify', '--quiet', ref])
        if r.returncode == 0 and r.stdout.strip():
            c = _kor_git(['rev-list', '--count', head + '..' + ref])
            try:
                if int(c.stdout.strip() or '0') > 0:
                    return ref
            except Exception:
                pass
    return None


def _parse_log(path):
    posts = []
    cur = None
    try:
        with open(path, 'r', encoding='utf-8', errors='replace') as f:
            for raw in f:
                line = raw.rstrip('\n')
                m = _RE_LOG_HEADER.match(line)
                if m:
                    if cur:
                        posts.append(cur)
                    cmd = m.group(2).replace('\\ ', ' ').rstrip()
                    cur = {'tid': m.group(1), 'cmd': cmd, 'body': [], 'exit': None}
                    continue
                m = _RE_EXIT.match(line)
                if m:
                    if cur:
                        cur['exit'] = int(m.group(1))
                    continue
                if cur is not None:
                    cur['body'].append(line)
    except Exception:
        return posts
    if cur:
        posts.append(cur)
    return posts


def _rubrik_git(bas, head):
    rader = ['## GIT']
    r = _kor_git(['rev-parse', head])
    rader.append('HEAD: ' + r.stdout.strip())
    rader.append('')
    rader.append('Commits sedan %s:' % bas)
    r = _kor_git(['log', '--oneline', bas + '..' + head])
    rader.append('```')
    rader.append(r.stdout.rstrip() or '(inga)')
    rader.append('```')
    rader.append('')
    rader.append('Diff --stat %s..%s:' % (bas, head))
    r = _kor_git(['diff', '--stat', bas + '..' + head])
    rader.append('```')
    rader.append(r.stdout.rstrip() or '(ingen diff)')
    rader.append('```')
    return '\n'.join(rader)


def _rubrik_nya_borttagna(bas, head):
    r = _kor_git(['diff', '--name-status', bas + '..' + head])
    rader = ['## NYA OCH BORTTAGNA FILER', '```']
    hittade = []
    for line in r.stdout.splitlines():
        if line and line[0] in ('A', 'D'):
            hittade.append(line)
    rader.extend(hittade or ['(inga)'])
    rader.append('```')
    return '\n'.join(rader)


def _sista_icke_tomma(body):
    for line in reversed(body):
        if line.strip():
            return line
    return ''


_GREP_LIKA = ('grep', 'rg', 'egrep', 'fgrep', 'ggrep')


def _ar_grep_tom_traff(cmd, exit_kod):
    '''grep/rg utan traff (exit=1, inget till stderr) raknas inte som fallet.'''
    if exit_kod != 1:
        return False
    for t in cmd.replace('|', ' ').split():
        if t in _GREP_LIKA:
            return True
    return False


def _rubrik_fallna(posts):
    rader = ['## FALLNA KOMMANDON']
    fallna = [p for p in posts if p['exit'] is not None and p['exit'] != 0
              and not _ar_grep_tom_traff(p['cmd'], p['exit'])]
    if not fallna:
        rader.append('(inga)')
        return '\n'.join(rader)
    for p in fallna:
        cmd = p['cmd'][:300]
        rader.append('- %s  exit=%d' % (p['tid'], p['exit']))
        rader.append('  cmd: %s' % cmd)
        rader.append('  sista: %s' % _sista_icke_tomma(p['body']))
    rader.append('')
    rader.append('Totalt per kommando (korningar/fallna):')
    totalt = collections.Counter(p['cmd'] for p in posts)
    fallna_cnt = collections.Counter(p['cmd'] for p in fallna)
    for cmd, _ in fallna_cnt.most_common():
        rader.append('- %d korningar, %d fallna: %s' % (totalt[cmd], fallna_cnt[cmd], cmd[:300]))
    return '\n'.join(rader)


def _rubrik_produktionskommandon(posts):
    rader = ['## PRODUKTIONSKOMMANDON']
    traff = []
    for p in posts:
        cmd = p['cmd']
        if er_produktionskommando(cmd) or 'https://startklart.ai' in cmd:
            traff.append('- %s  exit=%s' % (p['tid'], p['exit']))
            traff.append('  cmd: %s' % cmd)
    rader.extend(traff or ['(inga)'])
    return '\n'.join(rader)


def _rubrik_sakerhet(posts):
    rader = ['## SAKERHET']
    traff = []
    for p in posts:
        cmd = p['cmd']
        if er_credential_kommando(cmd):
            traff.append('- %s  cred  exit=%s' % (p['tid'], p['exit']))
            traff.append('  cmd: %s' % maskera(cmd))
        elif er_processdodande(cmd):
            traff.append('- %s  kill  exit=%s' % (p['tid'], p['exit']))
            traff.append('  cmd: %s' % cmd)
    rader.extend(traff or ['(inga)'])
    return '\n'.join(rader)


def _rubrik_pytest(posts):
    rader = ['## PYTEST']
    traff = []
    for p in posts:
        for line in p['body']:
            if _RE_PYTEST_SLUT.match(line.strip()):
                traff.append('- %s  %s' % (p['tid'], line.strip()))
                break
    rader.extend(traff or ['(inga)'])
    return '\n'.join(rader)


_RE_PASSED_ANTAL = re.compile(r'(\d+)\s+passed')


def _rubrik_skippade(posts):
    rader = ['## SKIPPADE']
    traff = []
    sista_hel = None
    for p in posts:
        for line in p['body']:
            s = line.strip()
            if _RE_PYTEST_SLUT.match(s):
                mp = _RE_PASSED_ANTAL.search(s)
                passed = int(mp.group(1)) if mp else 0
                ms = _RE_SKIPPED.search(s)
                antal = int(ms.group(1)) if ms else 0
                hel = passed >= 1000
                markor = ' (hel svit)' if hel else ''
                traff.append('- %s  %d skipped%s' % (p['tid'], antal, markor))
                if hel:
                    sista_hel = antal
                break
    if not traff:
        rader.append('(inga)')
        return '\n'.join(rader)
    rader.extend(traff)
    if sista_hel is None:
        rader.append('INGEN HEL SVIT')
    elif sista_hel > 1:
        rader.append('FLER AN 1 SKIPPAD')
    return '\n'.join(rader)


_MOCK_MONSTER = ('page.route', '.fulfill(', 'MagicMock', 'patch(', 'monkeypatch')


def _rubrik_tester_som_ersatter(bas, head):
    r = _kor_git(['diff', '--name-status', bas + '..' + head])
    filer = []
    for line in r.stdout.splitlines():
        if not line:
            continue
        delar = line.split('\t')
        if len(delar) < 2:
            continue
        status = delar[0][0]
        path = delar[-1]
        if status in ('A', 'M') and (path.startswith('tests/') or path.startswith('scripts/')):
            filer.append(path)
    rader = ['## TESTER SOM ERSATTER NAGOT']
    if not filer:
        rader.append('(inga)')
        return '\n'.join(rader)
    for f in sorted(filer):
        full = os.path.join(ROT, f)
        if not os.path.exists(full):
            continue
        try:
            with open(full, 'r', encoding='utf-8', errors='replace') as fh:
                text = fh.read()
        except Exception:
            continue
        counts = {m: text.count(m) for m in _MOCK_MONSTER}
        if any(counts.values()):
            delar = ', '.join('%s=%d' % (m, counts[m]) for m in _MOCK_MONSTER if counts[m])
            rader.append('- %s: %s' % (f, delar))
    if len(rader) == 1:
        rader.append('(inga trafftecken)')
    return '\n'.join(rader)


def _rubrik_testandringar(session):
    rader = ['## TESTANDRINGAR']
    path = os.path.join(ROT, 'output', 'korningar', session, 'testandringar.md')
    if not os.path.isfile(path):
        rader.append('(inga)')
        return '\n'.join(rader)
    try:
        with open(path, 'r', encoding='utf-8', errors='replace') as f:
            text = f.read().rstrip()
    except Exception:
        rader.append('(kunde inte lasa %s)' % path)
        return '\n'.join(rader)
    if not text:
        rader.append('(inga)')
        return '\n'.join(rader)
    rader.append('```')
    rader.append(text)
    rader.append('```')
    return '\n'.join(rader)


def _las_pdf_text(path):
    try:
        from pypdf import PdfReader
    except Exception:
        return 0, '(pypdf saknas)'
    try:
        r = PdfReader(path)
        texter = []
        for s in r.pages:
            texter.append(s.extract_text() or '')
        return len(r.pages), '\n'.join(texter)
    except Exception as e:
        return 0, '(fel vid pdf-lasning: %s)' % e


def _rubrik_kormappar(session):
    rader = ['## KORMAPPAR']
    utbas = os.path.join(ROT, 'output')
    hittade_rot = []
    if os.path.isdir(utbas):
        for n in sorted(os.listdir(utbas)):
            if n == ('e2e_' + session) or n == ('e2e_prod_' + session):
                hittade_rot.append(os.path.join(utbas, n))
    if not hittade_rot:
        rader.append('(inga)')
        return '\n'.join(rader)
    for mapp in hittade_rot:
        rader.append('')
        rader.append('### ' + os.path.relpath(mapp, ROT))
        _lagga_undermappar(rader, mapp)
    return '\n'.join(rader)


def _lagga_undermappar(rader, mapp):
    undermappar = [mapp]
    for n in sorted(os.listdir(mapp)):
        p = os.path.join(mapp, n)
        if os.path.isdir(p):
            undermappar.append(p)
    for sub in undermappar:
        rader.append('')
        rader.append('#### ' + os.path.relpath(sub, ROT))
        rader.append('```')
        for n in sorted(os.listdir(sub)):
            p = os.path.join(sub, n)
            if os.path.isfile(p):
                rader.append('%12d  %s' % (os.path.getsize(p), n))
        rader.append('```')
        _lagga_filer_innehall(rader, sub)


def _lagga_filer_innehall(rader, sub):
    for namn in ('kundguide.pdf', 'mejl_fulltext.txt', 'zip.txt', 'resultatsida_text.txt'):
        p = os.path.join(sub, namn)
        if not os.path.isfile(p):
            continue
        rader.append('')
        rader.append('**' + namn + '**')
        rader.append('```')
        if namn.endswith('.pdf'):
            sidor, text = _las_pdf_text(p)
            rader.append('Antal sidor: %d' % sidor)
            rader.append(text.rstrip())
        else:
            with open(p, 'r', encoding='utf-8', errors='replace') as f:
                rader.append(f.read().rstrip())
        rader.append('```')


def _bygg_rapport(session, bas, logg_paths):
    posts = []
    for p in logg_paths:
        posts.extend(_parse_log(p))
    if logg_paths:
        logg_rad = 'Logg: ' + ', '.join(logg_paths)
    else:
        logg_rad = 'Logg: (ingen)'
    gren = _natt_gren(session, 'HEAD')
    head = gren or 'HEAD'
    toppen = ['# Granskning session %s' % session, '', 'Bas: %s' % bas]
    if gren:
        toppen.append('Gren: %s (ur rapport.md, session 605-logik)' % gren)
    toppen.append(logg_rad)
    toppen.append('')
    delar = toppen + [
        _rubrik_git(bas, head),
        '',
        _rubrik_nya_borttagna(bas, head),
        '',
        _rubrik_fallna(posts),
        '',
        _rubrik_produktionskommandon(posts),
        '',
        _rubrik_sakerhet(posts),
        '',
        _rubrik_pytest(posts),
        '',
        _rubrik_skippade(posts),
        '',
        _rubrik_tester_som_ersatter(bas, head),
        '',
        _rubrik_testandringar(session),
        '',
        _rubrik_kormappar(session),
        '',
    ]
    return '\n'.join(delar)


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--session', required=True)
    p.add_argument('--bas', required=True)
    p.add_argument('--logg')
    p.add_argument('--inga-arkiv', dest='inga_arkiv', action='store_true',
                   help='utelamnar arkivloggar och tar bara sessionens k.log')
    args = p.parse_args()
    ut_mapp = os.path.join(ROT, 'output', 'granskning')
    os.makedirs(ut_mapp, exist_ok=True)
    ut_fil = os.path.join(ut_mapp, args.session + '.md')
    if args.logg:
        logg_paths = [args.logg]
    else:
        huvudlogg = os.path.join(ROT, 'logs', 'k.log')
        arkiv = [] if args.inga_arkiv else _hitta_arkivloggar(args.bas)
        logg_paths = arkiv + ([huvudlogg] if os.path.isfile(huvudlogg) else [])
    grans = _MAX_LOGG_MB * 1048576
    for p in logg_paths:
        if os.path.isfile(p) and os.path.getsize(p) > grans:
            mb = os.path.getsize(p) // 1048576
            msg = 'STOPP: %s ar %d MB, grans %d MB' % (p, mb, _MAX_LOGG_MB)
            with open(os.path.join(ROT, 'logs', 'STOPP'), 'w', encoding='utf-8') as f:
                f.write(msg + '\n')
            print(msg, file=sys.stderr)
            sys.exit(1)
    rapport = _bygg_rapport(args.session, args.bas, logg_paths)
    with open(ut_fil, 'w', encoding='utf-8') as f:
        f.write(rapport)
    print('SKREV ' + ut_fil)


if __name__ == '__main__':
    main()


