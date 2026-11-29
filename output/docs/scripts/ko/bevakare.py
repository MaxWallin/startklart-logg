#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''Bevakare: startar Claude Code pa jobb under output/ko/.

Korrs en gang per anrop (launchd var minut).
Val, spar, kall till claude -p, aterupptagning, KLAR och granskning.
Flaggor till claude enligt code.claude.com/docs/en/headless:
  -p, --output-format stream-json, --verbose, --dangerously-skip-permissions,
  --resume <session_id> for aterupptagning.
'''
import hashlib
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import time
from datetime import datetime, timezone
try:
    from zoneinfo import ZoneInfo
except ImportError:
    ZoneInfo = None


ROT = os.environ.get('STARTKLART_REPO') or os.path.normpath(
    os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
)
KO = os.path.join(ROT, 'output', 'ko')
KORNINGAR = os.path.join(ROT, 'output', 'korningar')
LAS = os.path.join(KO, 'LAS')
UTLOGGAD = os.path.join(KO, 'UTLOGGAD')
KVOT = os.path.join(KO, 'KVOT')
BEVLOG = os.path.join(KO, 'bevakare.log')
MAX_LAS_SEK = 4 * 3600
MAX_FORSOK_EXTRA = 3
MAX_LOGG_BYTES = 200 * 1048576
ROTERA_BYTES = 1024 * 1024
UTLOGGAD_INTERVALL_SEK = 10 * 60
KVOT_INTERVALL_SEK = 24 * 3600

_FORBJUDET = (
    'ssh ', 'scp ', 'rsync ', '--skicka', '--apply',
    'https://startklart.ai', '89.167.47.25', 'docker compose',
)

_RE_SHA256 = re.compile(r'^sha256: ([0-9a-fA-F]{64})$')
_RE_TID = re.compile(r'^tid: (\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z)$')
_RE_AUTHFEL = re.compile(
    r'authentication_failed|OAuth token has been revoked',
    re.IGNORECASE,
)
_RE_401 = re.compile(r'(?<![0-9])401(?![0-9])')
_RE_AUTH_ORD = re.compile(
    r'authentication|OAuth|unauthorized|login',
    re.IGNORECASE,
)
_RE_KVOTFEL = re.compile(
    r'out of extra usage|usage limit|rate limit',
    re.IGNORECASE,
)


def _nu():
    return datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


def _rotera(path):
    try:
        if os.path.getsize(path) >= ROTERA_BYTES:
            os.replace(path, path + '.1')
    except OSError:
        pass


def _logga(text):
    os.makedirs(KO, exist_ok=True)
    _rotera(BEVLOG)
    with open(BEVLOG, 'a', encoding='utf-8') as f:
        f.write('%s %s\n' % (_nu(), text))


def _las_ar_fri():
    try:
        t = os.path.getmtime(LAS)
    except OSError:
        return True
    pid = _las_pid(LAS)
    if pid is not None:
        try:
            os.kill(pid, 0)
            lever = True
        except ProcessLookupError:
            lever = False
        except OSError:
            lever = True
        if not lever and not _nagon_claude_lever():
            _logga('las med dod pid %d borttagen' % pid)
            _ta_bort_las()
            return True
    return (time.time() - t) >= MAX_LAS_SEK


def _nagon_claude_lever():
    if not os.path.isdir(KO):
        return False
    for n in sorted(os.listdir(KO)):
        mapp = os.path.join(KO, n)
        if not os.path.isdir(mapp) or not re.fullmatch(r'\d+[b-z]?', n):
            continue
        if not os.path.exists(os.path.join(mapp, 'PAGAR')):
            continue
        if os.path.exists(os.path.join(mapp, 'KLAR')) or \
                os.path.exists(os.path.join(mapp, 'AVBRUTEN')) or \
                os.path.exists(os.path.join(mapp, 'AVBRUTEN_KVOT')):
            continue
        if _claude_lever_pa_korning(n):
            return True
    return False


def _skapa_las():
    os.makedirs(KO, exist_ok=True)
    with open(LAS, 'w', encoding='utf-8') as f:
        f.write('tid: %s\n' % _nu())
        f.write('pid: %d\n' % os.getpid())


def _ta_bort_las():
    try:
        os.remove(LAS)
    except OSError:
        pass


def _text_har_loginfel(text):
    if _RE_AUTHFEL.search(text):
        return True
    if _RE_401.search(text) and _RE_AUTH_ORD.search(text):
        return True
    return False


def _text_ur_claude_rad(obj):
    typ = obj.get('type')
    if typ in ('assistant', 'user'):
        return None
    om_resultat = typ == 'result' and obj.get('is_error')
    om_system = typ == 'system' and obj.get('subtype') not in (None, 'init')
    om_fel = typ == 'error' or obj.get('error') or obj.get('is_error')
    if not (om_resultat or om_system or om_fel):
        return None
    delar = []
    for nyckel in ('subtype', 'result', 'error', 'message'):
        v = obj.get(nyckel)
        if isinstance(v, str):
            delar.append(v)
    return ' '.join(delar)


def _har_loginfel(path):
    try:
        with open(path, 'r', encoding='utf-8', errors='replace') as f:
            for line in f:
                s = line.strip()
                if not s:
                    continue
                if s.startswith('{'):
                    try:
                        obj = json.loads(s)
                    except Exception:
                        if _text_har_loginfel(s):
                            return True
                        continue
                    text = _text_ur_claude_rad(obj)
                    if text and _text_har_loginfel(text):
                        return True
                elif _text_har_loginfel(s):
                    return True
    except OSError:
        return False
    return False


def _text_har_kvotfel(text):
    return bool(_RE_KVOTFEL.search(text or ''))


def _har_kvotfel(path):
    try:
        with open(path, 'r', encoding='utf-8', errors='replace') as f:
            for line in f:
                s = line.strip()
                if not s or not s.startswith('{'):
                    continue
                try:
                    obj = json.loads(s)
                except Exception:
                    continue
                text = _text_ur_claude_rad(obj)
                if text and _text_har_kvotfel(text):
                    return True
    except OSError:
        return False
    return False


def _skriv_kvot(nnn):
    os.makedirs(KO, exist_ok=True)
    with open(KVOT, 'w', encoding='utf-8') as f:
        f.write('tid: %s\n' % _nu())
        f.write('nnn: %s\n' % nnn)


def _kvot_hindrar():
    try:
        t = os.path.getmtime(KVOT)
    except OSError:
        return False
    if (time.time() - t) < KVOT_INTERVALL_SEK:
        _logga('kvot, vantar')
        return True
    try:
        os.remove(KVOT)
    except OSError:
        pass
    _logga('kvot, intervall over')
    return False


def _skriv_utloggad(nnn):
    os.makedirs(KO, exist_ok=True)
    with open(UTLOGGAD, 'w', encoding='utf-8') as f:
        f.write('tid: %s\n' % _nu())
        f.write('nnn: %s\n' % nnn)


def _prov_inloggad():
    try:
        r = subprocess.run(
            ['claude', '-p', 'hej', '--dangerously-skip-permissions',
             '--output-format', 'stream-json', '--verbose'],
            cwd=_claude_cwd(), capture_output=True, text=True, timeout=60,
        )
    except (OSError, subprocess.SubprocessError):
        return False
    if r.returncode != 0:
        return False
    if _text_har_loginfel((r.stdout or '') + (r.stderr or '')):
        return False
    return True


def _utloggad_hindrar():
    try:
        t = os.path.getmtime(UTLOGGAD)
    except OSError:
        return False
    if (time.time() - t) < UTLOGGAD_INTERVALL_SEK:
        _logga('utloggad, vantar')
        return True
    if _prov_inloggad():
        try:
            os.remove(UTLOGGAD)
        except OSError:
            pass
        _logga('utloggad, inloggning aterstalld')
        return False
    try:
        os.utime(UTLOGGAD, None)
    except OSError:
        pass
    _logga('utloggad, vantar')
    return True


def _las_pid(path):
    try:
        with open(path, 'r', encoding='utf-8') as f:
            for line in f:
                if line.startswith('pid:'):
                    return int(line.split(':', 1)[1].strip())
    except (OSError, ValueError):
        return None
    return None


def _lever(pid):
    if not pid:
        return False
    try:
        os.kill(pid, 0)
        return True
    except OSError:
        return False


def _doda_grupp(pid):
    try:
        os.killpg(os.getpgid(pid), signal.SIGKILL)
    except OSError:
        try:
            os.kill(pid, signal.SIGKILL)
        except OSError:
            pass


def _stoppa_server():
    try:
        subprocess.run(['bash', 'scripts/server.sh', 'stop'], cwd=ROT,
                       capture_output=True, timeout=15)
    except Exception:
        pass


def _lista_jobb():
    if not os.path.isdir(KO):
        return []
    namn = []
    for n in sorted(os.listdir(KO)):
        p = os.path.join(KO, n)
        if not os.path.isdir(p):
            continue
        if not re.fullmatch(r'\d+[b-z]?', n):
            continue
        if not os.path.exists(os.path.join(p, 'KOR')):
            continue
        klart = ('PAGAR', 'KLAR', 'AVVISAD', 'AVBRUTEN', 'AVBRUTEN_FEL',
                 'AVBRUTEN_KVOT')
        if any(os.path.exists(os.path.join(p, m)) for m in klart):
            continue
        namn.append(n)
    return sorted(namn, key=lambda x: (int(re.match(r'\d+', x).group()), x))


def _las_prompt(mapp):
    p = os.path.join(mapp, 'prompt.md')
    if not os.path.exists(p):
        return None
    with open(p, 'r', encoding='utf-8') as f:
        return f.read()


def _sha256_av_fil(path):
    try:
        with open(path, 'rb') as f:
            return hashlib.sha256(f.read()).hexdigest()
    except OSError:
        return None


def _las_godkand_fil(path):
    try:
        with open(path, 'r', encoding='utf-8') as f:
            rader = f.read().splitlines()
    except OSError:
        return None, None, None
    if len(rader) not in (2, 3):
        return None, None, None
    m1 = _RE_SHA256.match(rader[0])
    m2 = _RE_TID.match(rader[1])
    if not m1 or not m2:
        return None, None, None
    nattfonster = False
    if len(rader) == 3:
        if rader[2] != 'nattfonster: ja':
            return None, None, None
        nattfonster = True
    return m1.group(1).lower(), m2.group(1), nattfonster


def _stockholm_timme():
    tz = ZoneInfo('Europe/Stockholm') if ZoneInfo else timezone.utc
    return datetime.now(tz).hour


def _ar_deploy_jobb(text):
    for ord_ in _FORBJUDET:
        if ord_ in (text or ''):
            return True
    return False


def _anvand_godkand(mapp):
    src = os.path.join(mapp, 'DEPLOY_GODKAND')
    dst = os.path.join(mapp, 'DEPLOY_GODKAND.anvand')
    if os.path.exists(src):
        try:
            os.rename(src, dst)
        except OSError:
            pass


def _deploy_godkand(mapp, text):
    prompt_path = os.path.join(mapp, 'prompt.md')
    godkand = os.path.join(mapp, 'DEPLOY_GODKAND')
    if not os.path.exists(godkand):
        return 'DEPLOY_GODKAND saknas'
    sha, tid, nattfonster = _las_godkand_fil(godkand)
    if not sha or not tid:
        return 'DEPLOY_GODKAND har fel format'
    prompt_sha = _sha256_av_fil(prompt_path)
    if not prompt_sha or sha != prompt_sha.lower():
        return 'sha256 matchar inte prompt.md'
    try:
        t = datetime.strptime(tid, '%Y-%m-%dT%H:%M:%SZ')
        t = t.replace(tzinfo=timezone.utc)
    except ValueError:
        return 'tid har fel format'
    delta = (datetime.now(timezone.utc) - t).total_seconds()
    if delta > 3 * 3600:
        return 'DEPLOY_GODKAND aldre an 3 h'
    if delta < -300:
        return 'tid i framtiden mer an 5 min'
    rader = (text or '').splitlines()
    forsta = rader[0] if rader else ''
    if 'Deploy' not in forsta:
        return 'forsta raden saknar Deploy'
    timme = _stockholm_timme()
    if timme < 7 or timme > 22:
        if not nattfonster:
            return 'utanfor 07:00-22:59 Stockholm'
        _logga('%s nattfonster (Max-godkannande)' % os.path.basename(mapp))
    return None


def _granska_prompt(nnn, text, mapp=None):
    if text is None:
        return 'prompt.md saknas'
    if not text.startswith('Session %s' % nnn):
        return 'prompt.md borjar inte med Session %s' % nnn
    for ord_ in _FORBJUDET:
        if ord_ in text:
            if mapp is not None:
                orsak = _deploy_godkand(mapp, text)
                if orsak is None:
                    return None
                return 'deploy ej godkand (%s): %s' % (ord_.strip(), orsak)
            return 'forbjudet ord: ' + ord_.strip()
    return None


def _avvisa(mapp, orsak):
    with open(os.path.join(mapp, 'AVVISAD'), 'w', encoding='utf-8') as f:
        f.write('%s %s\n' % (_nu(), orsak))


def _skriv_pagar(mapp, pid):
    with open(os.path.join(mapp, 'PAGAR'), 'w', encoding='utf-8') as f:
        f.write('tid: %s\n' % _nu())
        f.write('pid: %d\n' % pid)


def _skriv_avbruten(mapp, orsak):
    with open(os.path.join(mapp, 'AVBRUTEN'), 'w', encoding='utf-8') as f:
        f.write('tid: %s\n' % _nu())
        f.write('orsak: %s\n' % orsak)
    _anvand_godkand(mapp)


def _skriv_avbruten_kvot(mapp):
    with open(os.path.join(mapp, 'AVBRUTEN_KVOT'), 'w', encoding='utf-8') as f:
        f.write('tid: %s\n' % _nu())
        f.write('orsak: kvot slut\n')
    _anvand_godkand(mapp)


def _har_assistent_turn(korning_mapp):
    if not os.path.isdir(korning_mapp):
        return False
    for n in sorted(os.listdir(korning_mapp)):
        if not (n.startswith('claude') and n.endswith('.jsonl')):
            continue
        p = os.path.join(korning_mapp, n)
        try:
            with open(p, 'r', encoding='utf-8', errors='replace') as f:
                for line in f:
                    s = line.strip()
                    if not s.startswith('{'):
                        continue
                    try:
                        obj = json.loads(s)
                    except Exception:
                        continue
                    if obj.get('type') == 'assistant':
                        return True
        except OSError:
            continue
    return False


def _skriv_klar(mapp, exit_kod, forsok, head_fore, head_efter):
    avbr = os.path.join(mapp, 'AVBRUTEN')
    if os.path.exists(avbr):
        try:
            os.rename(avbr, os.path.join(mapp, 'AVBRUTEN_FEL'))
        except OSError:
            pass
    with open(os.path.join(mapp, 'KLAR'), 'w', encoding='utf-8') as f:
        f.write('tid: %s\n' % _nu())
        f.write('exit: %d\n' % exit_kod)
        f.write('forsok: %d\n' % forsok)
        f.write('head_fore: %s\n' % head_fore)
        f.write('head_efter: %s\n' % head_efter)
    _anvand_godkand(mapp)


def _claude_lever_pa_korning(nnn):
    kor_mapp = os.path.join(KORNINGAR, nnn)
    if os.path.isdir(kor_mapp):
        for n in os.listdir(kor_mapp):
            if n.startswith('claude') and n.endswith('.jsonl'):
                p = os.path.join(kor_mapp, n)
                try:
                    if time.time() - os.path.getmtime(p) < 600:
                        return True
                except OSError:
                    continue
    if os.environ.get('STARTKLART_BEVAKARE_NO_PGREP'):
        return False
    hem_norm = os.path.realpath(_claude_cwd())
    try:
        r = subprocess.run(['pgrep', '-f', 'claude'], capture_output=True,
                           text=True, timeout=5)
    except (OSError, subprocess.SubprocessError):
        return False
    for pid in r.stdout.split():
        if pid == str(os.getpid()):
            continue
        try:
            cwd = os.readlink('/proc/%s/cwd' % pid)
        except OSError:
            try:
                rr = subprocess.run(['lsof', '-a', '-p', pid, '-d', 'cwd',
                                      '-Fn'], capture_output=True, text=True,
                                     timeout=5)
                cwd = ''
                for line in rr.stdout.splitlines():
                    if line.startswith('n'):
                        cwd = line[1:]
                        break
            except (OSError, subprocess.SubprocessError):
                cwd = ''
        if cwd and os.path.realpath(cwd) == hem_norm:
            return True
    return False


def _skriv_forslag(nnn):
    rap = os.path.join(KORNINGAR, nnn, 'rapport.md')
    ut = os.path.join(KORNINGAR, nnn, 'forslag.md')
    if not os.path.exists(rap):
        with open(ut, 'w', encoding='utf-8') as f:
            f.write('')
        return
    try:
        with open(rap, 'r', encoding='utf-8') as f:
            text = f.read()
    except OSError:
        text = ''
    rader = []
    in_section = False
    for line in text.splitlines():
        s = line.strip()
        if not in_section:
            if re.match(r'^#+\s*Forslag\s*$', s) or re.match(
                    r'^#+\s*F\u00f6rslag\s*$', s):
                in_section = True
            continue
        if s.startswith('#'):
            break
        s2 = re.sub(r'^[-*\u2022]\s*', '', s)
        s2 = re.sub(r'^\d+[.)]\s*', '', s2)
        if s2:
            rader.append(s2)
    with open(ut, 'w', encoding='utf-8') as f:
        for r in rader:
            f.write(r + '\n')


def _head():
    r = subprocess.run(
        ['git', 'rev-parse', 'HEAD'], cwd=ROT, capture_output=True, text=True,
    )
    return r.stdout.strip() if r.returncode == 0 else ''


def _session_id_ur_jsonl(path):
    try:
        with open(path, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    obj = json.loads(line)
                except Exception:
                    continue
                sid = obj.get('session_id')
                if sid:
                    return sid
    except OSError:
        return None
    return None


def _claude_cwd():
    hem = os.path.expanduser('~/startklart')
    return hem if os.path.isdir(hem) else ROT


def _kor_claude(prompt_text, ut_fil, resume_sid=None, pagar_mapp=None):
    os.makedirs(os.path.dirname(ut_fil), exist_ok=True)
    cmd = ['claude', '-p', prompt_text,
           '--dangerously-skip-permissions',
           '--output-format', 'stream-json',
           '--verbose',
           '--disallowedTools', 'Monitor,ScheduleWakeup']
    if resume_sid:
        cmd.extend(['--resume', resume_sid])
    with open(ut_fil, 'w', encoding='utf-8') as f:
        proc = subprocess.Popen(cmd, cwd=_claude_cwd(), stdout=f,
                                stderr=subprocess.STDOUT, start_new_session=True)
        if pagar_mapp:
            _skriv_pagar(pagar_mapp, proc.pid)
        if sys.platform == 'darwin':
            try:
                subprocess.Popen(['caffeinate', '-i', '-w', str(proc.pid)])
            except OSError:
                pass
        proc.wait()
    return proc.returncode


def _las_fortsatt(mapp):
    p = os.path.join(mapp, 'fortsatt.md')
    if not os.path.exists(p):
        return ''
    with open(p, 'r', encoding='utf-8') as f:
        return f.read()


def _kor_jobbet(mapp, nnn):
    korning_mapp = os.path.join(KORNINGAR, nnn)
    os.makedirs(korning_mapp, exist_ok=True)
    prompt_text = _las_prompt(mapp) or ''
    subprocess.run(
        ['bash', 'scripts/k.sh', '--ny'], cwd=ROT, capture_output=True,
    )
    ut_fil = os.path.join(korning_mapp, 'claude.jsonl')
    exit_kod = _kor_claude(prompt_text, ut_fil, pagar_mapp=mapp)
    forsok = 1
    if exit_kod != 0 and _har_loginfel(ut_fil):
        return exit_kod, forsok, 'utloggad'
    if exit_kod != 0 and _har_kvotfel(ut_fil):
        return exit_kod, forsok, 'kvot'
    sid = _session_id_ur_jsonl(ut_fil)
    fortsatt_text = _las_fortsatt(mapp)
    extra = 0
    while exit_kod != 0 and extra < MAX_FORSOK_EXTRA and sid:
        extra += 1
        ut = os.path.join(korning_mapp, 'claude_%d.jsonl' % extra)
        exit_kod = _kor_claude(fortsatt_text, ut, resume_sid=sid, pagar_mapp=mapp)
        forsok += 1
        if exit_kod != 0 and _har_loginfel(ut):
            return exit_kod, forsok, 'utloggad'
        if exit_kod != 0 and _har_kvotfel(ut):
            return exit_kod, forsok, 'kvot'
        ny_sid = _session_id_ur_jsonl(ut)
        if ny_sid:
            sid = ny_sid
    return exit_kod, forsok, ''


def _efterarbete(mapp, nnn, head_fore, exit_kod, forsok):
    korning_mapp = os.path.join(KORNINGAR, nnn)
    os.makedirs(korning_mapp, exist_ok=True)
    k_log = os.path.join(ROT, 'logs', 'k.log')
    if os.path.exists(k_log):
        shutil.copy2(k_log, os.path.join(korning_mapp, 'k.log'))
    rap = os.path.join(korning_mapp, 'rapport.md')
    if not os.path.exists(rap) and _har_assistent_turn(korning_mapp):
        orsak = 'nadde max forsok utan rapport.md'
        _skriv_avbruten(mapp, orsak)
        _logga('%s AVBRUTEN: %s' % (nnn, orsak))
        return
    try:
        subprocess.run(
            ['python3', 'scripts/granska.py',
             '--session', nnn, '--bas', head_fore, '--inga-arkiv'],
            cwd=ROT, capture_output=True, timeout=180,
        )
    except Exception:
        pass
    head_efter = _head()
    try:
        subprocess.run(
            ['python3', 'scripts/granska_kort.py', '--session', nnn,
             '--head-fore', head_fore, '--head-efter', head_efter],
            cwd=ROT, capture_output=True, timeout=60,
        )
    except Exception:
        pass
    _skriv_klar(mapp, exit_kod, forsok, head_fore, head_efter)
    _skriv_forslag(nnn)


def _ta_jobb(nnn):
    mapp = os.path.join(KO, nnn)
    prompt_text = _las_prompt(mapp)
    orsak = _granska_prompt(nnn, prompt_text, mapp=mapp)
    if orsak:
        _avvisa(mapp, orsak)
        _logga('%s AVVISAD: %s' % (nnn, orsak))
        return
    if _ar_deploy_jobb(prompt_text):
        sha = _sha256_av_fil(os.path.join(mapp, 'prompt.md')) or ''
        _logga('%s DEPLOY GODKAND sha256=%s' % (nnn, sha[:8]))
    _skriv_pagar(mapp, os.getpid())
    _logga('%s PAGAR' % nnn)
    head_fore = _head()
    exit_kod, forsok, status = _kor_jobbet(mapp, nnn)
    if status == 'utloggad':
        _skriv_utloggad(nnn)
        _skriv_avbruten(mapp, 'utloggad')
        _stoppa_server()
        _logga('%s AVBRUTEN: utloggad' % nnn)
        return
    if status == 'kvot':
        _skriv_kvot(nnn)
        _skriv_avbruten_kvot(mapp)
        _stoppa_server()
        _logga('%s AVBRUTEN_KVOT' % nnn)
        return
    _efterarbete(mapp, nnn, head_fore, exit_kod, forsok)
    _stoppa_server()
    _logga('%s KLAR exit=%d forsok=%d' % (nnn, exit_kod, forsok))


def _storlek_overskriden(nnn):
    k_log = os.path.join(ROT, 'logs', 'k.log')
    if os.path.exists(k_log) and os.path.getsize(k_log) > MAX_LOGG_BYTES:
        mb = os.path.getsize(k_log) // 1048576
        return 'logs/k.log %d MB > 200 MB' % mb
    kor_mapp = os.path.join(KORNINGAR, nnn)
    if os.path.isdir(kor_mapp):
        for n in sorted(os.listdir(kor_mapp)):
            if n.startswith('claude') and n.endswith('.jsonl'):
                p = os.path.join(kor_mapp, n)
                if os.path.getsize(p) > MAX_LOGG_BYTES:
                    return '%s %d MB > 200 MB' % (n, os.path.getsize(p) // 1048576)
    return None


def _kontroller_vid_anrop():
    if not os.path.isdir(KO):
        return
    for n in sorted(os.listdir(KO)):
        mapp = os.path.join(KO, n)
        if not os.path.isdir(mapp) or not re.fullmatch(r'\d+[b-z]?', n):
            continue
        pagar = os.path.join(mapp, 'PAGAR')
        if not os.path.exists(pagar):
            continue
        if os.path.exists(os.path.join(mapp, 'KLAR')):
            continue
        if os.path.exists(os.path.join(mapp, 'AVBRUTEN')):
            continue
        if os.path.exists(os.path.join(mapp, 'AVBRUTEN_KVOT')):
            continue
        pid = _las_pid(pagar)
        orsak = _storlek_overskriden(n)
        if orsak:
            if pid:
                _doda_grupp(pid)
            _skriv_avbruten(mapp, orsak)
            _stoppa_server()
            _ta_bort_las()
            _logga('%s AVBRUTEN: %s' % (n, orsak))
            continue
        if pid is None:
            if _claude_lever_pa_korning(n):
                continue
            orsak = 'PAGAR saknar PID och ingen claude-process aktiv'
            _skriv_avbruten(mapp, orsak)
            _stoppa_server()
            _ta_bort_las()
            _logga('%s AVBRUTEN: %s' % (n, orsak))
            continue
        if not _lever(pid):
            orsak = 'processen finns inte (omstart?)'
            _skriv_avbruten(mapp, orsak)
            _stoppa_server()
            _ta_bort_las()
            _logga('%s AVBRUTEN: %s' % (n, orsak))


def main():
    bara = '--bara-kontroll' in sys.argv
    _kontroller_vid_anrop()
    if bara:
        return 0
    if _utloggad_hindrar():
        return 0
    if _kvot_hindrar():
        return 0
    if not _las_ar_fri():
        _logga('las finns, hoppar')
        return 0
    _skapa_las()
    try:
        jobb = _lista_jobb()
        if not jobb:
            _logga('inga jobb')
            return 0
        nnn = jobb[0]
        _logga('%s valt' % nnn)
        _ta_jobb(nnn)
    finally:
        _ta_bort_las()
    return 0


if __name__ == '__main__':
    sys.exit(main())
