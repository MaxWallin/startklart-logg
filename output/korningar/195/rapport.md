# AVSLUTSRAPPORT session 195

## HD — baslinje
Status: OK.

```
$ git switch main && git status && git log -1 --oneline && git rev-parse origin/main
Switched to branch 'main'
On branch main
Your branch is up to date with 'origin/main'.
nothing to commit, working tree clean
cc15d58 docs: uppdatera STATUS.md
cc15d5865a481d349b9ffadad99d3cac0112ab0f

$ python3 scripts/baslinje.py --head cc15d58
BASLINJE OK

$ grep -n 'cat-grid|view-cats|view-eldstad|view-rivning|pilot-info' static/index.html
21:  <div id='view-cats'>
22:    <div id='pilot-info' data-pilotbox='1' ...>
31:    <div class='cat-grid' id='cat-grid'></div>
46:  <div id='view-rivning' class='hidden'>
352:  <div id='view-eldstad' class='hidden'>

$ grep -n 'CATS|buildCats|WIZARDS' static/js/ui.js
65:var CATS = [ ... bygga_nytt, bygga_till, inst (elds), va, riva (riva_byggnad), mark ]
106:var WIZARDS = { 'riva_byggnad': startRivning, 'elds': startEldstad, ... }
115:function buildCats()
```

Nyckelord: BASLINJE. Startsidan byggs i `static/index.html` rad 21-32 (`#view-cats` med `#cat-grid`), fylls av `static/js/ui.js:buildCats` (rad 115) ur `CATS`-arrayen (6 kategorier). Eldstad: Installationer > elds > `WIZARDS['elds']` → `startEldstad()`. Rivning: Riva > riva_byggnad > `WIZARDS['riva_byggnad']` → `startRivning()`. Inga hash/pushState-djuplänkar.

## HE — två huvudkort och blurrade övriga
Status: OK.

```
$ grep -n 'pilot-grid|Tillg|Kommer snart' /tmp/start.html
30:    <div class='section-label'>Tillgängligt i piloten</div>
31:    <div class='pilot-grid' id='pilot-grid'></div>
32:    <div class='section-label' style='margin-top:28px'>Kommer snart</div>
33:    <div class='cat-grid' id='cat-grid' aria-label='Kommer snart'></div>
1234:    <h2>Kommer snart</h2>
```

Nyckelord: Kommer snart. `#pilot-grid` ovanför `#cat-grid` med rubrikerna. `static/js/ui.js` fick `PILOT_CARDS` (eldstad, rivning) + `buildPilotCards()`; båda knappar anropar `startEldstad()` resp. `startRivning()` och ersätter back-knappen med `showCats`. `buildCats()` renderar nu varje CATS-post som `<div class='cat-card cat-card-soon' aria-disabled='true' tabindex='-1'>` med inre `.cat-inner` (ikon+label blurrad 2 px, opacitet 0.55) och sidoetikett `.cat-soon` (ej blurrad). Ingen `onclick`. `static/css/main.css` fick `.pilot-grid/.pilot-card/.pilot-icon/.pilot-label/.pilot-sub` + `.cat-card-soon/.cat-inner/.cat-soon`. Pilotrutan och övrig text oförändrade. Montörsflödet (KUNDFLODE=0) använder samma `#view-cats` — ingen separat startsida. `kundguide_layout.py`, handlingar, POST-data, `data/byggr/*.json` oförändrade. Cache-busting `?v=20261019b`.

## HF — tester och skärmbilder
Status: OK.

```
$ python3 -m pytest tests/test_startsida_195.py -v
tests/test_startsida_195.py::test_tva_huvudkort_eldstad_och_rivning_oppnar_floden PASSED
tests/test_startsida_195.py::test_ovriga_rutor_ar_blurrade_och_inte_natbara PASSED
2 passed in 27.45s

$ python3 scripts/skarmbilder_195.py
/Users/max/StartKlart/output/e2e_195/start_dator.png
/Users/max/StartKlart/output/e2e_195/start_mobil.png

$ python3 scripts/rivning_195_test.py
STEG1 synlig
STEG2 synlig
STEG3 synlig
btn-gen visible: True
ERRS: ['console.error: Failed to load resource: the server responded with a status of 404 (Not Found)']   # favicon.ico, oberoende
```

