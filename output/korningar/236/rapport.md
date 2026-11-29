# AVSLUTSRAPPORT Session 236 — Rivningsflödet: samma karta som eldstadsflödet

## NI — baslinje och kartläggning

```
$ git switch main && git pull --ff-only
Already on 'main'
Already up to date.

$ git rev-parse HEAD
b395e0d29d336f947cd1dd30730a12b4d7cdaa62

$ git rev-parse origin/main
b395e0d29d336f947cd1dd30730a12b4d7cdaa62

$ ls output/ko/235/
KLAR
KOR
PAGAR
fortsatt.md
prompt.md

$ python3 scripts/baslinje.py --head b395e0d29d336f947cd1dd30730a12b4d7cdaa62
BASLINJE OK
```

Kartläggning:

**(a) Eldstadsflödet** har ingen klientkarta. Lantmäteri-ortofoto hämtas serverside via `startklart/deps.py:fetch_ortofoto` och ritas in i `situationsplan.png` inom `/api/generate/eldstad` (`startklart/routes/eldstad.py:106-115, 725-805`). `startklart/routes/fastighet.py:117-142` exponerar `GET /ortofoto` (samma `fetch_ortofoto`) som returnerar `{image:'/files/_ortofoto.png', bounds:[[sw_lat,sw_lon],[ne_lat,ne_lon]]}` — tidigare oanvänd av frontend. Fastighetsgränsen ritas serverside i `generate_situationsplan`.

**(b) Rivningsflödet idag** använder Leaflet med OSM-tiles i `static/js/map.js:17-19`:

```
L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
  maxZoom: 21, attribution: 'OSM'
}).addTo(rvMap);
```

Fastighetsgränsen ritas som `L.polygon(propCoords, {color:'#DC2626',dashArray:'8,4'})` (:22-24). Byggnader från `/fastighet/search` (WGS84) ritas som klickbara polygoner (:27-50).

**(c) Grep i hela repot efter openstreetmap/osm/overpass/nominatim** (static/, startklart/, templates/):

```
$ grep -rni 'openstreetmap\|nominatim\|overpass' --include='*.py' --include='*.js' --include='*.html' --include='*.css' static startklart templates
/Users/max/StartKlart/static/js/map.js:17:  L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
/Users/max/StartKlart/static/js/map.js:104:  L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
```

Två träffar: `static/js/map.js:17` (initMap för rivning) och `static/js/map.js:104` (kbInitMap för attefall/komplementbyggnad). Nyckelord: BASLINJE. **Status: OK**

## NJ — byte

```
--- a/static/js/map.js
+++ b/static/js/map.js
@@ -15,9 +15,7 @@ function initMap() {
   rvMap = L.map('rv-map', { zoomControl: true }).setView([59.33, 18.07], 15);
   L.control.zoom({ position: 'topright' }).addTo(rvMap);
-  L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
-    maxZoom: 21, attribution: 'OSM'
-  }).addTo(rvMap);
+  _rvHamtaOrtofoto(rvMap);
```

Ny hjälpare `_rvHamtaOrtofoto(karta)` (20 rader) i slutet av `static/js/map.js`:

```
function _rvHamtaOrtofoto(karta) {
  var ks = document.getElementById('rv-kommun');
  var kod = (window.KOMMUN_KOD && ks) ? (KOMMUN_KOD[ks.value.trim()] || '') : '';
  var trakt = (document.getElementById('rv-trakt') || {}).value || '';
  var block = (document.getElementById('rv-block') || {}).value || '';
  var enhet = (document.getElementById('rv-enhet') || {}).value || '';
  var qs = 'kommun_kod=' + encodeURIComponent(kod)
    + '&trakt=' + encodeURIComponent(trakt.trim())
    + '&block=' + encodeURIComponent(block.trim())
    + '&enhet=' + encodeURIComponent(enhet.trim());
  fetch(API + '/ortofoto?' + qs)
    .then(function(r) { return r.ok ? r.json() : null; })
    .then(function(d) {
      if (!d || !d.image || !d.bounds) return;
      L.imageOverlay(d.image + '?t=' + Date.now(), d.bounds, {
        attribution: 'Lantm\u00e4teriet',
      }).addTo(karta);
    })
    .catch(function() {});
}
```

