# Kort granskning session 282

## COMMITS
5cf1443 feat(session282): forifyll 150 mm for 48 Contura med klartext + Justera

## FALLNA KOMMANDON
- 2026-10-26T06:29:40Z exit=2 grep -rn flaggor scripts/skorda_anvisningar.py scripts/importera_anvisningar.py
- 2026-10-26T06:31:04Z exit=1 python3 -c $'\nimport os\nos.environ[\'PGCONNECT_TIMEOUT\']=\'10\'\nfrom startklart.db import query\nrows = query("SELEC
- 2026-10-26T06:36:21Z exit=2 grep -rn \'rokror\'\\\|rokror.\*mm\\\|rokr\\\\u00f6r data/byggr/0162.json
- 2026-10-26T06:36:24Z exit=1 ls data/byggr/
- 2026-10-26T06:47:26Z exit=1 python3 -m pytest tests/test_rokror_forifyllning_211.py tests/test_stosledtext_219.py tests/test_max_justeringar_273.py 
- 2026-10-26T06:50:23Z exit=1 python3 -m pytest tests/test_frontend_eldstad_behavior.py::test_c3_0160_invandig_ledtext_nock tests/test_rokror_forifyll
- 2026-10-26T06:54:01Z exit=1 python3 -c $'\nfrom playwright.sync_api import sync_playwright\nimport os, json\n\ndef jr(route, body):\n    route.fulfi
- 2026-10-26T06:54:51Z exit=1 python3 scripts/chrome_preflight.py
- 2026-10-26T07:40:18Z exit=1 lsof -i :8000
- 2026-10-26T07:45:18Z exit=1 lsof -i :8000

## SVITEN
- 2026-10-26T07:30:03Z  2666 passed, 5 skipped, 57 warnings in 1931.25s (0:32:11)
- 2026-10-26T07:40:08Z  2666 passed, 5 skipped, 57 warnings in 1931.25s (0:32:11)
- 2026-10-26T08:33:07Z  2666 passed, 5 skipped, 57 warnings in 1921.42s (0:32:01)
- 2026-10-26T08:42:17Z  2666 passed, 5 skipped, 57 warnings in 1921.42s (0:32:01)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
- Write tests/test_rokror_stos150_282.py (ny)
- Edit tests/test_rokror_forifyllning_211.py (HEAD)
  - gammal: assert txt == 'R\u00f6kr\u00f6rsdiameter 150 mm (enligt installationsanvisningen)', txt
  + ny: assert txt == 'R\u00f6kr\u00f6rsdiameter 150 mm (anslutningsstos 150 mm utv\u00e4ndigt enligt tillve
- Edit tests/test_stosledtext_219.py (HEAD)
  - gammal: assert txt == 'R\u00f6kr\u00f6rsdiameter 150 mm (enligt installationsanvisningen)', txt
  + ny: assert txt == 'R\u00f6kr\u00f6rsdiameter 150 mm (anslutningsstos 150 mm utv\u00e4ndigt enligt tillve

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## UN - baslinje
Status: OK. Nyckelord: BASLINJE.
## UO - forifyllning och klartext
Status: OK. Nyckelord: stos.
## UP - tester och kontroll
Status: AVVIKELSE. Nyckelord: rokror.
## UQ - avslut
Status: OK. Nyckelord: granska.

## FORSLAG
- Lagga till `rokror`-nyckel i `startklart/data/byggr/0162.json:etjanst_falt` sa att forifyllt 150 mm hamnar i e-tjanst-underlaget/kundguiden. Nytta: handlingarna visar da vad kunden fyller i; risk: andringar i data/byggr kraver separat spec och Max OK (foll utanfor sessionens tillatna andringar).
- Lagga ett staende frontend-test som verifierar `rokror_endast_ytterdiameter`-flaggan speglas till DOM for alla 48 Contura. Nytta: upptacker om admin-godkannande maskar flaggan; risk: pass-liknande JSON-test kraver DB-fixtur som fryser 48 rader.
- Overvag att dolja Justera-knappen i KUNDFLODE=1 om stod for andrat varde inte onskas i kundflodet (idag ar bada flodena identiska enligt spec). Nytta: enklare kundflod; risk: forandring av UX kraver Max OK.
