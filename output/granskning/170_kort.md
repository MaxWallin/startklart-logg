# Kort granskning session 170

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-10-17T07:44:55Z exit=1 ls scripts/e2e_167.py scripts/e2e_166.py scripts/e2e_168.py
- 2026-10-17T07:45:11Z exit=2 grep -n bygg-grid\\\|BG\\\|fastighetstyp\\\|fastigh-typ static/eldstad.html static/css/main.css static/js/eldstad.js
- 2026-10-17T07:48:50Z exit=1 grep -n fasad-steg-aktiv static/js/eldstad.js static/index.html
- 2026-10-17T07:53:48Z exit=1 ls tests/test_takform\* tests/test_fasad_api134.py tests/test_fasad_bild_pdf.py tests/test_fasad_forhandsvisning.py test
- 2026-10-17T07:53:51Z exit=2 grep -ln sync_playwright\\\|playwright.sync tests/
- 2026-10-17T08:13:26Z exit=1 lsof -i :8000
- 2026-10-17T08:13:53Z exit=1 lsof -i :8000

## SVITEN
- 2026-10-17T07:18:09Z  2135 passed, 77 skipped, 54 warnings in 160.04s (0:02:40)
- 2026-10-17T07:34:29Z  2211 passed, 1 skipped, 54 warnings in 847.34s (0:14:07)
- 2026-10-17T07:44:33Z  2211 passed, 1 skipped, 54 warnings in 847.34s (0:14:07)
- 2026-10-17T07:55:44Z  2215 passed, 1 skipped, 54 warnings in 885.87s (0:14:45)
- 2026-10-17T08:10:40Z  2215 passed, 1 skipped, 54 warnings in 885.87s (0:14:45)

## TESTANDRINGAR
- Write tests/test_takform_mobil.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
(inga)

## FORSLAG
1. **Fler viewports i e2e_170**: komplettera med 320 px (iPhone SE) och 414 px (iPhone Max) för att täcka bredare mobilutbud. Nytta: fånga fler layoutproblem; risk: liten.
2. **Visuell regressionstest för kortgrid**: lägg en snapshot-check (hashad PNG) av fasadsteget i 375/1280 i `tests/`. Nytta: fånga oavsiktliga CSS-regressioner på kortgridden; risk: snapshot-tester kräver förnyelse vid medvetna layoutändringar.
3. **Audit av andra kortgrider i mobilt läge**: `.bygg-grid` och `.ruta-grid` har egna media-queries vid 420 px — kontrollera om 375 px faller mellan stolarna för någon komponent. Nytta: hitta fler mobil-layoutproblem; risk: liten.
