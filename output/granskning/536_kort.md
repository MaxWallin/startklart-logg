# Kort granskning session 536

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-11-14T17:21:45Z exit=1 python3 scripts/kontrollera_integritet.py

## SVITEN
- 2026-11-14T17:09:48Z  9 skipped (hel svit)
- 2026-11-14T17:18:23Z  9 skipped (hel svit)
- 2026-11-14T17:18:27Z  9 skipped (hel svit)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AEZ — förkontroll — STOPP (23 failed i sviten, 23 failed vid omkörning per STOPP-regel 4)
OK — 11 'granskad'-rader (en per session).
## AFA — deploy — EJ KÖRD (STOPP i AEZ)
## AFB — kontroll efter deploy — EJ KÖRD (STOPP i AEZ)
## AFC — dokumenten — EJ KÖRD (STOPP i AEZ)
## AFD — avslut
AVVIKELSE: samma FEL/VARNING som i tidigare sessioner (kandidat-rader PERMETER SMOOTH AIR; parser-tappat format NVI 3000); inte nya rester.

## FORSLAG
- De 23 fallna testerna i Fas A rör innervägg-labelsystemet (etikett/pil/avstånd) på main. Noteras att 528b/532/534 rört just innerväggsvisning (sidnamn 'sett framifrån', nya avstånd '0,60 m'). Felet "AssertionError: 'höger 61 cm' in 'Yttervägg inom 1 m: vänster 61 cm'" i test_rad_som_pil_367 tyder på att vänster/höger-bytet i 532 inte uppdaterat dessa äldre tester.
- Felet i test_pil_innervagg_369 ("`['< 1 m', '< 1 m']` vs `['< 1 m', '< 1 m', '< 1 m', '< 1 m']`") visar att PDF nu har fler '< 1 m'-etiketter än UI; troligen biverkan av 537 (namnruta/extra text i PDF) eller 531 (etikettval).
- Felet i test_innervagg_server_356 ("'Innervägg inom 1 m' in text") visar att PDF-strängen numera börjar med "Innervägg < 1 m" i stället för "Innervägg inom 1 m" (ändrad text 528/532).
- Felet i test_ingen_fraga_vid_yttervagg_332 ("12.799... < 1e-06") visar att `tre_avstand_m` nu returnerar hela rummets längd i stället för 0 vid ytterväggen — möjlig regression från 528/534 (placering_zoner.py).
- Rekommendation: ny session 539 för att anpassa dessa 8 testfiler till Max B-beteckningarna och Max B-texterna (exakt som 534 gjorde för 3 filer) innan ny deploy-session 536b. Deploy 536 pausas tills alla 8 går gröna i sviten.
