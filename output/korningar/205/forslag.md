Flytta polygoncentroid-placeringen fran `scripts/e2e_205.py` till en delad helper i `scripts/e2e_hjalp.py` sa att `scripts/e2e_prod.py` och framtida e2e-skript inte itererar fram till samma bug.
`scripts/e2e_203_kakelugn.py` (ospårad) kan ersattas av eller importera placeringshjalpare fran `scripts/e2e_205.py` sa att nasta deploy-kontroll inte lider av samma felplacering.
Lagg till en lokalt-korande Playwright-test `tests/test_kakelugn_e2e_205.py` som gar hela vagen fran steg 1 till zip-nedladdning med `KUNDFLODE=1` (idag taktar `tests/test_e2e_prod_194.py` bara skript-logiken via mock Page).
HEAD lokalt: `02075b534ef7db618ed8dec06284a8908315ece1`
origin/main: `02075b534ef7db618ed8dec06284a8908315ece1`
VPS: ej kontrollerad (inga serverkommandon).
