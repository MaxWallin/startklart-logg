# AVSLUTSRAPPORT — Session 238

Rivningsflödet: rättning av kartsteget (delad ortofotofil, dubbla
zoomknappar, flygbilden täcker inte kartan). Ingen deploy.

## NQ — baslinje

Nyckelord: BASLINJE. Status: OK.

```
$ git switch main && git pull --ff-only
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.

$ git log -1 --format='%H %s'
109c82682b49fd65705900a7d5be78a92bf6668d feat(session237): nytt steg Material i byggnaden fyller Materialinventeringen i rivningsflodet

$ git rev-parse origin/main
109c82682b49fd65705900a7d5be78a92bf6668d

$ python3 scripts/baslinje.py --head 109c82682b49fd65705900a7d5be78a92bf6668d
BASLINJE OK

$ grep -n '/ortofoto' startklart/routes/fastighet.py
117:@router.get('/ortofoto')
118:def get_ortofoto(kommun_kod: str, trakt: str, block: str, enhet: str):
130:        out_path = os.path.join(OUTPUT_DIR, '_ortofoto.png')
135:        'image': '/files/_ortofoto.png'

$ grep -n 'zoomControl\|L.control.zoom\|imageOverlay' static/js/map.js
15:  rvMap = L.map('rv-map', { zoomControl: true }).setView([59.33, 18.07], 15);
16:  L.control.zoom({ position: 'topright' }).addTo(rvMap);
100:  kbMap = L.map('kb-map', { zoomControl: true }).setView(...)
101:  L.control.zoom({ position: 'topright' }).addTo(kbMap);
152:      L.imageOverlay(d.image + '?t=' + Date.now(), d.bounds, {
```

- Delad fil: `startklart/routes/fastighet.py:130` skrev samma `_ortofoto.png` oavsett fastighet. Enda writer. Eldstad/attefall/solceller/rivning använder `fetch_ortofoto` serverside till PDF men skriver aldrig till delad fil (varje körning har egen `proj_dir`).
- Enda frontend-anroparen av `/ortofoto`: `static/js/map.js:148 _rvHamtaOrtofoto` (rad 17: anropas från `initMap`).
- Dubbla zoomknappar: `map.js:15` `zoomControl: true` lämnar default-kontrollen uppe till vänster + `map.js:16` lägger till en till uppe till höger.
- Flygbilden täcker inte: `_rvHamtaOrtofoto` saknar `setView`/`setMaxBounds`/`setMinZoom` efter `L.imageOverlay`.

## NR — rättning

Nyckelord: zoom. Status: OK.

```
$ python3 -m pytest tests/test_rivning_karta_238.py tests/test_rivning_karta_236.py -q
...........                                                              [100%]
11 passed in 43.18s

$ grep -n 'zoomControl\|getBoundsZoom\|setMaxBounds\|setMinZoom\|setView' static/js/map.js
15:  rvMap = L.map('rv-map', { zoomControl: false }).setView([59.33, 18.07], 15);
156:      var minZ = karta.getBoundsZoom(b, true);
157:      karta.setMinZoom(minZ);
158:      karta.setMaxBounds(b);
159:      karta.setView(b.getCenter(), minZ);

$ grep -n 'hashlib\|kartram_bounds\|_ortofoto_\|/files/' startklart/routes/fastighet.py
1:import hashlib
9:from ..generators.situationsplan import kartram_bounds
124:        b = kartram_bounds(fastighet['bounds'])
130:        filnamn = '_ortofoto_' + h + '.png'
134:            'image': '/files/' + filnamn,
```

- `startklart/routes/fastighet.py`: ny `hashlib` + `from ..generators.situationsplan import kartram_bounds`; `get_ortofoto` använder `b = kartram_bounds(fastighet['bounds'])` + `fetch_ortofoto(b, expand=0)` (samma kartramberäkning som eldstadens situationsplan) och sparar till `_ortofoto_<sha256(kommun|trakt|block|enhet)[:16]>.png` — två samtidiga anrop för olika fastigheter ger unika filer.
- `static/js/map.js:15` → `zoomControl: false` (bara `L.control.zoom({position:'topright'}).addTo(rvMap)` kvar).
- `_rvHamtaOrtofoto`: efter `L.imageOverlay(url, b)` räknas `minZ = karta.getBoundsZoom(b, true)` (inside=true → kamera måste täcka bounds); `karta.setMinZoom(minZ)` + `karta.setMaxBounds(b)` + `karta.setView(b.getCenter(), minZ)` säkrar täckning vid start och vid utzoomning.
- Cache-buster bumpad `?v=20261021b` → `?v=20261021c` för map.js.
- Nya tester `tests/test_rivning_karta_238.py` (5 st, 2 Playwright med smart `window.L`-mock som räknar `.leaflet-control-zoom`-element och jämför `getBoundingClientRect` för bildlagret mot kartcontainern på desktop 1280x900 och mobil 390x844).

## NS — kontroll i webbläsaren

Nyckelord: skärmbild. Status: OK.

