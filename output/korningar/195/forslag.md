`rivning_195`-walkthrough-skriptet (borttaget efter verifiering) kunde bli en Playwright-smoke-test under `tests/test_rivningsflode_smoke.py` som går startsida → Rivning → steg 3 utan nät (behöver mock av `/fastighet/search`).
`favicon.ico` saknas och ger 404 i konsolen för varje sida — en 128x128 ikon i `static/favicon.ico` eller `<link rel='icon' href='data:,'>` i `index.html` tystar felet.
`WIZARDS`-objektet i `static/js/ui.js:106-112` har kvar sex poster men bara `elds` och `riva_byggnad` är nåbara från startsidan nu; död kod kan rensas senare när fler kategorier aktiveras.