Nyckelord: start_mobil.png. Nya `tests/test_startsida_195.py` (2 Playwright-test): (a) två aktiva kort i `#pilot-grid` med `data-pilot-id='eldstad'`/`'rivning'` öppnar `#view-eldstad` resp. `#view-rivning`; (b) varje `.cat-card` i `#cat-grid` har `aria-disabled='true'`, `tabindex='-1'`, synlig `.cat-soon`-etikett `Kommer snart` (jämförelse case-insensitiv eftersom CSS har `text-transform:uppercase`), klick ändrar inte vy, inga rutor är nåbara via `tabindex`. Skärmbilder (öppnade med Read):
- `start_dator.png` (1280 bred): header, Pilot-rutan, hero `Välj vad du behöver hjälp med`, rubrik `TILLGÄNGLIGT I PILOTEN`, två stora kort sida vid sida — vänster `Eldstad / Anmälan krävs — kontrollplan + situationsplan`, höger `Rivning / Rivningslov eller rivningsanmälan`; rubrik `KOMMER SNART`, 3-kolumners rutnät med 6 blurrade kort (Bygga nytt, Bygga till eller ändra, Installationer, Vatten & Avlopp, Riva, Mark & Tomt) — varje med `KOMMER SNART`-etikett i övre högra hörnet (etiketten oblurrad).
- `start_mobil.png` (390 bred): samma element men två pilotkorten stackade vertikalt (fullbredd) och det nedre rutnätet i 2 kolumner (3 rader).

Rivningsflödet Täby LAHÄLL 12:9: klick från startsidans Rivning-kort → STEG1 (`#view-rivning` synlig), `rvSearch()` → STEG2 (`#wp2.active`), `selectBuilding()` enablar `#btn-map-next`, `wizStep(3)` → STEG3 (`#wp3.active`) med `renderBedomning()` och `#btn-gen` synlig. Enda konsolfel: `favicon.ico 404` (oberoende av rivningsflödet).

## HG — svit och avslut
Status: OK.

```
$ python3 -m pytest tests/ -q
2283 passed, 1 skipped, 54 warnings in 1207.27s (0:20:07)

$ git log --oneline -3
98e3a1a docs: uppdatera STATUS.md
dd1de5e feat(session195): startsidan visar Eldstad och Rivning, ovriga kommer snart
cc15d58 docs: uppdatera STATUS.md

$ git push origin main
cc15d58..dd1de5e  main -> main
dd1de5e..98e3a1a  main -> main

$ bash scripts/server.sh stop && lsof -nP -iTCP:8000 -sTCP:LISTEN
stoppad
port 8000 fri

$ python3 scripts/spegla_docs.py
Speglat 30 filer till /Users/max/StartKlart/output/docs

$ python3 scripts/granska.py --session 195 --bas cc15d58
SKREV /Users/max/StartKlart/output/granskning/195.md
```

Nyckelord: granska. Hela sviten mot standardserver (port 8000): `2283 passed, 1 skipped, 54 warnings in 1207.27s` (= 2281 + 2 nya). Inga tester ändrade/borttagna/skippade utöver den tidigare 1 skippade. Commit `feat(session195): startsidan visar Eldstad och Rivning, ovriga kommer snart` (dd1de5e) + push. Docs-commit `docs: uppdatera STATUS.md` (98e3a1a) + push. STATUS.md session 195 överst, 190 → arkiv. Senast uppdaterad = session 195. `test_docs_storlek`: 5 passed. Server stoppad, port 8000 fri. VPS: ej kontrollerad (inga serverkommandon).

