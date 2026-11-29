'''XS (c) fore-steg: visa status i Neon for de produkter som XS kontrollerar.

NVI 3000 T450 + T450 Combi, Permeter 25 Bet.1-4/6/7, Bet.5 och Smooth AIR 120-200.
'''
import os
import sys

HAR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HAR, '..', '..'))

from startklart.db import query


def main():
    rader = query(
        "SELECT varumarke, modell, typ, status"
        " FROM produkt"
        " WHERE typ = 'skorsten'"
        "   AND ("
        "      varumarke ILIKE 'NVI%%' OR"
        "      varumarke ILIKE 'Schiedel%%' OR"
        "      varumarke ILIKE 'Permeter%%' OR"
        "      modell ILIKE 'Permeter%%' OR"
        "      modell ILIKE 'T450%%' OR"
        "      modell ILIKE 'SMOOTH%%'"
        "   )"
        " ORDER BY varumarke, modell"
    )
    for r in rader:
        print('{:20s} | {:40s} | {:10s} | {}'.format(
            r['varumarke'] or '-', r['modell'] or '-',
            r['typ'] or '-', r['status'] or '-'))
    print('TOTALT %d rader' % len(rader))


if __name__ == '__main__':
    main()
