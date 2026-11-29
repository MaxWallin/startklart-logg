# Kort granskning session 203

## COMMITS
bfbc54b docs: uppdatera CLAUDE.md och STATUS.md

## FALLNA KOMMANDON
- 2026-10-19T14:36:28Z exit=1 bash -c for k in 0115 0117 0160 0162 0188\; do echo === \$k ===\; pdftotext output/e2e_prod_203/\$k/kundguide.pdf output
- 2026-10-19T14:39:34Z exit=1 python3 scripts/e2e_203_kakelugn.py
- 2026-10-19T14:42:35Z exit=1 python3 scripts/e2e_203_kakelugn.py
- 2026-10-19T14:43:42Z exit=1 python3 scripts/e2e_203_kakelugn.py
- 2026-10-19T14:46:19Z exit=1 python3 scripts/e2e_203_kakelugn.py
- 2026-10-19T14:51:13Z exit=1 python3 -c $'\nimport pdf2image\nimgs = pdf2image.convert_from_path(\'output/e2e_prod_203/0160/fasadritning.pdf\', dpi=1
- 2026-10-19T14:51:19Z exit=1 which pdftoppm mutool magick convert

## SVITEN
- 2026-10-19T14:07:15Z  2300 passed, 1 skipped, 54 warnings in 1225.60s (0:20:25)
- 2026-10-19T14:27:51Z  2300 passed, 1 skipped, 54 warnings in 1225.60s (0:20:25)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## II — förkontroll
Status: OK. Nyckelord: passed.
## IJ — deploy
Status: OK. Nyckelord: migrations.
## IK — kontroll i fem kommuner
Status: OK. Nyckelord: e2e_prod_203.
## IL — montörsflödet stängt
Status: OK. Nyckelord: 404.
## IM — dokumenten
Status: OK. Nyckelord: COMMITS.
## IN — avslut
Status: OK. Nyckelord: granska.

## FORSLAG
1. Automatisera fasad-förhandsvisningen för kakelugnar så e2e_203_kakelugn.py kan köras hela vägen i produktion. Nyttan: fullständig regressions­kontroll av den nya EN 15250-regeln inkl. resultsida och kundguide. Risken: fler beroenden i e2e-skripten.
2. Byt ut --vagghojd/--taklutning/--skorsten-over-nock mot ett `--standardvarden` i e2e_prod.py så steg4-bilden visar "(standard)" i stället för "(justerat)" när inga anpassningar är avsedda. Nyttan: speglar faktisk kundupplevelse i rapporten. Risken: ändrar skarp e2e.
3. Lägg till `pypdf`-rendering av bilaga-PDF:er som fasttest (output/e2e_prod_<NNN>/<kod>/fasadritning.png) i e2e_prod.py så granskaren slipper manuell PyMuPDF-körning. Nyttan: ett steg mindre per deploy. Risken: ökar skarp e2e med PDF-rendering.
