#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''Kort granskning: output/granskning/<NNN>_kort.md pa hogst 6 kB.

Lases ur claude.jsonl, granskningsfilen och rapporten (session 130, X2).
'''
import argparse
import json
import os
import re
import subprocess
import sys


ROT = os.environ.get('STARTKLART_REPO') or os.path.normpath(
    os.path.join(os.path.dirname(__file__), '..')
)
MAX_BYTES = 6 * 1024
_RE_FALLET = re.compile(
    r'^- (\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z)\s+exit=(-?\d+)$'
)
_RE_FALLET_CMD = re.compile(r'^\s+cmd:\s*(.*)$')
_RE_SVIT_RAD = re.compile(
    r'^- (\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z)\s+(\d+)\s+skipped(\s+\(hel svit\))?'
)
_RE_PYTEST_RAD = re.compile(
    r'^- (\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z)\s+(\d+)\s+passed'
)
_RE_PASSED_ANTAL = re.compile(r'(\d+)\s+passed')
_RE_SKIP_ANTAL = re.compile(r'(\d+)\s+skipped')


def _las_fil(path):
    if not os.path.isfile(path):
        return ''
    with open(path, 'r', encoding='utf-8', errors='replace') as f:
        return f.read()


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
        r = subprocess.run(
            ['git', 'rev-parse', '--verify', '--quiet', ref],
            cwd=ROT, capture_output=True, text=True,
        )
        if r.returncode == 0 and r.stdout.strip():
            c = subprocess.run(
                ['git', 'rev-list', '--count', head + '..' + ref],
                cwd=ROT, capture_output=True, text=True,
            )
            try:
                if int(c.stdout.strip() or '0') > 0:
                    return ref
            except Exception:
                pass
    return None


def _git_log_commits(bas, head):
    r = subprocess.run(
        ['git', 'log', '--oneline', bas + '..' + head],
        cwd=ROT, capture_output=True, text=True,
    )
    rader = []
    for line in r.stdout.splitlines():
        if line.strip():
            rader.append(line.strip())
    return rader


def _git_fanns_i_head(bas, path):
    r = subprocess.run(
        ['git', 'cat-file', '-e', bas + ':' + path],
        cwd=ROT, capture_output=True, text=True,
    )
    return r.returncode == 0


def _las_klar_falt(nnn, falt):
    klar = os.path.join(ROT, 'output', 'ko', nnn, 'KLAR')
    if not os.path.isfile(klar):
        return None
    for line in _las_fil(klar).splitlines():
        if line.startswith(falt + ':'):
            return line.split(':', 1)[1].strip()
    return None


def _rubrik_commits(nnn, head_fore_arg=None, head_efter_arg=None):
    head_fore = head_fore_arg or _las_klar_falt(nnn, 'head_fore')
    head_efter = head_efter_arg or _las_klar_falt(nnn, 'head_efter')
    if not head_efter:
        r = subprocess.run(
            ['git', 'rev-parse', 'HEAD'], cwd=ROT,
            capture_output=True, text=True,
        )
        if r.returncode == 0 and r.stdout.strip():
            head_efter = r.stdout.strip()
    if not head_fore and head_efter:
        r = subprocess.run(
            ['git', 'merge-base', head_efter, 'origin/main'], cwd=ROT,
            capture_output=True, text=True,
        )
        if r.returncode == 0 and r.stdout.strip():
            head_fore = r.stdout.strip()
    if not head_fore or not head_efter:
        return ['## COMMITS', '(KLAR saknar head_fore/head_efter)']
    rader = ['## COMMITS']
    gren = _natt_gren(nnn, head_efter)
    if gren:
        rader.append('Gren: %s (ur rapport.md)' % gren)
        head_efter = gren
    rader.extend(_git_log_commits(head_fore, head_efter) or ['(inga)'])
    return rader


def _rubrik_fallna(gran_text):
    rader = ['## FALLNA KOMMANDON']
    in_sek = False
    tid = None
    exit_ = None
    traff = []
    for line in gran_text.splitlines():
        if line.strip().startswith('## '):
            if in_sek:
                break
            in_sek = line.strip() == '## FALLNA KOMMANDON'
            continue
        if not in_sek:
            continue
        m = _RE_FALLET.match(line)
        if m:
            tid, exit_ = m.group(1), m.group(2)
            continue
        mc = _RE_FALLET_CMD.match(line)
        if mc and tid is not None:
            cmd = mc.group(1).strip()[:120]
            traff.append('- %s exit=%s %s' % (tid, exit_, cmd))
            tid = None
    rader.extend(traff or ['(inga)'])
    return rader


def _rubrik_sviten(gran_text):
    rader = ['## SVITEN']
    in_sek_py = False
    in_sek_sk = False
    pytest_rader = {}
    for line in gran_text.splitlines():
        if line.startswith('## '):
            in_sek_py = line.strip() == '## PYTEST'
            in_sek_sk = line.strip() == '## SKIPPADE'
            continue
        if in_sek_py:
            m = _RE_PYTEST_RAD.match(line)
            if m:
                mp = _RE_PASSED_ANTAL.search(line)
                passed = int(mp.group(1)) if mp else 0
                if passed >= 1000:
                    pytest_rader[m.group(1)] = line.strip()
        if in_sek_sk:
            m = _RE_SVIT_RAD.match(line)
            if m and m.group(3):
                tid = m.group(1)
                skipped = int(m.group(2))
                if tid not in pytest_rader:
                    pytest_rader[tid] = '- %s  %d skipped (hel svit)' % (tid, skipped)
    if not pytest_rader:
        rader.append('(inga)')
        return rader
    sorterade = sorted(pytest_rader.items())
    for _, text in sorterade:
        rader.append(text if text.startswith('- ') else '- ' + text)
    sista_text = sorterade[-1][1]
    ms = _RE_SKIP_ANTAL.search(sista_text)
    if ms and int(ms.group(1)) > 1:
        rader.append('FLER AN 1 SKIPPAD')
    return rader


def _las_jsonl_tool_uses(path):
    uses = []
    if not os.path.isfile(path):
        return uses
    with open(path, 'r', encoding='utf-8', errors='replace') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                obj = json.loads(line)
            except Exception:
                continue
            if obj.get('type') != 'assistant':
                continue
            msg = obj.get('message') or {}
            for b in msg.get('content', []):
                if isinstance(b, dict) and b.get('type') == 'tool_use':
                    uses.append({'name': b.get('name'), 'input': b.get('input') or {}})
    return uses


def _asserts(text):
    rader = []
    for line in (text or '').splitlines():
        if 'assert' in line:
            rader.append(line.rstrip())
    return rader


def _norm_rel(fp):
    if not isinstance(fp, str):
        return ''
    rot = os.path.realpath(ROT)
    try:
        p = os.path.realpath(fp)
        if p.startswith(rot + os.sep):
            return os.path.relpath(p, rot)
    except Exception:
        pass
    return fp


def _edit_rader(fp, inp, bas):
    old_asserts = _asserts(inp.get('old_string', ''))
    new_asserts = _asserts(inp.get('new_string', ''))
    borttagna = [a for a in old_asserts if a not in new_asserts]
    tillagda = [a for a in new_asserts if a not in old_asserts]
    i_head = bool(bas) and _git_fanns_i_head(bas, fp)
    har_andring = borttagna or (old_asserts and old_asserts != new_asserts)
    if i_head and not har_andring:
        return []
    if not i_head and not (har_andring or tillagda):
        return []
    mark = 'HEAD' if i_head else 'ny'
    ut = ['- Edit %s (%s)' % (fp, mark)]
    for a in borttagna[:2]:
        ut.append('  - gammal: ' + a.strip()[:100])
    for a in tillagda[:1]:
        ut.append('  + ny: ' + a.strip()[:100])
    return ut


def _rubrik_testandringar(uses, bas):
    rader = ['## TESTANDRINGAR']
    traff = []
    for u in uses:
        name = u['name']
        inp = u['input']
        fp = _norm_rel(inp.get('file_path', ''))
        if not fp.startswith('tests/'):
            continue
        if name == 'Write':
            fanns = bool(bas) and _git_fanns_i_head(bas, fp)
            traff.append('- Write %s (%s)' % (fp, 'HEAD' if fanns else 'ny'))
        elif name == 'Edit':
            traff.extend(_edit_rader(fp, inp, bas))
        elif name == 'MultiEdit':
            for e in (inp.get('edits') or []):
                traff.extend(_edit_rader(fp, e, bas))
    rader.extend(traff or ['(inga)'])
    return rader


def _rubrik_borttagna_skippade(uses):
    rader = ['## BORTTAGNA ELLER SKIPPADE']
    traff = []
    for u in uses:
        if u['name'] != 'Bash':
            continue
        cmd = u['input'].get('command') or ''
        if re.search(r'\b(rm|git rm|mv)\b.*\btests/', cmd):
            traff.append('- bash: ' + cmd.strip()[:120])
    for u in uses:
        inp = u['input']
        fp = _norm_rel(inp.get('file_path', ''))
        if not fp.startswith('tests/'):
            continue
        for key in ('new_string', 'content'):
            text = inp.get(key, '')
            for line in (text or '').splitlines():
                s = line.strip()
                if ('@pytest.mark.skip' in s or '@pytest.mark.xfail' in s
                        or 'pytest.skip(' in s or 'pytest.xfail(' in s):
                    traff.append('- %s: %s' % (fp, s[:120]))
    rader.extend(traff or ['(inga)'])
    return rader


def _rubrik_status(rapport_text):
    rader = ['## STATUS PER BETECKNING']
    traff = []
    vantar_status = False
    i_kod = False
    for line in rapport_text.splitlines():
        s = line.strip()
        if s.startswith('```'):
            i_kod = not i_kod
            continue
        if i_kod:
            continue
        m = re.match(r'^#+\s+([A-Z]{1,3}\d*)\b', s)
        if m:
            traff.append(s)
            vantar_status = True
            continue
        if not vantar_status or not s:
            continue
        ms = re.match(r'^(?:[-*]\s+)?[Ss]tatus:\s*\**([A-Za-z\u00c5\u00c4\u00d6\u00e5\u00e4\u00f6 ]+)\**', s)
        if ms:
            traff.append(s)
            vantar_status = False
            continue
        if s.startswith(('OK', 'STOPP', 'AVVIKELSE', 'EJ K')):
            traff.append(s)
            vantar_status = False
    rader.extend(traff or ['(inga)'])
    return rader


def _rubrik_forslag(rapport_text):
    rader = ['## FORSLAG']
    in_sek = False
    traff = []
    for line in rapport_text.splitlines():
        s = line.strip()
        if not in_sek:
            if re.match(r'^#+\s*(Forslag|F\u00f6rslag)\s*$', s):
                in_sek = True
            continue
        if s.startswith('#'):
            break
        if s:
            traff.append(s)
    rader.extend(traff or ['(inga)'])
    return rader


def bygg_kort(nnn, head_fore=None, head_efter=None):
    jsonl = os.path.join(ROT, 'output', 'korningar', nnn, 'claude.jsonl')
    gran = os.path.join(ROT, 'output', 'granskning', nnn + '.md')
    rap = os.path.join(ROT, 'output', 'korningar', nnn, 'rapport.md')
    bas = head_fore or _las_klar_falt(nnn, 'head_fore')
    gran_text = _las_fil(gran)
    rap_text = _las_fil(rap)
    uses = _las_jsonl_tool_uses(jsonl)
    delar = ['# Kort granskning session %s' % nnn, '']
    delar.extend(_rubrik_commits(nnn, head_fore, head_efter))
    delar.append('')
    delar.extend(_rubrik_fallna(gran_text))
    delar.append('')
    delar.extend(_rubrik_sviten(gran_text))
    delar.append('')
    delar.extend(_rubrik_testandringar(uses, bas))
    delar.append('')
    delar.extend(_rubrik_borttagna_skippade(uses))
    delar.append('')
    delar.extend(_rubrik_status(rap_text))
    delar.append('')
    delar.extend(_rubrik_forslag(rap_text))
    text = '\n'.join(delar).rstrip() + '\n'
    data = text.encode('utf-8')
    if len(data) > MAX_BYTES:
        data = data[:MAX_BYTES - 20] + b'\n[AVKORTAD]\n'
    return data


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--session', required=True)
    p.add_argument('--head-fore')
    p.add_argument('--head-efter')
    args = p.parse_args()
    nnn = args.session
    ut_mapp = os.path.join(ROT, 'output', 'granskning')
    os.makedirs(ut_mapp, exist_ok=True)
    data = bygg_kort(nnn, args.head_fore, args.head_efter)
    ut = os.path.join(ut_mapp, nnn + '_kort.md')
    with open(ut, 'wb') as f:
        f.write(data)
    print('SKREV ' + ut)
    return 0


if __name__ == '__main__':
    sys.exit(main())
