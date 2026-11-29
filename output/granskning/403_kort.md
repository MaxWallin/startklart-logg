# Kort granskning session 403

## COMMITS
26993fd docs: uppdatera CLAUDE.md och STATUS.md

## FALLNA KOMMANDON
- 2026-11-05T07:47:16Z exit=1 python3 output/e2e_403/skarmdump.py
- 2026-11-05T07:48:13Z exit=1 python3 output/e2e_403/skarmdump.py
- 2026-11-05T07:54:04Z exit=1 lsof -i :8000

## SVITEN
(inga)

## TESTANDRINGAR
- Edit tests/test_fyra_andringar_396.py (HEAD)
  - gammal: assert data['disabled'], data
  - gammal: assert 'check-row-soon' in data['rowClass'], data
  + ny: assert not data['invDisabled'], data
- Edit tests/test_fyra_andringar_396.py (HEAD)
  + ny: assert data['typeofUpdate'] == 'function', data

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## KS — baslinje och kartlaggning
Status: OK
## KT — aterstallning och tester
Status: OK
## KU — bild och avslut
Status: OK

## FORSLAG
1. `scripts/k.sh` taggar `lsof -i :<port>`-utdata som "ingen match" i stallet for "fallet"; exit 1 fran lsof = tom lista, inte fel — det skulle undvika falskt STOPP-brus i granska.
2. Playwright-standardkonfig i egna skript: anvand `wait_until='domcontentloaded'` + explicit `wait_for_selector` i stallet for `networkidle`; `networkidle` timeout:ar stabilt mot vara `/health`-polls. Nytt helper-moduls under `scripts/pw/` skulle minska fallna korningar.
3. Lagg zip-download via `/download/<run_id>`-route i utvecklarlage (lokal server), eller servera OUTPUT_DIR som statisk mount. I dag ger lokala e2e-skript ett HTTP 404 fore manuell `unzip` — forsvarar granskning av innehall.
HEAD lokalt: 26993fd46c25f7ef43b1e01569fdfa94073fb792
origin/main: 26993fd46c25f7ef43b1e01569fdfa94073fb792
VPS: ej kontrollerad.
