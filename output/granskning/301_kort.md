# Kort granskning session 301

## COMMITS
1f1eb7f docs: uppdatera CLAUDE.md och STATUS.md

## FALLNA KOMMANDON
- 2026-10-27T19:08:49Z exit=2 bash scripts/baslinje.py
- 2026-10-27T19:14:24Z exit=1 cat output/e2e_prod_298/kor.sh
- 2026-10-27T19:14:46Z exit=1 python3 -m scripts.chrome_preflight
- 2026-10-27T19:19:06Z exit=1 python3 -c $'\nfrom playwright.sync_api import sync_playwright\nwith sync_playwright() as pw:\n    br = pw.chromium.laun
- 2026-10-27T20:04:16Z exit=1 python3 -m scripts.chrome_preflight
- 2026-10-27T20:13:26Z exit=1 python3 -m scripts.chrome_preflight
- 2026-10-27T20:24:03Z exit=1 python3 output/e2e_prod_301/extra/kor_extra.py
- 2026-10-27T20:43:24Z exit=1 python3 -m pytest tests/test_docs_storlek.py -q
- 2026-10-27T20:45:18Z exit=1 python3 -m pytest tests/test_docs_storlek.py -q
- 2026-10-27T20:56:35Z exit=1 cat /tmp/docs_git.txt
- 2026-10-27T20:57:03Z exit=1 lsof -i :8000

## SVITEN
- 2026-10-27T20:02:24Z  2772 passed, 5 skipped, 57 warnings in 2471.47s (0:41:11)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## XJ — forkontroll och e2e fore deploy
## XK — deploy
## XL — kontroll efter deploy
## XM — dokumenten
## XN — avslut

## FORSLAG
1. Chrome-utslaget (pre-flight timade ut i ~45 min, atervande sedan) kostade e2e fore deploy. Overvag att lagga en snabb `requests`-baserad fallback till kor.py sa e2e_prod_301/fore/ fylls aven nar Chrome ar nere (bara steg 1 — HTML+API-svar — inte skarmbilder) sa fore/efter alltid gar att jamfora.
2. 0115/0117 har nu fallit pa `.doc-item` i tre deploy-sessioner (287b, 298, 301). Varden kan vara en knapp-selektor i de kommunerna; lagg till en diagnos-skarmbild + full DOM-dump till `output/e2e_prod_<NNN>/<kod>/fail.html` vid timeout sa rotorsaken syns utan att satta ett tomt test.
3. kontrollera_integritet.py FEL ("48 rader har rokror_diameter_mm med flagga endast_ytterdiameter: i40/Connect 596/Connect 556/i400/Connect 510") har inget med 301 att gora men fortjanar en egen session — flaggan satts fel for ett kant monster.
