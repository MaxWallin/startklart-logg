# Kort granskning session 491

## COMMITS
888befc docs: uppdatera CLAUDE.md och STATUS.md

## FALLNA KOMMANDON
- 2026-11-11T09:52:36Z exit=141 git log --oneline --all
- 2026-11-11T09:52:54Z exit=128 git rev-parse --short HEAD origin/main
- 2026-11-11T10:23:46Z exit=2 grep -n NEON_DATABASE_URL /Users/max/StartKlart/startklart/config.py
- 2026-11-11T10:24:33Z exit=1 python3 /Users/max/StartKlart/output/e2e_prod_491/select_neon.py
- 2026-11-11T10:26:13Z exit=1 python3 /Users/max/StartKlart/output/e2e_prod_491/xs.py

## SVITEN
- 2026-11-11T10:18:52Z  9 skipped (hel svit)
- 2026-11-11T10:18:57Z  9 skipped (hel svit)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## XQ — förkontroll
Status: **AVVIKELSE** (1 failed i fas A, grön vid omkörning; alla andra trösklar OK).
## XR — deploy
Status: **OK**.
## XS — kontroll efter deploy
Status: **OK**.
## XT — dokumenten
Status: **OK**.
## XU — avslut
Status: **OK**.

## FORSLAG
- Testet `tests/test_etiketter_overlapp_362.py::test_iphone_inzoomat_vast_visar_innervagg` ar kant instabilt under parallell svit (xdist, gw2 darwin). Varde att se over om det ska flyttas till svit_kundflode.txt (seriellt i fas B) eller markeras som re-run-tolerant for att undvika falska SVIT STOPP. Reproducerade sig INTE i seriell omkorning — sannolikt race med nagon annan test mot /eld-innerv-label-geometri.
- Session 492 (Playwright-smoke i produktion) borjar efter omstart av Macen enligt 2026-11-11 07:20-overenskommelsen.
- 3 kvarvarande FEL i `kontrollera_integritet.py` (fran 490b/490c) var ratt sparade som backlog: NVI 3000 T450/Combi saknar `rokror_diameter_mm`, Smooth AIR `kandidat borde vara verifierad` (omvardera_status --apply far inte koras), NVI DoP-nr-format. Inget akut.