```
$ bash scripts/server.sh start
SERVER OK

$ ls -la output/korningar/238/*.png
-rw-r--r-- margretelund_desktop_efter_utzoom.png  357218
-rw-r--r-- margretelund_desktop_fore.png          357218
-rw-r--r-- margretelund_mobil_efter_utzoom.png    (ok)
-rw-r--r-- margretelund_mobil_fore.png            (ok)
-rw-r--r-- menja_desktop_efter_utzoom.png         (ok)
-rw-r--r-- menja_desktop_fore.png                 (ok)
-rw-r--r-- menja_mobil_efter_utzoom.png           (ok)
-rw-r--r-- menja_mobil_fore.png                   (ok)

$ bash scripts/server.sh stop
(ok)
```

- Fyra skärmbilder (före + efter försök till utzoom) för Österåker 0117 MARGRETELUND 13:4 och Danderyd 0162 MENJA 6 i desktop (1280x900) och mobil (390x844). `margretelund_desktop_fore.png` och `_efter_utzoom.png` har identisk storlek (357 218 bytes) — minZoom = minZ låser utzoomning så bildvyn ändras inte.
- Visuellt: EN zoomkontroll uppe till höger (+/-), INGA grå ytor, rödstreckad fastighetsgräns tydligt synlig, Lantmäteriets flygbild täcker hela kartytan. Byggnader (grå polygoner) klickbara (oförändrad kod i `map.js:46 poly.on('click', ...)`).

## NT — avslut

Nyckelord: granska. Status: OK.

```
$ python3 -m pytest tests/ -q
2488 passed, 1 skipped, 54 warnings in 1893.20s (0:31:33)

$ git log -1 --format='%H %s'
711a15cd1334c88af67ac8907696832a797b64ba feat(session238): rivningens karta: en zoomkontroll, flygbilden tacker hela ytan, unikt /ortofoto per fastighet

$ git push origin main
To https://github.com/MaxWallin/StartKlart.git
   109c826..711a15c  main -> main

$ python3 scripts/spegla_docs.py
Speglat 34 filer till /Users/max/StartKlart/output/docs

$ python3 scripts/granska.py --session 238 --bas 109c82682b49fd65705900a7d5be78a92bf6668d
SKREV /Users/max/StartKlart/output/granskning/238.md

$ bash scripts/server.sh status
stoppad
```

- Hela sviten `2488 passed, 1 skipped` (delta mot HEAD från NQ: 2483 → +5 nya `test_rivning_karta_238.py`).
- Commit `711a15c` (STATUS.md + docs/status_arkiv.md i samma commit; STATUS.md 19 451 byte; `test_docs_storlek` passerar).
- Push `origin/main` OK. `spegla_docs.py` 34 filer. `granska.py` skrev `output/granskning/238.md`. Rapporten även till `output/korningar/238/rapport.md`.
- Fallna kommandon i granskningen är alla utforskningsfel (fel path, saknad flagga, shell-escaping av Ö/å) — inga påverkade koden.
- Servern stoppad. VPS: ej kontrollerad.

## Fallna kommandon

- 2026-10-21T14:18:31Z — `python3 scripts/baslinje.py` (saknar `--head`; direkt rättat med `--head 109c826...`).
- 2026-10-21T14:18:39Z — `find startklart/static -name *.html -o -name *.js` (fel path; `static/` ligger i repo-rot).
- 2026-10-21T14:18:43Z — `ls startklart/webb/` (katalog finns ej).
- 2026-10-21T14:18:57Z — `ls startklart/*.html startklart/*.js` (ingen matchar).
- 2026-10-21T14:21:24Z — `grep ... static/js/*.css` (ingen `.css`-fil under `static/js/`; CSS ligger i `static/css/main.css`).
- 2026-10-21T14:25:18Z — `ls node_modules/` (saknas i projektet).
- 2026-10-21T14:29:00Z — skarmbild.py föll på `p.fill('#rv-kommun', ...)` — `rv-kommun` är `<select>`, inte input. Rättat till `evaluate` som sätter `.value` + dispatchar `change`-event.
- 2026-10-21T14:29:23Z — skarmbild.py med shell-escapat `Ö` föll på select_option (label matchade inte UTF-8). Rättat genom att gå via Python subprocess som skickar `Österåker` direkt.
- 2026-10-21T14:30:32Z — subprocess-kommandot föll första gången på fel knapp-id (`#btn-rv-search`); korrekt id är `#btn-sok`. Rättat.

## HEAD lokalt / origin / VPS

- HEAD lokalt: `711a15cd1334c88af67ac8907696832a797b64ba`
- origin/main: `711a15cd1334c88af67ac8907696832a797b64ba`
- VPS: ej kontrollerad.

## Förslag

- `output/korningar/238/skarmbild.py` kunde generaliseras till ett verktyg under `scripts/` för kartkontroll (parametriserad kommun/trakt/block/enhet, både desktop och mobil). Nytta: snabb manuell kontroll av kartlagret vid framtida fastighetsregister-byten. Risk: liten — skriptet rör bara läsande endpoints.
- `_rvHamtaOrtofoto`-logiken kunde flyttas till en gemensam `startklart/static/js/karta_hamta.js` när kbInitMap (attefall) också byter till Lantmäteriets flygbild. Nytta: en enda ortofoto-anropare framöver. Risk: ingen förändring behövs före attefalls-övergången.
- Lägg en Playwright-test med riktig Leaflet (lokalt vendorerad `static/vendor/leaflet.js`) för starkare bevis att verklig minZoom + maxBounds täcker viewport. Nytta: mock-oberoende regressionsskydd. Risk: ökad bundel-storlek (~160 kB) och ännu en version att hålla aktuell.
