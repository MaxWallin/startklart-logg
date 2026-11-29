# Kort granskning session 266

## COMMITS
b9a34e3 feat(session266): rivningens situationsplan som PDF (samma layout som eldstadens) + PNG filtreras ur eldstads response-files

## FALLNA KOMMANDON
- 2026-10-24T18:40:31Z exit=1 python3 scripts/verifiera_gra_268.py
- 2026-10-24T18:40:35Z exit=1 python3 -c import sys\; sys.path.insert\(0\, \'.\'\)\; exec\(open\(\'scripts/verifiera_gra_268.py\'\).read\(\)\)
- 2026-10-24T18:40:40Z exit=1 env PYTHONPATH=/Users/max/StartKlart python3 scripts/verifiera_gra_268.py
- 2026-10-24T19:23:23Z exit=1 lsof -i :8000

## SVITEN
- 2026-10-24T19:19:09Z  2624 passed, 5 skipped, 59 warnings in 1779.70s (0:29:39)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## RZ — baslinje
## SA — bara PDF
## SP — rivningens situationsplan som eldstadens
## SB — avslut

## FORSLAG
1. `scripts/verifiera_gra_268.py` bor uppdateras: (a) satta `sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))` for att inte krava `PYTHONPATH`, (b) hantera `.pdf`-utdata fran rivningens situationsplan via `_pdf_till_png` i stallet for `shutil.copy`. Nytta: scriptet gar att kora direkt; risk: ingen (verktyg).
2. En hook som varnar nar `nedladdningslankar`/`rel`-fallt i e-tjansters response innehaller `.png`-filer skulle fanga regressioner mot regeln "Kunden far alltid PDF" (CLAUDE.md). Nytta: snabb feedback om nagon lagger till ny PNG customer-facing; risk: ingen (test).
3. `scripts/verifiera_gra_268.py` saknar bevis for 0117 (lov) som specen ber om zip-listor for. En utokning till alla fyra pilotkommuners rivningsflode skulle ge full tackning. Nytta: bevis for alla pilotkommuner; risk: ingen (verktyg).
