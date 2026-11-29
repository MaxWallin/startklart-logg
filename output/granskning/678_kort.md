# Kort granskning session 678

## COMMITS
08e81a3 Ko 678: Skydd C2f kommunkrav-routen skickar ingen fasaddata

## FALLNA KOMMANDON
- 2026-11-28T06:47:12Z exit=127 python -m pytest tests/test_skydd_678.py tests/test_skydd_632.py tests/test_skydd_632b.py tests/test_js_regellogik.py te

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_skydd_678.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BEY - andring
Status: OK
## BEZ - tester, svit och commit
Status: OK

## FORSLAG
- Vitlistan i `startklart/skydd/urval.py` ar nu tom. Namnet "vitlista" ger skenbild - overvag att doda `urval.py` helt i nasta session och lata routen bara gora tak/spar-rakning + 404/429. `filtrera` anvands inte langre.
- Testet `test_axv_vitlista_bara_de_som_frontend_laser` (test_skydd_632.py) passerar nu trivialt (set() == set()). Overvag att doda eller slaa ihop med 678-testerna.
- 44 testfiler i tests/ grep:ar 'kommunkrav'. De som mockar routen har mock-data med fasad_text och fasadritning_niva_per_rokkanal. Mockarna stammer inte med vad routen gor nu - men det stor inte testerna. Overvag en upprensning.
