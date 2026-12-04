# -*- coding: utf-8 -*-
import json
import os

from startklart.generators.sektion import rita_sektion_eldstad


def _indata():
    polygon = [(0.0, 0.0), (12.4, 0.0), (12.4, 8.7), (0.0, 8.7)]
    return dict(
        kommunnamn='Taby',
        beteckning='TABY LAHALL 12:9',
        langd_m=12.4, bredd_m=8.7, takform='sadeltak',
        vagghojd_m=2.6, taklutning_grader=27.0,
        skorsten_x_m=6.2, skorsten_y_m=2.175,
        rokkanal_typ='invandig',
        rokror_diameter_mm=150,
        polygon=polygon,
        skorsten_punkt=(6.2, 2.175),
    )


def main():
    pdf, png, meta = rita_sektion_eldstad(_indata())
    out = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(out, 'sektion_lahall.pdf'), 'wb') as f:
        f.write(pdf)
    with open(os.path.join(out, 'sektion_lahall.png'), 'wb') as f:
        f.write(png)
    with open(os.path.join(out, 'sektion_meta.json'), 'w') as f:
        json.dump(meta, f, indent=2, default=str)
    print('OK', len(pdf), len(png))


if __name__ == '__main__':
    main()
