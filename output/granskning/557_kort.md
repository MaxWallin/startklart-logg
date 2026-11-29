# Kort granskning session 557

## COMMITS
ecd67ee Natt: example.com i mejl_demo_541 (557)

## FALLNA KOMMANDON
- 2026-11-18T00:00:27Z exit=127 python -m py_compile scripts/mejl_demo_541.py
- 2026-11-18T00:00:57Z exit=1 ps -E
- 2026-11-18T00:00:59Z exit=1 ps -E
- 2026-11-18T00:28:55Z exit=2 python3 scripts/granska.py

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AII - gren (natt/2026-11-18)
Status: OK
## AIJ - testadress i demoskriptet (mejl_demo_541)
Status: OK
## AIK - kartlaggning instabila Playwright-tester
Status: OK
## AIL - avslut (granska)
Status: OK

## FORSLAG
- Natten visade inga fall i isolation: instabiliteten ar troligen svitberoende (globalt tillstand, parallellitet, CPU-tryck). Prioriterade atgardsforslag staar i output/kartlaggning_557/resultat.md (seriell markering, hojd Playwright-timeout for just dessa 4 filer, CPU-isolering i CI). Inga av forslagen kraver testandring utan Maxs godkannande.
- Overvag att installera pytest-randomly i dev/CI saa nattens matning kan koras med fast seed och reproduceras.
- Produktionskodens ovriga example.se-forekomster: `grep example.se startklart/` gav inga traffar. Tests/-filerna rors inte, enligt specen.
