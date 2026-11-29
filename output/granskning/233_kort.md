# Kort granskning session 233

## COMMITS
cad9730 feat(session233): rattning av systematiska testfel - networkidle -> domcontentloaded, unpkg/osm aborted

## FALLNA KOMMANDON
- 2026-10-21T06:52:28Z exit=2 python3 scripts/baslinje.py
- 2026-10-21T03:42:24Z exit=1 python3 -c import time\; time.sleep\(300\)
- 2026-10-21T03:47:50Z exit=1 lsof -ti:8000
- 2026-10-21T03:48:51Z exit=1 lsof -ti:8000
- 2026-10-21T07:07:02Z exit=1 wc -c static/index.html static/js/rivning.js static/js/wizard.js
- 2026-10-21T08:45:19Z exit=1 lsof -ti:8000
- 2026-10-21T08:50:48Z exit=1 bash -c git switch main 2\>\&1\; git pull --ff-only 2\>\&1\; git rev-parse HEAD\; git rev-parse origin/main\; ls output/

## SVITEN
- 2026-10-21T08:51:12Z  2452 passed, 1 skipped, 54 warnings in 1923.66s (0:32:03)
- 2026-10-21T08:51:46Z  2452 passed, 1 skipped, 54 warnings in 1923.66s (0:32:03)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## MW — baslinje
Status: OK. Nyckelord: BASLINJE.
## MX — hitta orsaken
Status: OK. Nyckelord: bisect.
## MY — rättning
Status: OK. Nyckelord: rättning.
## MZ — avslut
Status: OK. Nyckelord: granska.

## FORSLAG
1. **Dra ur `networkidle` ur alla Playwright-tester** (ersätt till `domcontentloaded` + explicit `wait_for_selector`/`wait_for_function`): gör tester läsbara utan conftest-patch; risk: engångsarbete.
2. **Flytta `<script src='.../leaflet.js'>` till bottom + `defer`** i `static/index.html` så första sidvy inte blockeras av CDN: snabbare första laddning för kunden; risk: ingen (`L.*` används bara efter interaktion på karta-steget).
3. **Lägg `/favicon.ico` i `static/`**: tar bort 404 i serverlogg och tjat i Playwright-konsol; enkel kosmetik.
