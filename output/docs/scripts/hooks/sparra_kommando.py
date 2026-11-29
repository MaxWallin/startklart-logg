#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''PreToolUse-hook: sparrar produktionskommandon och skrivande verktyg vid STOPP.

Kontrakt (code.claude.com/docs/en/hooks):
  stdin: JSON med tool_name, tool_input, transcript_path, cwd m.m.
  exit 0: tillat; exit 2: blockera (stderr blir orsaken).
'''
import json
import os
import re
import shlex
import subprocess
import sys
import tempfile

_PROJEKT_ROT = os.path.realpath(
    os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
)

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from produktionskommando import (
    er_produktionskommando,
    kommando_ordagrant_i_prompter,
    las_prompter_ur_transcript,
    _skala,
    _ta_bort_k_sh,
    _ta_bort_env,
)
from sakerhetskommando import (
    er_credential_kommando,
    er_processdodande,
    er_credential_sokvag,
    maskera,
)

_SUBKMD_SEP = {';', '|', '||', '&&', '&'}
_RM_VERB = {'rm', 'mv'}
_PY_VERB = {'python', 'python3'}

_STOPP_FIL = os.environ.get('STARTKLART_STOPP_FIL') or 'logs/STOPP'
_SKRIVVERKTYG = {'Edit', 'Write', 'MultiEdit'}
_GIT_BLOCK_VID_STOPP = {'commit', 'push', 'merge', 'rebase', 'reset'}
_FORBJUDNA_VERKTYG = {'Monitor', 'ScheduleWakeup'}
_RE_TESTS_RM = re.compile(r'(?:^|[;&|\s])(?:rm|mv)\s+[^;&|]*\btests/')
_RE_TESTS_GIT_RM = re.compile(r'(?:^|[;&|\s])git\s+rm\s+[^;&|]*\btests/')

_REGEL_DIRS = ('data/regler/', 'docs/regler/')
_RE_REGEL_WRITE = re.compile(
    r'(?:^|[;&|\s])(?:tee|cp|mv|rm)\b[^|;<>]*?\b(data/regler/|docs/regler/)')
_RE_REGEL_SED = re.compile(
    r'(?:^|[;&|\s])sed\b[^|;<>]*?-i\b[^|;<>]*?\b(data/regler/|docs/regler/)')
_RE_REGEL_OMDIR = re.compile(
    r'(?:^|[^<>&])>>?\s*[\'"]?(data/regler/|docs/regler/)')

_TESTFIL = r'tests/[\w./\-]+\.py(?!\w)'
_RE_WRITES = (
    (re.compile(r'(?:^|[^<>&])>>?\s*[\'"]?(' + _TESTFIL + r')'),
     'omdirigering > till tests/'),
    (re.compile(r'(?:^|[;&|\s])tee\b[^|;<>]*?[\'"]?(' + _TESTFIL + r')'),
     'tee till tests/'),
    (re.compile(r'(?:^|[;&|\s])sed\b[^|;<>]*?-i\b[^|;<>]*?[\'"]?(' + _TESTFIL + r')'),
     'sed -i mot tests/'),
    (re.compile(r'(?:^|[;&|\s])cp\s+[^|;<>]*?[\'"]?(' + _TESTFIL + r')[\'"]?\s*(?:$|[|;&<>\n])'),
     'cp till tests/'),
    (re.compile(r"open\s*\(\s*[\'\"](" + _TESTFIL + r")[\'\"]\s*,\s*[\'\"][wa]"),
     "python open('tests/', 'w'/'a')"),
    (re.compile(r"Path\s*\(\s*[\'\"](" + _TESTFIL + r")[\'\"][^\n)]*\)\s*\.write_"),
     "Path('tests/').write_"),
    (re.compile(r"\.write_text\s*\(\s*[\'\"](" + _TESTFIL + r")[\'\"]"),
     ".write_text('tests/')"),
)


def _projekt_rot(cwd):
    '''Valj rot for logs/STOPP, scripts/k.sh, tests/ och regelfilerna.

    Om cwd ligger under projektroten (raknat ur __file__): projektroten.
    Om cwd ligger under system-tempdir (pytest tmp_path): cwd oforandrad.
    Annars (t.ex. bara /tmp eller annan katalog utanfor projektet): projektroten.
    '''
    try:
        rot_cwd = os.path.realpath(cwd) if cwd else _PROJEKT_ROT
    except Exception:
        return _PROJEKT_ROT
    if rot_cwd == _PROJEKT_ROT or rot_cwd.startswith(_PROJEKT_ROT + os.sep):
        return _PROJEKT_ROT
    try:
        tmp_root = os.path.realpath(tempfile.gettempdir())
    except Exception:
        tmp_root = None
    if tmp_root and rot_cwd.startswith(tmp_root + os.sep):
        return rot_cwd
    return _PROJEKT_ROT


def _las_stopp_text(cwd):
    path = _STOPP_FIL if os.path.isabs(_STOPP_FIL) else os.path.join(cwd or '.', _STOPP_FIL)
    if not os.path.exists(path):
        return None
    try:
        with open(path, 'r', encoding='utf-8') as f:
            return f.read().strip() or '(logs/STOPP finns men ar tom)'
    except Exception:
        return '(kunde inte lasa logs/STOPP)'


def _ar_git_blockerat(cmd):
    tokens = _ta_bort_env(_ta_bort_k_sh(_skala(cmd)))
    if len(tokens) >= 3 and tokens[0] in ('bash', 'sh') and tokens[1] == '-c':
        return _ar_git_blockerat(tokens[2])
    return len(tokens) >= 2 and tokens[0] == 'git' and tokens[1] in _GIT_BLOCK_VID_STOPP


def _har_k_sh(cwd):
    return os.path.isfile(os.path.join(cwd or '.', 'scripts', 'k.sh'))


def _borjar_med_k_sh(cmd):
    return cmd.lstrip().startswith('bash scripts/k.sh')


def _ar_k_sh_ny(cmd):
    s = cmd.strip()
    return s == 'bash scripts/k.sh --ny' or s.startswith('bash scripts/k.sh --ny ')


def _blockera(text):
    sys.stderr.write(text + '\n')
    sys.exit(2)


def _rel_tests(path, cwd):
    if not isinstance(path, str) or not path:
        return None
    try:
        if os.path.isabs(path):
            p = os.path.realpath(path)
        else:
            p = os.path.realpath(os.path.join(cwd or '.', path))
    except Exception:
        return None
    rot = os.path.realpath(cwd or '.')
    if not p.startswith(rot + os.sep):
        return None
    rel = os.path.relpath(p, rot)
    return rel if rel.startswith('tests/') else None


def _normalisera_till_tests(tok, cwd):
    '''Returnera 'tests/relpath' om tok (ev. ~, $HOME, absolut, ./) pekar in i cwd/tests/.'''
    if not isinstance(tok, str) or not tok:
        return None
    s = tok.strip('\'"')
    if s.startswith('~'):
        s = os.path.expanduser(s)
    if '$' in s:
        try:
            s = os.path.expandvars(s)
        except Exception:
            return None
    try:
        if os.path.isabs(s):
            p = os.path.realpath(s)
        else:
            p = os.path.realpath(os.path.join(cwd or '.', s))
    except Exception:
        return None
    try:
        rot = os.path.realpath(cwd or '.')
    except Exception:
        return None
    if p == rot or not p.startswith(rot + os.sep):
        return None
    rel = os.path.relpath(p, rot).replace(os.sep, '/')
    if rel == 'tests' or rel.startswith('tests/'):
        return rel if rel.startswith('tests/') else None
    return None


def _dela_subkmd(toks):
    out = []
    cur = []
    for t in toks:
        if t in _SUBKMD_SEP:
            if cur:
                out.append(cur)
                cur = []
        else:
            cur.append(t)
    if cur:
        out.append(cur)
    return out


def _samla_hits(sub_toks, cwd):
    '''Returnera lista av (rel, intent) for ett subkommando.'''
    results = []
    toks = _ta_bort_env(_ta_bort_k_sh(list(sub_toks)))
    if not toks:
        return results
    if len(toks) >= 3 and toks[0] in ('bash', 'sh') and toks[1] == '-c':
        try:
            inner_toks = _skala(toks[2])
        except Exception:
            inner_toks = toks[2].split()
        for sub in _dela_subkmd(inner_toks):
            results.extend(_samla_hits(sub, cwd))
        return results
    for i, t in enumerate(toks):
        target = None
        if t in ('>', '>>'):
            if i + 1 < len(toks):
                target = toks[i + 1]
        elif t.startswith('>>') and len(t) > 2:
            target = t[2:]
        elif t.startswith('>') and len(t) > 1 and not t.startswith('>&'):
            target = t[1:]
        if target:
            rel = _normalisera_till_tests(target, cwd)
            if rel:
                results.append((rel, 'omdirigering > till tests/'))
    verb = toks[0]
    args = toks[1:]
    if verb == 'git' and args and args[0] == 'rm':
        verb = 'git rm'
        args = args[1:]
    if verb in _RM_VERB or verb == 'git rm':
        for a in args:
            if a == '--' or (a.startswith('-') and a != '-'):
                continue
            rel = _normalisera_till_tests(a, cwd)
            if rel:
                results.append((rel, 'rm/git rm/mv'))
    elif verb == 'cp':
        pos = [a for a in args if not (a.startswith('-') and a != '-')]
        if len(pos) >= 2:
            rel = _normalisera_till_tests(pos[-1], cwd)
            if rel:
                results.append((rel, 'cp till tests/'))
    elif verb == 'tee':
        for a in args:
            if a.startswith('-') and a != '-':
                continue
            rel = _normalisera_till_tests(a, cwd)
            if rel:
                results.append((rel, 'tee till tests/'))
    elif verb == 'sed':
        if '-i' in args or any(a.startswith('-i') for a in args):
            for a in args:
                if a.startswith('-'):
                    continue
                rel = _normalisera_till_tests(a, cwd)
                if rel:
                    results.append((rel, 'sed -i mot tests/'))
    elif verb in _PY_VERB:
        if '-m' in args:
            idx = args.index('-m')
            if idx + 1 < len(args):
                modul = args[idx + 1]
                if modul != 'pytest':
                    for a in args[idx + 2:]:
                        if a.startswith('-'):
                            continue
                        rel = _normalisera_till_tests(a, cwd)
                        if rel:
                            results.append((rel, 'python3 -m ' + modul))
    return results


def _fil_fanns_i_head(cwd, rel):
    try:
        r = subprocess.run(
            ['git', 'cat-file', '-e', 'HEAD:' + rel],
            cwd=cwd or '.', capture_output=True, text=True, timeout=5,
        )
        return r.returncode == 0
    except Exception:
        return False


def _tillatna_tester(prompter):
    out = set()
    for prompt in prompter:
        for rad in (prompt or '').splitlines():
            r = rad.strip()
            rl = r.lower()
            if rl.startswith('till\u00e5tna test\u00e4ndringar:'):
                data = r.split(':', 1)[1]
            elif rl.startswith('tillatna testandringar:'):
                data = r.split(':', 1)[1]
            else:
                continue
            for namn in re.split(r'[,\s]+', data):
                n = namn.strip()
                if not n:
                    continue
                fil = n.split('::', 1)[0]
                fil = fil.split('[', 1)[0]
                if fil:
                    out.add(fil)
    return out


def _godkanda_regelandringar(prompter):
    '''Lasa 'Regelandring godkand: id1, id2' ur riktiga prompter.'''
    out = set()
    for prompt in prompter:
        for rad in (prompt or '').splitlines():
            r = rad.strip()
            rl = r.lower()
            if rl.startswith('regel\u00e4ndring godk\u00e4nd:'):
                data = r.split(':', 1)[1]
            elif rl.startswith('regelandring godkand:'):
                data = r.split(':', 1)[1]
            else:
                continue
            for namn in re.split(r'[,\s]+', data):
                n = namn.strip()
                if n:
                    out.add(n)
    return out


def _rel_regel(path, cwd):
    if not isinstance(path, str) or not path:
        return None
    try:
        if os.path.isabs(path):
            p = os.path.realpath(path)
        else:
            p = os.path.realpath(os.path.join(cwd or '.', path))
    except Exception:
        return None
    rot = os.path.realpath(cwd or '.')
    if not p.startswith(rot + os.sep):
        return None
    rel = os.path.relpath(p, rot).replace(os.sep, '/')
    for d in _REGEL_DIRS:
        if rel.startswith(d):
            return rel
    return None


def _id_av_regelfil(rel):
    '''Returnera regel-id ur 'data/regler/<id>.json' eller 'docs/regler/<id>.md'.

    _sparrar/<namn>.json far id '_<namn>' sa att 'Regelandring godkand:
    _<namn>' slapper igenom.'''
    if rel.startswith('data/regler/') and rel.endswith('.json'):
        namn = rel[len('data/regler/'):]
        namn = namn[:-len('.json')]
        if namn.startswith('_sparrar/'):
            sub = namn[len('_sparrar/'):]
            if sub and '/' not in sub:
                return '_' + sub
            return None
        if '/' in namn or namn.startswith('_'):
            return None
        return namn
    if rel.startswith('docs/regler/') and rel.endswith('.md'):
        namn = rel[len('docs/regler/'):]
        namn = namn[:-len('.md')]
        if '/' in namn:
            return None
        return namn
    return None


