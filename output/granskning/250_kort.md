# Kort granskning session 250

## COMMITS
6371721 feat(session250): rattningar efter deploy 249 - rivningens sista sida och guidens rubrikrad

## FALLNA KOMMANDON
- 2026-10-23T09:26:17Z exit=2 python3 scripts/baslinje.py
- 2026-10-23T09:31:03Z exit=1 python3 -m pytest tests/test_rivning_sista_sidan_250.py -v
- 2026-10-23T09:32:20Z exit=1 bash -c python3 -c \'import pymupdf\; print\(pymupdf.__version__\)\' 2\>\&1\; python3 -c \'import fitz\; print\(fitz.__v

## SVITEN
- 2026-10-23T10:01:34Z  2600 passed, 1 skipped, 59 warnings in 1947.10s (0:32:27)
- 2026-10-23T10:09:57Z  2600 passed, 1 skipped, 59 warnings in 1947.10s (0:32:27)

## TESTANDRINGAR
- Write tests/test_rivning_sista_sidan_250.py (ny)
- Edit tests/test_rivning_sista_sidan_250.py (ny)
  + ny: assert m is not None, 'formatZipStorlek saknas i ui.js'

## BORTTAGNA ELLER SKIPPADE
- tests/test_rivning_sista_sidan_250.py: @pytest.mark.skipif(shutil.which('node') is None,
- tests/test_rivning_sista_sidan_250.py: @pytest.mark.skipif(shutil.which('node') is None,
- tests/test_rivning_sista_sidan_250.py: @pytest.mark.skipif(shutil.which('node') is None,
- tests/test_rivning_sista_sidan_250.py: @pytest.mark.skipif(shutil.which('node') is None,

## STATUS PER BETECKNING
## PM — BASLINJE
Status: OK
## PN — e-tjänst
Status: OK
## PO — granska
Status: OK

## FORSLAG
1. Lyft `_bet_utan_kommun` ur `startklart/generators/kundguide.py` till `startklart/utils/beteckning.py` så båda guiderna slipper korsimport mellan generators-moduler. Nytta: tydligare beroende. Risk: enkel refaktor, test täcker.
2. `formatZipStorlek` saknar enhetstest för kB-tröskeln (99999 vs 100000 byte). Ett parametriserat test skulle låsa gränsen. Nytta: dokumenterad gräns. Risk: ingen.
3. Mejlflödets `bytes_total`-formatering i `static/js/eldstad.js:1751` använder fortfarande `(x/1048576).toFixed(1)` utan kB-fallback. Nästa gång mejlet står för en liten bilaga visas också `0,0 MB`. Nytta: konsistens. Risk: liten; mejlflödet är KUNDFLODE=0 och sällan använt i piloten.