Cache-buster bumpad `?v=20261020f` → `?v=20261021a` för alla JS/CSS i `static/index.html`.

Nya tester `tests/test_rivning_karta_236.py` (6 st):

```
$ python3 -m pytest tests/test_rivning_karta_236.py -v
tests/test_rivning_karta_236.py::test_rivning_js_har_ingen_openstreetmap PASSED
tests/test_rivning_karta_236.py::test_initmap_i_mapjs_har_ingen_openstreetmap PASSED
tests/test_rivning_karta_236.py::test_rivning_view_i_indexhtml_har_ingen_openstreetmap PASSED
tests/test_rivning_karta_236.py::test_initmap_anropar_ortofoto_endpoint PASSED
tests/test_rivning_karta_236.py::test_ortofoto_endpoint_anropar_samma_fetch_ortofoto_som_eldstad PASSED
tests/test_rivning_karta_236.py::test_rivning_kartsteg_laddar_utan_osm PASSED
============================== 6 passed in 15.96s ==============================
```

**Övriga OSM-träffar som inte hör till rivning** (lista, ej ändrade per spec):

- `static/js/map.js:102` — `kbInitMap` (attefall/komplementbyggnad).
- `tests/conftest.py:40` — OSM-route-abort i Playwright-fixtur (behövs fortfarande för attefall).

Playwright-testet för rivningens kartsteg laddar utan att behöva conftest-undantaget för OSM (testet stubar `window.L` och verifierar att inga `openstreetmap`-begäran gjordes under flödet). Nyckelord: openstreetmap. **Status: OK**

## NK — kontroll i webbläsaren

```
$ bash scripts/server.sh start
SERVER OK

$ curl -s "http://localhost:8000/ortofoto?kommun_kod=0117&trakt=MARGRETELUND&block=13&enhet=4"
{"image":"/files/_ortofoto.png","bounds":[[59.46588194822811,18.34504440894811],[59.467342927611206,18.348182326805066]]}
```

Fyra skärmbilder i `output/korningar/236/`:

- `rivning_karta_desktop.png` (1280x900): visar kartsteget i rivningsflödet för Österåker 0117 MARGRETELUND 13:4. Lantmäteri-ortofoto som bakgrund, rödstreckad fastighetsgräns i mitten, gråa byggnader på och runt tomten. Attribution `Leaflet | Lantmäteriet` i nedre högra hörnet.
- `rivning_karta_mobil.png` (390x844): samma vy i mobil-viewport, karta i full bredd under stegmätaren, fastighet synlig.
- `eldstad_steg_desktop.png` (1280x900): eldstadsflödets steg 2 (`Uppgifter`) för samma fastighet — texten `MARGRETELUND 13:4 — Österåker` syns i Fastighet-kortet. Eldstadsflödet har ingen klientkarta — samma Lantmäteri-ortofoto används serverside i `situationsplan.png`.
- `eldstad_steg_mobil.png` (390x844): mobil-viewport av eldstadens steg 2.

Rivningsflödet till nedladdningen (zip skapas):

```
$ python3 output/korningar/236/flode_till_zip.py
Vald byggnad: {'valdByggnad': 'Komplementbyggnad;', 'idx': 1}
ZIP: {'href': 'http://localhost:8000/files/rivning_margretelund_13_4_i6use7oh/rivning_margretelund_13_4.zip', 'hidden': False, 'info': '4 filer • 3,2 MB'}
skrev /Users/max/StartKlart/output/korningar/236/rivning_handlingar.png
```

4 handlingar genererade (Situationsplan, Kontrollplan för rivning, Rivningsplan, Materialinventering), zip-knappen aktiv.

```
$ bash scripts/server.sh stop
$ lsof -ti:8000 || echo 'port 8000 fri'
port 8000 fri
```

Nyckelord: skärmbild. **Status: OK**

## NL — avslut

```
$ python3 -m pytest tests/ -q
2471 passed, 1 skipped, 54 warnings in 1843.11s (0:30:43)
```

Delta mot HEAD från NI (2465): +6 nya tester (`test_rivning_karta_236.py`). 0 fel.