def _asserts(text):
    return [line.rstrip() for line in (text or '').splitlines()
            if 'assert' in line]


def _tar_bort_assert(old_s, new_s):
    old_as = _asserts(old_s)
    if not old_as:
        return False
    for a in old_as:
        if a not in new_s:
            return True
    return False


def _las_tillatna(transcript_path):
    if not transcript_path:
        return set()
    try:
        prompter = las_prompter_ur_transcript(transcript_path)
    except Exception:
        return set()
    return _tillatna_tester(prompter)


def _las_session(prompter):
    for prompt in prompter:
        for rad in (prompt or '').splitlines():
            m = re.match(r'(?:#+\s*)?[Ss]ession\s+(\d+)', rad.strip())
            if m:
                return m.group(1)
    return None


def _hitta_rad(cwd, rel, text):
    first = ''
    for line in (text or '').splitlines():
        if line.strip():
            first = line.rstrip()
            break
    if not first:
        return 0
    try:
        with open(os.path.join(cwd or '.', rel), encoding='utf-8') as f:
            lines = f.read().splitlines()
    except Exception:
        return 0
    for i, ln in enumerate(lines, 1):
        if first in ln:
            return i
    return 0


def _logga_testandring(cwd, session, rel, old_s, new_s):
    if not session:
        return
    ut_mapp = os.path.join(cwd or '.', 'output', 'korningar', session)
    try:
        os.makedirs(ut_mapp, exist_ok=True)
    except Exception:
        return
    rad = _hitta_rad(cwd, rel, old_s)
    old_as = _asserts(old_s)
    new_as = _asserts(new_s)
    fore = old_as[0] if old_as else ''
    efter = new_as[0] if new_as else '(saknas)'
    path = os.path.join(ut_mapp, 'testandringar.md')
    try:
        with open(path, 'a', encoding='utf-8') as f:
            f.write('- %s:%d\n' % (rel, rad))
            f.write('  fore: %s\n' % fore.strip())
            f.write('  efter: %s\n' % efter.strip())
    except Exception:
        return


