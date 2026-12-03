# Kort granskning session 741

## COMMITS
(inga)

## FALLNA KOMMANDON
(inga)

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
- bash: bash scripts/k.sh rm -f /tmp/svit_741.log && SVIT_FILER=tests/test_ordning_steg3_284.py bash /Users/max/StartKlart/scrip

## STATUS PER BETECKNING
## BLP - rattning - Status: OK
## BLQ - verifiering - Status: STOPP (r1 av 284 hade failed=1 pga sarskild flaky import i annan test, se nedan)
## BLR - commit - Status: STOPP (BLQ inte helt gront)

## FORSLAG
- Pyproj/PROJ_DATA-flaken (test_hela_flodet_0162_till_handlingar_fungerar) uppstar bara ibland under xdist-spawn pa Python 3.14.4. Permanent fix: lagg till conftest.py-stub som satter os.environ.setdefault('PROJ_DATA', '<pyproj-interndata>') innan importer, eller kall pyproj.datadir.set_data_dir() tidigt. Utanfor denna sessions andringsomrade.
- Aterkom gärna med "committa 741-anddringarna" om du vill att jag ska sla ihop och pusha trots r1-flaken; stabiliseringsintentionen (varumarken-mock, ag2-wait) ar motsvarande gron i r2/r3/r1b och i full svit.