## Fallna kommandon
Alla tidsstämplar ur `output/granskning/195.md` under FALLNA KOMMANDON (loggar från sessionerna 193/194 ingår via arkivloggar efter `cc15d58`):

- 2026-10-19T07:09:35Z `lsof -nP -iTCP:8000 -sTCP:LISTEN` (exit 1, inga lyssnare — förväntat)
- 2026-10-19T07:41:37Z `python3 scripts/baslinje.py --bas cc15d58` (fel flagga; rättat till `--head`)
- 2026-10-19T07:41:53Z `ls -la scripts/e2e_prod.py scripts/e2e.py` (session 194)
- 2026-10-19T07:42:09Z `grep startklart/web/*.html` (session 194)
- 2026-10-19T07:47:42Z `grep -n OUTPUT_DIR startklart/server.py` (session 194)
- 2026-10-19T07:49:05Z `pytest tests/test_nedladdningslank_194.py` (session 194)
- 2026-10-19T07:49:19Z `pytest tests/test_nedladdningslank_194.py` (session 194)
- 2026-10-19T07:51:22Z `pytest tests/test_granska_194.py` (session 194)
- 2026-10-19T07:51:46Z `pytest tests/` (session 194, 12 failed)
- 2026-10-19T08:12:28Z `pytest tests/test_frontend_eldstad_behavior.py::test_c3_0160_invandig_ledtext_nock` (session 194)
- 2026-10-19T08:36:31Z `lsof -iTCP:8000` (inga lyssnare)
- 2026-10-19T08:46:36Z `python3 scripts/baslinje.py cc15d58` (fel syntax; rättat till `--head cc15d58`)
- 2026-10-19T08:46:47Z `grep ... /static/js/main.js` (filen finns inte; rättat till `/static/js/ui.js`)
- 2026-10-19T08:47:45Z `grep -rln view-cats .../tests/` (inga träffar)
- 2026-10-19T08:47:57Z `grep -l showActions .../tests/*.py` (ingen träff, grep sammanställer exit 1)
- 2026-10-19T08:48:01Z `grep -ln showActions .../tests/*.py` (samma orsak)
- 2026-10-19T08:48:24Z `grep -rn location.hash .../static/js/` (inga träffar — bekräftar att djuplänkar saknas)
- 2026-10-19T08:48:27Z `grep -rn location.hash .../static/` (samma)
- 2026-10-19T08:50:31Z `pytest tests/test_startsida_195.py -v` (en test misslyckades pga case-mismatch på etiketten — rättat till case-insensitiv jämförelse och grönt i nästa körning)
- 2026-10-19T08:54:47Z `python3 scripts/rivning_195_test.py` (btn-map-next disabled; rättat genom att anropa `selectBuilding()` istället för manuell state-mutation, verifierat OK)
- 2026-10-19T09:21:10Z `lsof -nP -iTCP:8000 -sTCP:LISTEN` (inga lyssnare efter server.sh stop — förväntat)

## Förslag

1. `rivning_195`-walkthrough-skriptet (borttaget efter verifiering) kunde bli en Playwright-smoke-test under `tests/test_rivningsflode_smoke.py` som går startsida → Rivning → steg 3 utan nät (behöver mock av `/fastighet/search`).
2. `favicon.ico` saknas och ger 404 i konsolen för varje sida — en 128x128 ikon i `static/favicon.ico` eller `<link rel='icon' href='data:,'>` i `index.html` tystar felet.
3. `WIZARDS`-objektet i `static/js/ui.js:106-112` har kvar sex poster men bara `elds` och `riva_byggnad` är nåbara från startsidan nu; död kod kan rensas senare när fler kategorier aktiveras.

## HEAD lokalt / origin
HEAD lokalt: `98e3a1aefc158beb870ecf0510b9def67f06b985`
origin/main: `98e3a1aefc158beb870ecf0510b9def67f06b985`
VPS: ej kontrollerad (inga serverkommandon enligt specifikationen).