def _sparr_regel_edit(tool_name, tool_input, cwd, godkanda):
    path = tool_input.get('file_path', '')
    rel = _rel_regel(path, cwd)
    if not rel:
        return
    regel_id = _id_av_regelfil(rel)
    if regel_id and regel_id in godkanda:
        return
    _blockera(
        'SPARR: regelfil far inte andras utan "Regel\u00e4ndring godk\u00e4nd: '
        '<id>" i prompten: ' + rel)


def _sparr_regel_bash(cmd, cwd, godkanda, prompter):
    traff = False
    for rgx in (_RE_REGEL_WRITE, _RE_REGEL_SED, _RE_REGEL_OMDIR):
        if rgx.search(cmd):
            traff = True
            break
    if not traff:
        return
    # Hitta alla regelfiler som kommandot namner
    berorda_ids = set()
    try:
        tokens = _skala(cmd)
    except Exception:
        tokens = cmd.split()
    for tok in tokens:
        for d in _REGEL_DIRS:
            if d not in tok:
                continue
            idx = tok.find(d) + len(d)
            rest = tok[idx:]
            if rest.endswith('.json'):
                regel_id = rest[:-len('.json')]
            elif rest.endswith('.md'):
                regel_id = rest[:-len('.md')]
            else:
                continue
            if regel_id.startswith('_') or '/' in regel_id or not regel_id:
                continue
            berorda_ids.add(regel_id)
    if not berorda_ids:
        _blockera(
            'SPARR: kommando skriver mot data/regler/ eller docs/regler/ utan '
            'identifierbar regel-id: ' + cmd)
    saknas = berorda_ids - godkanda
    if saknas:
        _blockera(
            'SPARR: regelandring saknar "Regel\u00e4ndring godk\u00e4nd: '
            + ', '.join(sorted(saknas)) + '" i prompten: ' + cmd)


