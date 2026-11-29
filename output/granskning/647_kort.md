# Kort granskning session 647

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-11-26T19:09:54Z exit=1 python3 -m pytest tests/test_vald_byggnad_647.py tests/test_visa_hamtade_470.py tests/test_byggval_272.py tests/test_cac

## SVITEN
- 2026-11-26T19:34:57Z  10 skipped (hel svit)
- 2026-11-26T19:39:04Z  10 skipped (hel svit)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
- Write tests/test_vald_byggnad_647.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BBK — andring
Status: OK
## BBL — tester
Status: STOPP (pre-existing tester faller for att de kraver borttagna raderna)
## BBM — avslut
Status: STOPP (BBL foll pa befintliga tester; ingen commit, ingen push)

## FORSLAG
- test_visa_hamtade_470.py (session 470) och test_fastighetstyp_tilluft_469.py (session 469) specar den gamla designen med Fastighetstyp-, Narmaste-bostad- och Lantmateriet-raderna i rutan Vald byggnad. Om 647 ska in i produktion behover Max besluta: antingen tar vi bort/stroker de befintliga testerna (och bekraftar att rad-designen de faste ar overgiven), eller sa jamkar vi 647 (t.ex. halla kvar raderna i kundflodet och bara andra BYA-hjalptexten).
- Nar beslut finns kan en uppfoljningssession committa 647 pa main. Just nu ligger andringarna okommitterade.
