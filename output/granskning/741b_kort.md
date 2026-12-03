# Kort granskning session 741b

## COMMITS
9487b52 Ko 741: stabilisera test 284 (mocka varumarken) och ag2 (vanta pa eld-pilot-info)

## FALLNA KOMMANDON
(inga)

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BLV - commit - Status: OK

## FORSLAG
- Pyproj/PROJ_DATA-flaken (test_hela_flodet_0162_till_handlingar_fungerar vid xdist-spawn pa Python 3.14.4) kvarstar som 741:s forslag anger. Lampligt att ta i egen ko: lagg till conftest.py-stub som satter os.environ.setdefault('PROJ_DATA', ...) eller kalla pyproj.datadir.set_data_dir() tidigt.
