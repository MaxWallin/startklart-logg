#!/usr/bin/env python3
'''Rendera forsta sidorna av vissa PDF:er till PNG for granskning.'''
import pymupdf
from pathlib import Path

ROT = Path('output/kartlaggning_311')
PNG_DIR = ROT / 'png'
PNG_DIR.mkdir(parents=True, exist_ok=True)

VAL = [
    ('osteraker_exempelritning_eldstad', ROT / 'pdf/osteraker/5041e5db1620_41958b6adf741b895_1759915501885_Exempelritning_20eldstad.pdf.pdf', [0, 1]),
    ('skr_planritningar_nybyggnad', ROT / 'pdf/taby/477c7e541d04_9926341294_Planritningar_20nybyggnad_20av_20enbostadshus.pdf.pdf', [0, 1]),
    ('skr_planritningar_tillbyggnad', ROT / 'pdf/taby/c477db588b6e_26341213_Planritningar_20tillbyggnad_20av_20enbostadshus.pdf.pdf', [0, 1]),
    ('osteraker_slutbesked_eldstad', ROT / 'pdf/osteraker/717c003e92ef__C3_A4ran_20om_20slutbesked_20-_20Eldstad_20-_20blankett.pdf.pdf', [0]),
    ('osteraker_kontrollplan_eldstad', ROT / 'pdf/osteraker/9a0b09a9d39a_LDSTAD_20-_20Boverkets_20NYA_20byggregler_20-_20blankett.pdf.pdf', [0]),
]


def main():
    for namn, path, sidor in VAL:
        if not path.exists():
            print(f'SAKNAS: {path}')
            continue
        try:
            doc = pymupdf.open(str(path))
        except Exception as e:
            print(f'FEL {namn}: {e}')
            continue
        print(f'{namn}: {len(doc)} sidor')
        for n in sidor:
            if n >= len(doc):
                continue
            page = doc[n]
            pix = page.get_pixmap(dpi=110)
            out = PNG_DIR / f'{namn}_sida{n+1}.png'
            pix.save(str(out))
            sz = out.stat().st_size
            print(f'  {out.name}: {sz} bytes')
        doc.close()


if __name__ == '__main__':
    main()
