# Session 664 - avslutsrapport

## BDD - patch och riktat

Nyckelord: patch

Status: OK

- output/ko/663 har KLAR -> inte STOPP
- git status ren, git pull --ff-only: Already up to date
- git apply --3way 662.patch: konflikt bara i static/index.html cacheversion
- cacheversion satt till v=20261127h pa alla assets
- testfiler kopierade

```
Applied patch to 'static/index.html' with conflicts.
Applied patch to 'static/js/eldstad.js' cleanly.
Applied patch to 'static/js/map.js' cleanly.
Applied patch to 'tests/test_faktaruta_rokror_387.py' cleanly.
Applied patch to 'tests/test_fastighetstyp_tilluft_469.py' cleanly.
Applied patch to 'tests/test_frontend_kontrakt.py' cleanly.
Applied patch to 'tests/test_matt_ruta_189.py' cleanly.
Applied patch to 'tests/test_ordning_steg3_284.py' cleanly.
Applied patch to 'tests/test_paket_a_466.py' cleanly.
Applied patch to 'tests/test_rokror_alternativ_297.py' cleanly.
Applied patch to 'tests/test_rokror_forifyllning_211.py' cleanly.
Applied patch to 'tests/test_rokror_stos150_282.py' cleanly.
Applied patch to 'tests/test_stosledtext_219.py' cleanly.
Applied patch to 'tests/test_visa_hamtade_470.py' cleanly.
Applied patch to 'tests/test_visa_skorsten_472.py' cleanly.
U static/index.html
```

Riktat pytest pa alla tillatna testfiler:

```
collected 96 items
tests/test_visa_hamtade_470.py .....sssss                                [ 10%]
tests/test_fastighetstyp_tilluft_469.py ......ss                         [ 18%]
tests/test_visa_skorsten_472.py ....ssss..                               [ 29%]
tests/test_ordning_steg3_284.py ....ssssss.                              [ 40%]
tests/test_faktaruta_rokror_387.py ssssss....                            [ 51%]
tests/test_frontend_kontrakt.py ..........                               [ 61%]
tests/test_rokror_stos150_282.py sssss...                                [ 69%]
tests/test_rokror_forifyllning_211.py ...sss                             [ 76%]
tests/test_rokror_alternativ_297.py ssssss                               [ 82%]
tests/test_stosledtext_219.py ..ss                                       [ 86%]
tests/test_paket_a_466.py sss                                            [ 89%]
tests/test_matt_ruta_189.py ss                                           [ 91%]
tests/test_vald_byggnad_647.py ......                                    [ 97%]
tests/test_inget_register_648.py ..                                      [100%]
================== 52 passed, 44 skipped, 1 warning in 4.74s ===================
```

## BDE - svit, bild och commit

Nyckelord: SAMLAT

Status: OK

Svit EXAKT EN gang (bash scripts/svit.sh 664).

```
FAS A RESULTAT: passed=4432 failed=1 errors=0 skipped=10
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=4508 failed=1 errors=0 skipped=10
```

Enda falet: test_etiketter_overlapp_362.py (362 - kand instabil, i undantagslistan).
Godkant enligt specen (failed bara i kand instabil).

Skarmbilder (390 px, lokal server mock):

```
-rw-r--r--    1 max  staff  49330 Nov 27 11:39 steg1_vald_byggnad.png
-rw-r--r--    1 max  staff  52104 Nov 27 11:39 steg2_eldstadsmodell.png
```

Commit + push:

```
[main d65af5a] Ko 664: Vald byggnad + BYA-text + inget registret i produktvalet (647/648)
 17 files changed, 194 insertions(+), 102 deletions(-)
 create mode 100644 tests/test_inget_register_648.py
 create mode 100644 tests/test_vald_byggnad_647.py
To https://github.com/MaxWallin/StartKlart.git
   d74fe11..d65af5a  main -> main
```

## HEAD och status

```
HEAD main: d65af5ab81145f4aac7e37e4033ad80f0d4b8da4
origin/main: d65af5ab81145f4aac7e37e4033ad80f0d4b8da4
git status: nothing to commit, working tree clean
```

VPS ej kontrollerad.

SAMLAT

## Forslag

- Ingen vidare atgard behovs; 647/648 inlagda pa main utan deploy.
