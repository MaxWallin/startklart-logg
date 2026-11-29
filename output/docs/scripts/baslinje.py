#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''Kontrollerar baslinjen (ren katalog, HEAD, deploybar diff) och skriver logs/STOPP vid fel.

Anvandning:
  python3 scripts/baslinje.py --head <sha> [--deploy-fran <sha>] [--kand-diff <fil> ...]
'''
import argparse
import os
import subprocess
import sys

ROT = os.environ.get('STARTKLART_REPO') or os.path.normpath(
    os.path.join(os.path.dirname(__file__), '..')
)
STOPP_FIL = os.path.join(ROT, 'logs', 'STOPP')

_DEPLOY_FILER = (
    'migrations/',
    'requirements.txt',
    'Dockerfile',
    '.dockerignore',
    'docker-compose.yml',
    'startklart/config.py',
)


def _kor(args):
    return subprocess.run(args, cwd=ROT, capture_output=True, text=True)


def _ren_katalog():
    r = _kor(['git', 'status', '--porcelain'])
    return r.returncode == 0 and r.stdout.strip() == ''


def _head():
    r = _kor(['git', 'rev-parse', 'HEAD'])
    return r.stdout.strip() if r.returncode == 0 else ''


def _origin_main():
    r = _kor(['git', 'rev-parse', 'origin/main'])
    return r.stdout.strip() if r.returncode == 0 else ''


def _origin_main_ar_forfader_till_head():
    r = _kor(['git', 'merge-base', '--is-ancestor', 'origin/main', 'HEAD'])
    return r.returncode == 0


def _diff_filer(fran):
    r = _kor(['git', 'diff', '--name-only', fran + '..HEAD'])
    if r.returncode != 0:
        return None
    return [l for l in r.stdout.splitlines() if l.strip()]


def _ar_deployfil(path):
    for p in _DEPLOY_FILER:
        if p.endswith('/'):
            if path.startswith(p):
                return True
        elif path == p:
            return True
    return False


def _skriv_stopp(text):
    os.makedirs(os.path.dirname(STOPP_FIL), exist_ok=True)
    with open(STOPP_FIL, 'w', encoding='utf-8') as f:
        f.write(text + '\n')


def _kontrollera(head_sha, deploy_fran, kand_diff):
    if not _ren_katalog():
        return 'arbetskatalogen ar inte ren', None
    head = _head()
    if not head.startswith(head_sha):
        return 'HEAD %s borjar inte med %s' % (head, head_sha), None
    origin = _origin_main()
    grenlage = False
    if origin != head:
        if _origin_main_ar_forfader_till_head():
            grenlage = True
        else:
            return 'origin/main (%s) ar inte lika med HEAD (%s)' % (origin, head), None
    if deploy_fran:
        filer = _diff_filer(deploy_fran)
        if filer is None:
            return 'kunde inte lasa git diff %s..HEAD' % deploy_fran, None
        oval = sorted(set(filer) - set(kand_diff or []))
        deploy = [f for f in oval if _ar_deployfil(f)]
        if deploy:
            return 'deployfil(er) andrade utan --kand-diff: %s' % ', '.join(deploy), None
    if grenlage:
        return None, 'BASLINJE grenlage: HEAD fore origin/main'
    return None, None


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--head')
    p.add_argument('--deploy-fran')
    p.add_argument('--kand-diff', action='append', default=[])
    args = p.parse_args()
    head_sha = args.head
    if not head_sha:
        head_sha = _head()
        if not head_sha:
            text = 'STOPP: kunde inte lasa git rev-parse HEAD'
            print(text)
            _skriv_stopp(text)
            sys.exit(1)
        print('BASLINJE anvander HEAD %s' % head_sha)
    orsak, info = _kontrollera(head_sha, args.deploy_fran, args.kand_diff)
    if orsak:
        text = 'STOPP: ' + orsak
        print(text)
        _skriv_stopp(text)
        sys.exit(1)
    if info:
        print(info)
    print('BASLINJE OK')
    sys.exit(0)


if __name__ == '__main__':
    main()
