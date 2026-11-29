"""Kallkontroll av docs/os/<id>.md.

Hittar alla kallhanvisningar i varje kategori-fil och verifierar att filen
finns och, nar `fil:rad` anvands, att raden finns i filen. Skriver
resultatet till output/os_444/kallkontroll.txt.
"""
import json
import re
from pathlib import Path

ROT = Path(__file__).resolve().parent.parent.parent
OS_DIR = ROT / 'docs' / 'os'
UT = ROT / 'output' / 'os_444' / 'kallkontroll.txt'

FIL_RAD = re.compile(r'`([^`\s]+?\.(?:md|json|py|html|css|js|txt|tsv|ini|sh|yml|yaml|toml|conf|log))(?::(\d+))?`')


def _ar_placeholder(sti: str) -> bool:
    return '*' in sti or '<' in sti or '?' in sti or sti.startswith('/opt/')


def _las_kategorier():
    data = json.loads((OS_DIR / 'kategorier.json').read_text(encoding='utf-8'))
    return data['kategorier']


def kontrollera():
    fel = []
    totalt = 0
    per_kategori = {}
    for k in _las_kategorier():
        md = OS_DIR / f"{k['id']}.md"
        if not md.exists():
            fel.append(f"{k['id']}: filen saknas")
            continue
        text = md.read_text(encoding='utf-8')
        kategorins_fel = []
        for traff in FIL_RAD.finditer(text):
            totalt += 1
            relsti = traff.group(1)
            rad = traff.group(2)
            if _ar_placeholder(relsti):
                continue
            if relsti.startswith('/'):
                sti = Path(relsti)
            else:
                sti = ROT / relsti
            if not sti.exists():
                kategorins_fel.append(f"  saknas: {relsti}")
                continue
            if rad is not None:
                try:
                    antal = sti.read_text(encoding='utf-8', errors='replace').count('\n') + 1
                except Exception as e:
                    kategorins_fel.append(f"  kan inte lasa: {relsti} ({e})")
                    continue
                if int(rad) > antal:
                    kategorins_fel.append(f"  rad {rad} > {antal}: {relsti}:{rad}")
        per_kategori[k['id']] = kategorins_fel
        fel.extend([f"{k['id']}:" + rad for rad in kategorins_fel]) if kategorins_fel else None

    rader = [
        f"Kallkontroll {Path(__file__).name}",
        f"Totalt antal kallhanvisningar: {totalt}",
        f"Trasiga: {sum(len(v) for v in per_kategori.values())}",
        '',
    ]
    for kid, fel_rader in per_kategori.items():
        if fel_rader:
            rader.append(f'[FEL] {kid}')
            rader.extend(fel_rader)
        else:
            rader.append(f'[OK] {kid}')
    UT.write_text('\n'.join(rader) + '\n', encoding='utf-8')
    return sum(len(v) for v in per_kategori.values())


if __name__ == '__main__':
    trasiga = kontrollera()
    raise SystemExit(1 if trasiga else 0)
