#!/usr/bin/env python3
'''Jamfor tillagda rader i en patch mot nuvarande fil pa main.

Stdout: tabellrader "patch | fil | tillagda_rader | finns_pa_main | saknas"
samt "SAKNAS: <fil>: <rad>" for varje saknad rad.
'''
import os
import re
import sys
from pathlib import Path

REPO = Path('/Users/max/StartKlart')


def las_patch(patch_path):
    '''Parsar patch och returnerar dict: file -> list[added_line]'''
    result = {}
    cur = None
    with open(patch_path, 'r', encoding='utf-8', errors='replace') as f:
        for raw in f:
            line = raw.rstrip('\n')
            if line.startswith('+++ '):
                m = re.match(r'\+\+\+ b/(.+)$', line)
                if m:
                    cur = m.group(1)
                    result.setdefault(cur, [])
                else:
                    cur = None
                continue
            if line.startswith('--- '):
                continue
            if line.startswith('diff --git') or line.startswith('@@') or line.startswith('index '):
                continue
            if line.startswith('+') and cur is not None:
                added = line[1:]
                stripped = added.strip()
                if len(stripped) < 8:
                    continue
                result[cur].append(stripped)
    return result


def finns_pa_main(fil, rad):
    full = REPO / fil
    if not full.exists():
        return None
    try:
        with open(full, 'r', encoding='utf-8', errors='replace') as f:
            for line in f:
                if rad in line:
                    return True
        return False
    except Exception as e:
        print(f'FEL vid lasning {fil}: {e}', file=sys.stderr)
        return None


def analysera(patch_path):
    namn = str(Path(patch_path).relative_to(REPO))
    data = las_patch(patch_path)
    for fil, rader in data.items():
        if not rader:
            print(f'TAB|{namn}|{fil}|0|0|0')
            continue
        total = len(rader)
        finns = 0
        saknas_lista = []
        fil_saknas = False
        for rad in rader:
            res = finns_pa_main(fil, rad)
            if res is None:
                fil_saknas = True
                break
            if res:
                finns += 1
            else:
                saknas_lista.append(rad)
        if fil_saknas:
            print(f'TAB|{namn}|{fil}|{total}|FILSAKNAS|-')
            continue
        saknas_antal = total - finns
        print(f'TAB|{namn}|{fil}|{total}|{finns}|{saknas_antal}')
        for s in saknas_lista:
            print(f'SAKNAS|{namn}|{fil}|{s}')


if __name__ == '__main__':
    for p in sys.argv[1:]:
        analysera(p)