def _sparr_tester_edit(tool_name, tool_input, cwd, tillatna, session):
    path = tool_input.get('file_path', '')
    rel = _rel_tests(path, cwd)
    if not rel or not _fil_fanns_i_head(cwd, rel):
        return
    if rel in tillatna:
        if tool_name == 'Edit':
            old_s = tool_input.get('old_string', '')
            new_s = tool_input.get('new_string', '')
            if _tar_bort_assert(old_s, new_s):
                _logga_testandring(cwd, session, rel, old_s, new_s)
        elif tool_name == 'MultiEdit':
            for e in (tool_input.get('edits') or []):
                old_s = e.get('old_string', '')
                new_s = e.get('new_string', '')
                if _tar_bort_assert(old_s, new_s):
                    _logga_testandring(cwd, session, rel, old_s, new_s)
        return
    if tool_name == 'Write':
        _blockera('SPARR: Write pa befintligt test ar inte tillatet: ' + rel)
    if tool_name == 'Edit':
        old_s = tool_input.get('old_string', '')
        new_s = tool_input.get('new_string', '')
        if _tar_bort_assert(old_s, new_s):
            _blockera('SPARR: assert i befintligt test andras: ' + rel)
    if tool_name == 'MultiEdit':
        for e in (tool_input.get('edits') or []):
            if _tar_bort_assert(e.get('old_string', ''), e.get('new_string', '')):
                _blockera('SPARR: assert i befintligt test andras: ' + rel)


