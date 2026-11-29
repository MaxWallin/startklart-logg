`scripts/k.sh` taggar `lsof -i :<port>`-utdata som "ingen match" i stallet for "fallet"; exit 1 fran lsof = tom lista, inte fel — det skulle undvika falskt STOPP-brus i granska.
Playwright-standardkonfig i egna skript: anvand `wait_until='domcontentloaded'` + explicit `wait_for_selector` i stallet for `networkidle`; `networkidle` timeout:ar stabilt mot vara `/health`-polls. Nytt helper-moduls under `scripts/pw/` skulle minska fallna korningar.
Lagg zip-download via `/download/<run_id>`-route i utvecklarlage (lokal server), eller servera OUTPUT_DIR som statisk mount. I dag ger lokala e2e-skript ett HTTP 404 fore manuell `unzip` — forsvarar granskning av innehall.
HEAD lokalt: 26993fd46c25f7ef43b1e01569fdfa94073fb792
origin/main: 26993fd46c25f7ef43b1e01569fdfa94073fb792
VPS: ej kontrollerad.