Commit med STATUS.md i samma commit, STATUS.md 18114 byte (under 20000):

```
$ git commit -m "feat(session236): rivningens karta anvander Lantmateriets ortofoto (OSM borttagen)"
[main 8e5c7cd] feat(session236): rivningens karta anvander Lantmateriets ortofoto (OSM borttagen)
 5 files changed, 239 insertions(+), 25 deletions(-)
 create mode 100644 tests/test_rivning_karta_236.py

$ git push origin main
To https://github.com/MaxWallin/StartKlart.git
   b395e0d..8e5c7cd  main -> main

$ python3 scripts/spegla_docs.py
Speglat 34 filer till /Users/max/StartKlart/output/docs

$ python3 scripts/granska.py --session 236 --bas b395e0d29d336f947cd1dd30730a12b4d7cdaa62
SKREV /Users/max/StartKlart/output/granskning/236.md
```

**Fallna kommandon ur `output/granskning/236.md`:**

- 2026-10-21T10:35:20Z `python3 scripts/baslinje.py` (missade --head, kördes om direkt med rätt flagga)
- 2026-10-21T10:35:53Z `grep -ln L\.map\|L\.tileLayer\|L\.polygon\|tileLayer static/js templates -r` (templates-katalogen finns inte, direkt körning utan templates gav resultatet)
- 2026-10-21T11:16:32Z `pytest tests/test_rivning_karta_236.py -v` (första Playwright-utgåvan föll — iterativ felsökning av Leaflet/unpkg-block)
- 2026-10-21T11:17:36Z `pytest tests/test_rivning_karta_236.py -v` (samma Playwright-fel)
- 2026-10-21T11:25:39Z `ps -eo pid,etime,cmd` (keyword `cmd` saknas i macOS `ps`, kördes om med andra kolumner)
- 2026-10-21T11:51:41Z `ps -p 25487 -o pid,etime` (pytest-processen avslutad precis innan `ps` kördes — det är signalen att sviten är klar)
- 2026-10-21T11:52:08Z `pytest tests/test_rivning_karta_236.py::test_rivning_kartsteg_laddar_utan_osm -v` (fortsatt felsökning av Leaflet-stub)
- 2026-10-21T11:53:25Z `pytest tests/test_rivning_karta_236.py::test_rivning_kartsteg_laddar_utan_osm -v` (samma)
- 2026-10-21T12:29:01Z `ps -p 29348 -o pid,etime` (pytest-processen avslutad precis innan `ps` kördes — signal att sviten är klar)

VPS: ej kontrollerad.

```
$ git log -1 --format='%H' && git rev-parse origin/main
8e5c7cdd478a110f9dadc03988010ad00f8520e0
8e5c7cdd478a110f9dadc03988010ad00f8520e0
```

Nyckelord: granska. **Status: OK**

## HEAD lokalt / origin/main / VPS

```
HEAD lokalt : 8e5c7cdd478a110f9dadc03988010ad00f8520e0
origin/main : 8e5c7cdd478a110f9dadc03988010ad00f8520e0
VPS         : ej kontrollerad
```

## Förslag

1. **Byt attefalls `kbInitMap` till samma Lantmäteri-ortofoto** (S, Max avgör): för att helt bli av med OSM i statiska filer och i `tests/conftest.py:40`-undantaget. Återanvänd `_rvHamtaOrtofoto`-mönstret men från `kbData`. Nytta: entydig regel ("ingen OSM i appen"), ingen 404-risk om OSM blockerar. Risk: minimal, byggnadsvalet är enklare i attefall än i rivning.
2. **Dela ut `_rvHamtaOrtofoto` till en modul `static/js/karta_lm.js`** (S, Claude): om kbInitMap ska byggas om också blir det en gemensam funktion `laddaKartaLm(elementId, data)` i stället för två kopior. Nytta: en kodväg för kartbakgrund i hela appen.
3. **Unikt filnamn per fastighet för `/files/_ortofoto.png`** (S, Claude): endpointen skriver i dag till en delad fil — race-läge mellan parallella användare. Byt till `_ortofoto_<kommun_kod>_<trakt>_<block>_<enhet>.png` eller sha256-nycklat. Nytta: pilotstart tål fler samtidiga användare.
