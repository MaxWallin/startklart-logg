# Kort granskning session 396

## COMMITS
96eda7f docs: uppdatera CLAUDE.md och STATUS.md

## FALLNA KOMMANDON
- 2026-11-04T17:47:12Z exit=1 ls data/byggr/
- 2026-11-04T17:47:13Z exit=1 ls data/byggr/0160\*
- 2026-11-04T17:47:22Z exit=1 ls output/e2e_396/
- 2026-11-04T17:48:00Z exit=1 python3 output/e2e_396/generera_sovrum.py
- 2026-11-04T17:48:07Z exit=1 python3 output/e2e_396/generera_sovrum.py
- 2026-11-04T17:48:12Z exit=2 grep -rn produkt_id\\\|verifierad startklart/data/produktregister.py startklart/routes/produkter.py
- 2026-11-04T17:48:14Z exit=1 python3 -c import urllib.request\,json\; r=urllib.request.urlopen\(\'http://localhost:8000/api/produkter\?typ=braskamin\
- 2026-11-04T17:48:20Z exit=1 python3 -c import urllib.request\,json\; r=urllib.request.urlopen\(\'http://localhost:8000/api/eldstad/varumarken\'\,tim
- 2026-11-04T17:48:39Z exit=1 python3 output/e2e_396/generera_sovrum.py
- 2026-11-04T17:48:46Z exit=1 python3 output/e2e_396/generera_sovrum.py
- 2026-11-04T17:49:18Z exit=1 python3 output/e2e_396/generera_sovrum.py
- 2026-11-04T17:51:47Z exit=1 python3 output/e2e_396/bilder.py
- 2026-11-04T17:52:38Z exit=1 python3 output/e2e_396/bilder.py
- 2026-11-04T17:53:46Z exit=1 python3 output/e2e_396/bilder.py
- 2026-11-04T17:54:42Z exit=1 python3 -c $'\nfrom playwright.sync_api import sync_playwright\nwith sync_playwright() as pw:\n  br = pw.chromium.launch
- 2026-11-04T17:55:34Z exit=1 python3 -c $'\nfrom playwright.sync_api import sync_playwright\nwith sync_playwright() as pw:\n  br = pw.chromium.launch
- 2026-11-04T17:59:43Z exit=1 lsof -i :8000
- 2026-11-04T18:03:22Z exit=1 lsof -i :8000
- 2026-11-04T18:07:55Z exit=2 grep -c - 2026-11-04T17:47:12Z  exit=1 logs/k.log
- 2026-11-04T18:07:56Z exit=2 grep -c - 2026-11-04T18:03:22Z  exit=1 logs/k.log

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_fyra_andringar_396.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## JR — baslinje och startsidan
Status: OK
## JS — rokkanal
Status: OK
## JT — rumslistorna
Status: OK
## JU — tester
Status: OK
## JV — bilder och avslut
Status: OK

## FORSLAG
1. En gemensam playwright-fixture (conftest.py) med `route('**/unpkg.com/**', abort)` och `wait_until='domcontentloaded'` skulle gora bildtagnings- och frontend-skript robusta mot att leaflet.js blockeras av playwrights allowedOrigins. Nytta: snabbare och tystare bilder, minskad risk for 30 s-timeouts. Risk: behover rakna om timeouts i befintliga tester som forlitar sig pa networkidle.
2. Lagga till `hjalpscript_e2e_eldstad.py` med en minimal genereringshjalpare som vet om obligatoriska form-falt (tillverkare/modell/produkt_id, rokror_diameter_mm, atgard) — dagens `scripts/e2e_prod.py` kraver webbflode. Nytta: snabbare roktest av routen efter UI-andringar; risk: en till kalla for sanning som kan ga ur synk med routen.
3. En CLAUDE.md-not om ko-prompter som ska andra default-varden i `scripts/e2e_prod.py` — dessa ar skarpa-korningens riktlinjer och defaulterna kan patverka framtida skarpa test (ex. default `--rokkanal befintlig` doljer `invandig`-vagen helt).
