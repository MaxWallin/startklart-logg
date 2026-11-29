# Session 473 — Rapport

Rattning av 472: ren skorstenssektion i kundflodet (KUNDFLODE=1) efter vald
registermodell; manuella falten och 'ur registret'-badges doljs,
DoP-uppladdningen flyttad till eget sk-dop-sec och visas som idag.

Spec `output/spec/473_ren_skorsten.md` (3838 B).

## VE — baslinje

Status: OK. Nyckelord: BASLINJE.

HEAD vid start = origin/main = `a6cbde5a6bd89f3ce0ea0dbfdc4cf18865321856`.

```
$ bash scripts/k.sh wc -c /Users/max/StartKlart/output/spec/473_ren_skorsten.md
    3838 /Users/max/StartKlart/output/spec/473_ren_skorsten.md
$ bash scripts/k.sh git switch main && bash scripts/k.sh git pull --ff-only
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.
$ bash scripts/k.sh git rev-parse HEAD
a6cbde5a6bd89f3ce0ea0dbfdc4cf18865321856
$ bash scripts/k.sh git rev-parse origin/main
a6cbde5a6bd89f3ce0ea0dbfdc4cf18865321856
```

Vad kunden ser i dag efter vald skorstensmodell (kundflode):
- `skVaruChange` (static/js/eldstad.js:3589-3621) visar `sk-man-sec` sa snart varumarke valts.
- `skModChange` (3623-3635) kaller `skRensa` sedan `skSetReadonly` for 4 falt +
  `skByggMattRuta`; manuell sektion inkl. DoP-uppladdningen
  (`eld-dop-skorsten` i static/index.html:776-780) ligger kvar synlig.

```
# API-returen for skorsten-registret:
$ bash scripts/k.sh curl -s "http://localhost:8000/api/produkter/skorsten/modeller?varumarke=Premodul" | head -c 300
{"modeller":[{"produkt_id":"6761d733-a535-442f-90ab-742b690211da","visningsnamn":"130","ce_modell":"130","ar_alias":false,"varumarke":"Premodul","tillverkare":"Contura AB","modell":"130","en_standard":"EN 1856-1:2009","rokror_diameter_mm":130.0,"temperaturklasser":["T450","T600"],"max_temp_c":450,...
```

'Contura'/'150' i 472:s bild kom ur riktiga Neon-registret (Premodul 150,
produkt_id `538a3cb8-d24f-425a-bf8c-c24bdaae58fc`) — INTE mock.

Har registret DoP-PDF for skorstenen som bifogas automatiskt? NEJ.
`startklart/routes/produkter.py:94-120` returnerar `dop_nummer` men inget
`dop_file_url`; backend saknar motsvarighet till eldstadens
`_storage.get(storage_key)` (`routes/eldstad.py:618`). DoP skorsten laggs
till UAV via `dop_skorsten: UploadFile` (`routes/eldstad.py:492, 676-684`).

Kommunkrav dop_skorsten per kommun (fore):
```
0160 dop_skorsten niva= valfri
0160 dop_skorsten bifogas i falt: ovriga
0188 dop_skorsten niva= valfri
0188 dop_skorsten bifogas i falt: ovriga
```

## VF — rattning

Status: OK. Nyckelord: rattning.

### 1. Vald skorstensmodell doljer manuella falten

`static/index.html`: DoP-uppladdningen flyttad ut ur `sk-man-sec` till ny
`<div id='sk-dop-sec' style='display:none'>` precis efter `/sk-man-sec`.

`static/js/eldstad.js`:
- Ny hjalpare `_skToggleDop(show)`.
- `skVaruChange` visar `sk-man-sec` BARA i montorsflodet
  (`if (manSec && _KUNDFLODE !== true)`) och mirrorar DoP-sec dit.
- `skModChange` kaller `_skToggleDop(!mod.dop_file_url)` efter
  `skByggMattRuta` (idag alltid true for skorsten).