def _sparr_tester_bash(cmd, cwd, tillatna, prompter):
    traff = _RE_TESTS_RM.search(cmd) or _RE_TESTS_GIT_RM.search(cmd)
    if not traff:
        return
    for tok in _skala(cmd):
        if not tok.startswith('tests/'):
            continue
        rel = tok
        if not _fil_fanns_i_head(cwd, rel):
            continue
        if rel in tillatna:
            continue
        if kommando_ordagrant_i_prompter(cmd, prompter):
            return
        _blockera('SPARR: rm/git rm/mv pa befintligt test ar inte tillatet: ' + rel)


def _sparr_tester_bash_skriv(cmd, cwd, tillatna, prompter):
    hits = []
    for rgx, regel in _RE_WRITES:
        for m in rgx.finditer(cmd):
            rel = m.group(1)
            if not _fil_fanns_i_head(cwd, rel):
                continue
            if rel in tillatna:
                continue
            hits.append((rel, regel))
    if not hits:
        return
    if kommando_ordagrant_i_prompter(cmd, prompter):
        return
    rel, regel = hits[0]
    _blockera('SPARR: skriver till befintligt test (' + regel + '): ' + rel)


def _sparr_tester_bash_utokad(cmd, cwd, tillatna, prompter):
    '''Fangar absoluta sokvagar, mv src/dst och python -m mot tests/.'''
    try:
        all_toks = _skala(cmd)
    except Exception:
        return
    subs = _dela_subkmd(all_toks)
    hits = []
    for sub in subs:
        hits.extend(_samla_hits(sub, cwd))
    if not hits:
        return
    for rel, intent in hits:
        if not _fil_fanns_i_head(cwd, rel):
            continue
        if rel in tillatna:
            continue
        if kommando_ordagrant_i_prompter(cmd, prompter):
            return
        if intent == 'rm/git rm/mv':
            _blockera('SPARR: rm/git rm/mv pa befintligt test ar inte tillatet: ' + rel)
        _blockera('SPARR: skriver till befintligt test (' + intent + '): ' + rel)


def _las_godkanda(transcript_path):
    if not transcript_path:
        return set()
    try:
        prompter = las_prompter_ur_transcript(transcript_path)
    except Exception:
        return set()
    return _godkanda_regelandringar(prompter)


