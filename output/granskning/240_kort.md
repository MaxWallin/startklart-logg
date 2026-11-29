# Kort granskning session 240

## COMMITS
43ce155 docs: uppdatera CLAUDE.md och STATUS.md

## FALLNA KOMMANDON
- 2026-10-21T17:11:29Z exit=1 python3 scripts/tid_240.py fore
- 2026-10-21T17:12:20Z exit=1 python3 scripts/tid_240.py fore
- 2026-10-21T17:13:11Z exit=1 python3 -c $'\nfrom playwright.sync_api import sync_playwright\nwith sync_playwright() as pw:\n    br = pw.chromium.laun
- 2026-10-21T17:13:53Z exit=1 python3 -c $'\nfrom playwright.sync_api import sync_playwright\nwith sync_playwright() as pw:\n    br = pw.chromium.laun
- 2026-10-21T17:36:32Z exit=1 python3 scripts/extra_240.py
- 2026-10-21T17:37:18Z exit=1 python3 -c $'\nwith open(\'output/e2e_prod_240/0160/steg2.png.html\', \'r\') as f: pass\n'
- 2026-10-21T17:37:24Z exit=1 python3 -c $'\nimport requests\nr = requests.get(\'https://startklart.ai/api/produkter/brands\')\nd = r.json()\nfor b in
- 2026-10-21T17:37:31Z exit=1 python3 -c $'\nimport requests, json\nr = requests.get(\'https://startklart.ai/api/produkter/brands\')\nprint(json.dumps
- 2026-10-21T17:38:12Z exit=1 python3 scripts/extra_240.py
- 2026-10-21T17:41:04Z exit=1 python3 scripts/extra_240.py --skip-rokror
- 2026-10-21T17:45:05Z exit=1 python3 scripts/tid_240.py efter
- 2026-10-21T17:56:26Z exit=1 python3 scripts/kontrollera_integritet.py

## SVITEN
- 2026-10-21T17:05:45Z  2495 passed, 1 skipped, 59 warnings in 1903.75s (0:31:43)
- 2026-10-21T17:05:49Z  2495 passed, 1 skipped, 59 warnings in 1903.75s (0:31:43)
- 2026-10-21T17:05:53Z  2495 passed, 1 skipped, 59 warnings in 1903.75s (0:31:43)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## NY — förkontroll
Status: OK
## NZ — deploy
Status: OK
## OA — kontroll i fem kommuner
Status: OK
## OB — montörsflödet stängt
Status: OK
## OC — dokumenten
Status: OK
## OD — avslut
Status: OK

## FORSLAG
1. Datafelet 48 rader med `endast_ytterdiameter`-flagga (kontrollera_integritet.py) bör utredas — produktregistret för eldstad kräver innerdiameter, inte ytterdiameter. Risk: `rokror_diameter_mm` kan ge fel röromslutning i handlingarna. Nytta: korrekta rök­rörsdimensioner för Jøtul-serierna som fick inlast i session 234.
2. `config.py:KOMMUNNAMN` mappar `0163` → `Österåker` men frontendens `kommuner.js` använder `0117` → `Österåker`. `materialinventering.py` visar `Kommun: Ej angivet` för Österåker-rivningar. Risk: fel kommun-visning i handlingar. Nytta: synka datakällorna till en.
3. Playwright chrome på utv.datorn behöver konsekvent `wait_until='domcontentloaded'` + viewport-storlek — jag förlorade ~30 min på att felsöka `wait_until='load'`-timeout. Risk: nästa deploy-session möter samma hinder. Nytta: lägg till pytest conftest-liknande hjälpare i e2e-skripten (sync med session 233s fix) eller en wrapper runt page.goto som default.