- `skRensa` doljer `sk-dop-sec`.
- `skManualMode` visar `sk-dop-sec` explicit.

```
$ bash scripts/k.sh git diff a6cbde5..HEAD -- static/index.html static/js/eldstad.js | head -50
diff --git a/static/index.html b/static/index.html
...
+          </div><!-- /sk-man-sec -->
+
+          <!-- DoP-uppladdning skorsten: egen sektion sa den kan visas utan manuella falt -->
+          <div id='sk-dop-sec' style='display:none'>
+          <div class='field' style='margin-top:8px'>
+            <label>Prestandadeklaration skorsten (DoP)</label>
+            <input id='eld-dop-skorsten' type='file' accept='application/pdf'>
+            <div class='field-hint'>PDF från tillverkaren, max 10 MB</div>
+          </div>
+          </div><!-- /sk-dop-sec -->
diff --git a/static/js/eldstad.js b/static/js/eldstad.js
...
-      if (manSec) manSec.style.display = 'block';
+      if (manSec && _KUNDFLODE !== true) manSec.style.display = 'block';
+      _skToggleDop(_KUNDFLODE !== true);
...
+function _skToggleDop(show) {
+  var el = document.getElementById('sk-dop-sec');
+  if (el) el.style.display = show ? 'block' : 'none';
+}
```

Resultat i kundflodet efter vald registermodell: synligt bara Varumarke-select,
Modell-select, las-raden 'Ur registret: ...', lanken
'Min modell finns inte i registret' och DoP-uppladdningen; de dolda falten
fylls fortfarande for payload.

### 2. DoP-uppladdningen

Registret har ingen auto-attach av DoP skorsten (se VE). Darfor ar
`_skToggleDop(!mod.dop_file_url)` idag alltid `true` -> DoP visas 'som i dag'
efter modellval. Framtida auto-attach kommer att dolja den automatiskt.

Bilagor fore/efter for 0160 och 0188: oforandrat (DoP skorsten `valfri` i
bagge, ligger i `ovriga`; user-uploadat vardet ar fortfarande valfritt och
bifogas om det finns).

### 3. Befintlig skorsten / montorsflode

Oforandrat. Befintlig skorsten (`rokkanal=befintlig`) har aldrig
sk-man-sec eller sk-dop-sec synlig. Montorsflodet (KUNDFLODE=0) visar
sk-man-sec inkl. DoP efter varumarkesval som idag — DoP mirrroras pa
montorsflodets villkor.

## VG — tester, bilder, avslut

Status: OK. Nyckelord: granska.

### Nytt test

`tests/test_skorsten_ren_473.py` (7 tester): 4 Playwright mot riktiga
`/api/produkter/skorsten/*` (bara unpkg/OSM mockas) — plus 3 statiska.

### Testkorning

```
$ KUNDFLODE=1 python3 -m pytest tests/test_skorsten_ren_473.py tests/test_visa_skorsten_472.py tests/test_paket_a_466.py tests/test_visa_hamtade_470.py tests/test_frontend_sektioner.py tests/test_frontend_kontrakt.py tests/test_kundflode_falt.py tests/test_docs_storlek.py --tb=short
collected 86 items

tests/test_skorsten_ren_473.py .......                                   [  8%]
tests/test_visa_skorsten_472.py ..........                               [ 19%]
tests/test_paket_a_466.py ...                                            [ 23%]
tests/test_visa_hamtade_470.py ..........                                [ 34%]
tests/test_frontend_sektioner.py ...................................     [ 75%]
tests/test_frontend_kontrakt.py .........                                [ 86%]
tests/test_kundflode_falt.py .......                                     [ 94%]
tests/test_docs_storlek.py .....                                         [100%]

================== 86 passed, 1 warning in 215.20s (0:03:35) ===================
```

Playwright-slutrad: ingarr i pytest-slutraden ovan (alla tester gar via pytest).

### Bilder (riktiga flodet)

