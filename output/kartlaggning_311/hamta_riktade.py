#!/usr/bin/env python3
'''Fast lista av riktade URL:er efter DDG-sok.'''
import sys
sys.path.insert(0, 'output/kartlaggning_311')
from hamta import kor_kommun
from pathlib import Path

RIKTADE = [
    ('osteraker', '0117', 'https://www.osteraker.se/byggabomiljo/bygganyttandraellerriva/anmalan.4.367d658917909e8fc2bad6.html'),
    ('osteraker', '0117', 'https://www.osteraker.se/byggabomiljo/miljonaturochhalsoskydd/brandskyddsotningocheldning.4.367d658917909e8fc2b5ed.html'),
    ('osteraker', '0117', 'https://www.osteraker.se/download/18.40523b741958b6adf741dd33/1761815049688/MALL%20-%20Kontrollplan%20-%20ELDSTAD%20-%20Boverkets%20NYA%20byggregler%20-%20blankett.pdf'),
    ('osteraker', '0117', 'https://www.osteraker.se/download/18.40523b741958b6adf741dd34/1761815100390/MALL%20-%20Kontrollplan%20-%20ELDSTAD%20-%20BBR%20och%20EKS%20-%20blankett.pdf'),
    ('vallentuna', '0115', 'https://www.vallentuna.se/bygga-bo-och-miljo/bygglov-och-anmalan/behover-jag-bygglov/eldstad'),
    ('vallentuna', '0115', 'https://dok.vallentuna.se/file/blanketter/bygga-bo-och-miljo/installation-av-eldstad-anmalan-enligt-pbf.pdf'),
    ('vallentuna', '0115', 'https://www.vallentuna.se/bygga-bo-och-miljo/bygglov-och-anmalan/det-ska-din-ansokan-anmalan-innehalla'),
    ('norrtalje', '0188', 'https://www.norrtalje.se/sjalvservice/bygga-bo-miljo/eldstad-och-rokkanal/'),
    ('norrtalje', '0188', 'https://www.norrtalje.se/info/trygghet-sakerhet/raddningstjansten/privatperson/din-eldstad/installera-ny-eller-andra-eldstad/'),
    ('norrtalje', '0188', 'https://prod.norrtalje.se/globalassets/sjalvservice/dokument/bygga-bo-miljo/anmalan-enligt-plan--och-bygglagen.pdf'),
]


def main():
    logg = []
    for namn, kod, url in RIKTADE:
        try:
            n = kor_kommun(namn, kod, url, logg)
            print(f'{namn} {url}: {n} sidor', flush=True)
        except Exception as e:
            print(f'{namn} {url}: FEL {e}', flush=True)
    rad = [f'{n}\t{s}\t{u}\t{e}' for n, u, s, e in logg]
    Path('output/kartlaggning_311/hamtlogg_riktade.tsv').write_text('\n'.join(rad), encoding='utf-8')


if __name__ == '__main__':
    main()
