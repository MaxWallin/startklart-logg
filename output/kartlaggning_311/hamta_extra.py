#!/usr/bin/env python3
'''Riktade startpunkter for Osteraker, Vallentuna, Norrtalje.'''
import sys
sys.path.insert(0, 'output/kartlaggning_311')
from hamta import kor_kommun

EXTRA = [
    ('osteraker', '0117', 'https://www.osteraker.se/bygga-bo-och-miljo/bygga-nytt-andra-eller-riva/eldstad-och-rokkanal/'),
    ('osteraker', '0117', 'https://www.osteraker.se/bygga-bo-och-miljo/bygga-nytt-andra-eller-riva/anmalan/eldstad-och-rokkanal/'),
    ('vallentuna', '0115', 'https://www.vallentuna.se/bygga-bo-och-miljo/bygga-nytt-andra-eller-riva/'),
    ('vallentuna', '0115', 'https://www.vallentuna.se/bygga-bo-och-miljo/bygga-nytt-andra-eller-riva/anmalan/'),
    ('vallentuna', '0115', 'https://www.vallentuna.se/bygga-bo-och-miljo/bygga-nytt-andra-eller-riva/anmalan/eldstad-och-rokkanal/'),
    ('norrtalje', '0188', 'https://www.norrtalje.se/bo-bygga-och-miljo/bygga-nytt-andra-eller-riva/anmalan/eldstad-och-rokkanal/'),
    ('norrtalje', '0188', 'https://www.norrtalje.se/bo-bygga-och-miljo/bygga-nytt-andra-eller-riva/'),
]


def main():
    logg = []
    for namn, kod, url in EXTRA:
        try:
            n = kor_kommun(namn, kod, url, logg)
            print(f'{namn} {url}: {n} sidor', flush=True)
        except Exception as e:
            print(f'{namn} {url}: FEL {e}', flush=True)
    from pathlib import Path
    rad = [f'{n}\t{s}\t{u}\t{e}' for n, u, s, e in logg]
    (Path('output/kartlaggning_311/hamtlogg_extra.tsv')).write_text('\n'.join(rad), encoding='utf-8')


if __name__ == '__main__':
    main()