def _hantera(payload):
    tool_name = payload.get('tool_name', '')
    tool_input = payload.get('tool_input') or {}
    transcript_path = payload.get('transcript_path')
    cwd = _projekt_rot(payload.get('cwd') or os.getcwd())
    stopp = _las_stopp_text(cwd)
    tillatna = _las_tillatna(transcript_path)
    godkanda = _las_godkanda(transcript_path)
    try:
        session_prompter = las_prompter_ur_transcript(transcript_path) if transcript_path else []
    except Exception:
        session_prompter = []
    session = _las_session(session_prompter)

    if tool_name in _FORBJUDNA_VERKTYG:
        _blockera(
            'SPARR: ' + tool_name + ' ar inte tillaten i nattkorningen. '
            'Vanta med sleep 500 + tail i forgrunden.'
        )

    if tool_name in _SKRIVVERKTYG:
        path = tool_input.get('file_path', '')
        if isinstance(path, str) and 'logs/STOPP' in path:
            _blockera('SPARR: Edit/Write/MultiEdit pa logs/STOPP ar inte tillatet.')
        if isinstance(path, str) and 'DEPLOY_GODKAND' in path:
            _blockera('DEPLOY_GODKAND skrivs bara av chatten efter Max godkannande')
        if er_credential_sokvag(path):
            _blockera('SPARR: inloggningsuppgifter far inte lasas: ' + path)
        if stopp is not None:
            _blockera('SPARR (logs/STOPP): skrivande verktyg blockerat. ' + stopp)
        _sparr_regel_edit(tool_name, tool_input, cwd, godkanda)
        _sparr_tester_edit(tool_name, tool_input, cwd, tillatna, session)
        sys.exit(0)

    if tool_name == 'Read':
        path = tool_input.get('file_path', '')
        if er_credential_sokvag(path):
            _blockera('SPARR: inloggningsuppgifter far inte lasas: ' + path)
        sys.exit(0)

    if tool_name != 'Bash':
        sys.exit(0)

    cmd = tool_input.get('command', '')
    if not isinstance(cmd, str):
        sys.exit(0)

    if tool_input.get('run_in_background'):
        _blockera('SPARR: bakgrundskorning ar inte tillaten')

    if er_credential_kommando(cmd):
        _blockera('SPARR: inloggningsuppgifter far inte lasas: ' + maskera(cmd))

    if er_processdodande(cmd):
        _blockera('SPARR: processer far inte dodas: ' + cmd)

    if 'logs/STOPP' in cmd and not _ar_k_sh_ny(cmd):
        _blockera('SPARR: kommando ror logs/STOPP: ' + cmd)

    if 'DEPLOY_GODKAND' in cmd:
        _blockera('DEPLOY_GODKAND skrivs bara av chatten efter Max godkannande')

    try:
        prompter = las_prompter_ur_transcript(transcript_path) if transcript_path else []
    except Exception:
        prompter = []
    _sparr_tester_bash(cmd, cwd, tillatna, prompter)
    _sparr_tester_bash_skriv(cmd, cwd, tillatna, prompter)
    _sparr_tester_bash_utokad(cmd, cwd, tillatna, prompter)
    _sparr_regel_bash(cmd, cwd, godkanda, prompter)

    ar_prod = er_produktionskommando(cmd)

    if stopp is not None:
        if _ar_git_blockerat(cmd):
            _blockera('SPARR (logs/STOPP): git-kommando blockerat: ' + cmd + '. ' + stopp)
        if ar_prod:
            _blockera('SPARR (logs/STOPP): produktionskommando blockerat: ' + cmd + '. ' + stopp)
        sys.exit(0)

    if _har_k_sh(cwd) and not _borjar_med_k_sh(cmd):
        _blockera('SPARR: kor via bash scripts/k.sh: ' + cmd)

    if not ar_prod:
        sys.exit(0)

    if not transcript_path:
        _blockera('SPARR: transcript_path saknas, kan ej verifiera prompten.')
    try:
        prompter = las_prompter_ur_transcript(transcript_path)
    except Exception as e:
        _blockera('SPARR: kan inte lasa transcript %s: %s' % (transcript_path, e))

    if kommando_ordagrant_i_prompter(cmd, prompter):
        sys.exit(0)
    _blockera('SPARR: produktionskommando som inte star ordagrant i prompten: ' + cmd)


def main():
    raw = sys.stdin.read()
    if not raw.strip():
        sys.exit(0)
    try:
        payload = json.loads(raw)
    except Exception:
        sys.exit(0)
    _hantera(payload)


if __name__ == '__main__':
    main()