```
$ bash scripts/k.sh python3 /Users/max/StartKlart/scripts/bilder_473.py
BILD steg2_invandig_dator.png aktivt=eldp2
BILD steg2_invandig_iphone.png aktivt=eldp2
$ bash scripts/k.sh ls -la /Users/max/StartKlart/output/e2e_473/
total 616
-rw-r--r--    1 max  staff  167917 Nov  9 20:14 steg2_invandig_dator.png
-rw-r--r--    1 max  staff  144663 Nov  9 20:14 steg2_invandig_iphone.png
```

Rokkanalsektionen ordagrant (dator 1440x900 + iphone 390x844):

- `RÖKKANAL *`
  - `Befintlig skorsten` — `Eldstaden ansluts till en redan befintlig rökkanal`
  - `Ny invändig rökkanal` — `Rökkanalen dras inuti byggnaden genom tak` **(vald)**
  - `Ny utanpåliggande skorsten` — `Skorstenen monteras på fasaden — kan kräva bygglov inom detaljplan` (`KOMMER SNART`)
- `VARUMÄRKE (SKORSTEN)` dropdown `Premodul`
- `MODELL (SKORSTEN)` dropdown `150`
- Graa las-ruta: `Ur registret: innerdiameter 150 mm (passar eldstadens rökrör 150 mm) · T450/T600 · max rökgastemperatur 450 °C · EN 1856-1:2009 · DoP 150-CPR-130626`
- Lank: `Min modell finns inte i registret →`
- `PRESTANDADEKLARATION SKORSTEN (DOP)` knapp `Välj fil` + text `Ingen fil har valts`
  - Hint: `PDF från tillverkaren, max 10 MB`

Inga readonly 'UR REGISTRET'-markerade input-falt syns i sektionen. Stegmataren
visar steg 2 `Uppgifter` aktivt.

### Avslut

STATUS.md: ny sektion `## Session 473 (2026-11-09) — Ren skorstenssektion efter registerval` overst, `Senast uppdaterad: 2026-11-09 (session 473)`, under 20000 byte (18610 B). Session 469 flyttad till `docs/status_arkiv.md`.

```
$ bash scripts/k.sh git commit -m "473: ren skorstenssektion efter registerval i kundflodet (KUNDFLODE=1)"
[main 99e0465] 473: ren skorstenssektion efter registerval i kundflodet (KUNDFLODE=1)
 6 files changed, 453 insertions(+), 11 deletions(-)
$ bash scripts/k.sh git push origin main
To https://github.com/MaxWallin/StartKlart.git
   a6cbde5..99e0465  main -> main
$ bash scripts/k.sh python3 scripts/spegla_docs.py
Speglat 37 filer till /Users/max/StartKlart/output/docs
$ bash scripts/k.sh bash scripts/server.sh stop
(ingen output)
$ bash scripts/k.sh python3 scripts/granska.py --session 473 --bas a6cbde5a6bd89f3ce0ea0dbfdc4cf18865321856
SKREV /Users/max/StartKlart/output/granskning/473.md
```

## Forslag

- Nar skorsten-registret far auto-attach av DoP (specs `dop_file_url`),
  komplettera `startklart/routes/eldstad.py` med samma `_storage.get`-logik
  som eldstaden; UI-sidan ar redan foreberedd via `mod.dop_file_url`-testet
  i `_skToggleDop(!mod.dop_file_url)`.
- I 'Min modell finns inte'-laget visas idag DoP + manuella falten, men
  CE-markt + Material + Ytter + Max-temp ar fortfarande dolda via
  `_eldKundflodeDoljSkorstenExtra`. Overvag en liten hint 'Vi fragar bara
  om det vi maste ha' sa kunden inte oroar sig for att nagot saknas.

## HEAD

- Lokalt: `99e0465c89cd1e637bd68460fb0cd27ecbe85da6`
- origin/main: `99e0465c89cd1e637bd68460fb0cd27ecbe85da6`
- VPS: ej kontrollerad.
