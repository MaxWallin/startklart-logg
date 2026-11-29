"""Raknar beslut och oppna fragor per kategori."""
import json
from pathlib import Path

ROT = Path(__file__).resolve().parent.parent.parent
OS_DIR = ROT / 'docs' / 'os'
kat = json.load(open(OS_DIR / 'kategorier.json', encoding='utf-8'))['kategorier']


def rakna(md_text, rubrik):
    i = md_text.find(rubrik)
    if i < 0:
        return 0
    j = md_text.find('\n## ', i + 1)
    block = md_text[i:j if j > 0 else len(md_text)]
    rader = [r for r in block.splitlines() if r.strip().startswith('- ')]
    if len(rader) == 1 and 'Inget i' in rader[0]:
        return 0
    return len(rader)


print(f"{'id':<35} {'typ':<12} {'beslut':>7} {'oppna':>6}")
sum_b = sum_o = 0
for k in kat:
    md = (OS_DIR / f"{k['id']}.md").read_text(encoding='utf-8')
    b = rakna(md, '## Beslut av Max')
    o = rakna(md, '## \u00d6ppna fr\u00e5gor och backlog')
    sum_b += b
    sum_o += o
    print(f"{k['id']:<35} {k['typ']:<12} {b:>7} {o:>6}")
print(f"{'TOTALT':<35} {'':<12} {sum_b:>7} {sum_o:>6}")
print(f"\n{len(kat)} kategorier")
