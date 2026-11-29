#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''Vakt: stoppar hangda ko-korningar och klarar fjarromstart.

Korrs var minut av en egen LaunchAgent, oberoende av bevakaren.
Varje anrop skriver en rad i output/ko/vakt.log.
'''
import os
import re
import signal
import subprocess
import sys
import time
from datetime import datetime, timezone


ROT = os.environ.get('STARTKLART_REPO') or os.path.normpath(
    os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
)
KO = os.path.join(ROT, 'output', 'ko')
KORNINGAR = os.path.join(ROT, 'output', 'korningar')
VAKTLOG = os.path.join(KO, 'vakt.log')
BEVLOG = os.path.join(KO, 'bevakare.log')
OMSTART = os.path.join(KO, 'OMSTART')
LABEL_KO = 'ai.startklart.ko'
HANG_SEK = 20 * 60
BEV_TYST_SEK = 15 * 60
ROTERA_BYTES = 1024 * 1024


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
    _rotera(VAKTLOG)
    with open(VAKTLOG, 'a', encoding='utf-8') as f:
        f.write('%s %s\n' % (_nu(), text))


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


def _cmdline(pid):
    try:
        r = subprocess.run(['ps', '-o', 'command=', '-p', str(pid)],
                           capture_output=True, text=True, timeout=5)
    except (OSError, subprocess.SubprocessError):
        return ''
    return r.stdout.strip()


def _senaste_jsonl_tid(nnn):
    kor_mapp = os.path.join(KORNINGAR, nnn)
    senaste = 0.0
    if not os.path.isdir(kor_mapp):
        return None
    for n in os.listdir(kor_mapp):
        if n.startswith('claude') and n.endswith('.jsonl'):
            p = os.path.join(kor_mapp, n)
            try:
                t = os.path.getmtime(p)
            except OSError:
                continue
            if t > senaste:
                senaste = t
    return senaste if senaste > 0 else None


def _stoppa_grupp(pid):
    try:
        pgid = os.getpgid(pid)
    except OSError:
        pgid = pid
    try:
        os.killpg(pgid, signal.SIGTERM)
    except OSError:
        try:
            os.kill(pid, signal.SIGTERM)
        except OSError:
            return
    for _ in range(10):
        if not _lever(pid):
            return
        time.sleep(1)
    try:
        os.killpg(pgid, signal.SIGKILL)
    except OSError:
        try:
            os.kill(pid, signal.SIGKILL)
        except OSError:
            pass


def _kickstart(label):
    uid = os.getuid()
    mal = 'gui/%d/%s' % (uid, label)
    func = globals().get('_launchctl_hook')
    if func:
        func(['launchctl', 'kickstart', '-k', mal])
        return
    try:
        subprocess.run(['launchctl', 'kickstart', '-k', mal],
                       capture_output=True, timeout=10)
    except (OSError, subprocess.SubprocessError):
        pass


def _lista_pagar():
    ut = []
    if not os.path.isdir(KO):
        return ut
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
        ut.append((n, mapp, pagar))
    return ut


def _hangd(torr=False):
    nu = time.time()
    for nnn, mapp, pagar in _lista_pagar():
        pid = _las_pid(pagar)
        if not pid or not _lever(pid):
            continue
        cmd = _cmdline(pid)
        if 'claude' not in cmd:
            continue
        t = _senaste_jsonl_tid(nnn)
        if t is None or (nu - t) < HANG_SEK:
            continue
        if torr:
            _logga('TORR HANGD %s pid=%d' % (nnn, pid))
            continue
        _stoppa_grupp(pid)
        _logga('HANGD %s pid=%d stoppad' % (nnn, pid))


def _omstart(torr=False):
    if not os.path.exists(OMSTART):
        return
    for nnn, mapp, pagar in _lista_pagar():
        pid = _las_pid(pagar)
        if not pid or not _lever(pid):
            continue
        cmd = _cmdline(pid)
        if 'claude' not in cmd:
            continue
        if torr:
            _logga('TORR OMSTART stoppar %s pid=%d' % (nnn, pid))
            continue
        _stoppa_grupp(pid)
    if torr:
        _logga('TORR OMSTART skulle kickstart och byta namn')
        return
    _kickstart(LABEL_KO)
    stamp = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')
    mal = os.path.join(KO, 'OMSTART_%s.klar' % stamp)
    try:
        os.rename(OMSTART, mal)
    except OSError:
        pass
    _logga('OMSTART utford')


def _bevakare_tyst(torr=False):
    try:
        t = os.path.getmtime(BEVLOG)
    except OSError:
        return
    if (time.time() - t) < BEV_TYST_SEK:
        return
    for nnn, mapp, pagar in _lista_pagar():
        pid = _las_pid(pagar)
        if pid and _lever(pid):
            cmd = _cmdline(pid)
            if 'claude' in cmd:
                return
    if torr:
        _logga('TORR BEVAKARE omstartad')
        return
    _kickstart(LABEL_KO)
    _logga('BEVAKARE omstartad')


def main():
    torr = '--torrkorning' in sys.argv
    _logga('tick' + (' torr' if torr else ''))
    _hangd(torr=torr)
    _omstart(torr=torr)
    _bevakare_tyst(torr=torr)
    return 0


if __name__ == '__main__':
    sys.exit(main())
