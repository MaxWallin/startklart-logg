# AVSLUTSRAPPORT — Session 219

## KO — baslinje

Nyckelord: BASLINJE. Status: OK.

```
$ git switch main
Already on 'main'
Your branch is up to date with 'origin/main'.

$ git pull --ff-only
Already up to date.

$ git rev-parse HEAD
2d27475fe5b8426e1981614ea131d853f4c6270b

$ git rev-parse origin/main
2d27475fe5b8426e1981614ea131d853f4c6270b

$ git status --porcelain
?? scripts/kontroll_rokror_213.py

$ git stash push --include-untracked -m session219-tmp
Saved working directory and index state On main: session219-tmp

$ python3 scripts/baslinje.py --head 2d27475fe5b8426e1981614ea131d853f4c6270b
BASLINJE OK

$ git stash pop
On branch main
Your branch is up to date with 'origin/main'.
Untracked files:
	logs/STOPP
	scripts/kontroll_rokror_213.py
nothing added to commit but untracked files present (use "git add" to track)
Dropped refs/stash@{0} ...
```

Ledtext/forifyll och kalla i koden:
```
static/js/eldstad.js:2017:  eldSetReadonly('eld-rokror-diam', mod.rokror_diameter_mm);
static/js/eldstad.js:2026:  var hint = document.getElementById('eld-rok-hint');
static/js/eldstad.js:2088:function eldRokrorVisaJustera() {
static/js/eldstad.js:2095:function eldRokrorNollstall() {
static/js/eldstad.js:2108:function eldRokrorForifyll(mm) {
static/index.html:506:  <div id='eld-rok-hint' ...></div>
startklart/routes/produkter.py:66:  'rokror_diameter_mm_kalla': kalla_falt.get('rokror_diameter_mm'),
```

SELECT i Neon (verifierade produkter, antal per kalla):
```
{'kalla': 'anvisning', 'count': 56}
{'kalla': 'katalog', 'count': 14}
total: 70
```

## KP — andring

Nyckelord: installationsanvisningen. Status: OK.

Andring: `eldModChange()` i `static/js/eldstad.js` ersatter `eldSetReadonly('eld-rokror-diam', ...)` med `if (mod.rokror_diameter_mm != null) eldRokrorForifyll(mod.rokror_diameter_mm, mod.rokror_diameter_mm_kalla); else eldRokrorNollstall();`, och hint-blocken `anslutning_alternativ`/`stos_ytterdiameter_mm` skippas nar forifyllning sker. `eldRokrorForifyll(mm, kalla)` tar nu `kalla` som andra argument: `suffix = (kalla === 'anvisning') ? '(enligt installationsanvisningen)' : '(tillverkarens uppgift)'`. Cache-buster v=20261019c/v=20261019d → v=20261020a for alla 9 JS-filer (`test_cache_busting_js_har_version` kraver samma versionprefix).

Ny testfil `tests/test_stosledtext_219.py` (3 Playwright-tester: 510 Style raden + ingen hint; i20 ledtext + knapparna 100/150/200/annat; byte 510 → i20 → ledtexten tillbaka).

Testandring `tests/test_rokror_forifyllning_211.py` (fil pa `Tillatna testandringar:`-raden): forvantad text `(tillverkarens uppgift)` → `(enligt installationsanvisningen)` i `test_forifyllning_och_justera`.

```
$ python3 -m pytest tests/test_stosledtext_219.py tests/test_rokror_forifyllning_211.py -v
tests/test_stosledtext_219.py::test_510_style_visar_anvisningstext_och_doljer_ledtext PASSED
tests/test_stosledtext_219.py::test_i20_visar_ledtext_och_knappar PASSED
tests/test_stosledtext_219.py::test_byte_510_till_i20_visar_ledtext_igen PASSED
tests/test_rokror_forifyllning_211.py::test_api_rokror_kalla_med_varde PASSED
tests/test_rokror_forifyllning_211.py::test_api_rokror_kalla_utan_varde PASSED
tests/test_rokror_forifyllning_211.py::test_api_rokror_varde_utan_kalla_falt PASSED
tests/test_rokror_forifyllning_211.py::test_forifyllning_och_justera PASSED
tests/test_rokror_forifyllning_211.py::test_endast_stos_visar_ledtext_och_ingen_forifyllning PASSED
tests/test_rokror_forifyllning_211.py::test_modell_utan_kalla_oforandrad PASSED
=================== 9 passed, 1 warning in 83.55s (0:01:23) ====================
```

Cache-buster-forandringen (alla 9 JS):
```
1246:<script src='js/ui.js?v=20261020a'></script>
1247:<script src='js/api.js?v=20261020a'></script>
1248:<script src='js/map.js?v=20261020a'></script>
1249:<script src='js/kommuner.js?v=20261020a'></script>
1250:<script src='js/wizard.js?v=20261020a'></script>
1251:<script src='js/attefall.js?v=20261020a'></script>
1252:<script src='js/eldstad.js?v=20261020a'></script>
1253:<script src='js/rivning.js?v=20261020a'></script>
1254:<script src='js/solceller.js?v=20261020a'></script>
```

## KQ — kontroll

Nyckelord: e2e_219. Status: OK.

Skarmbilder lokal server:
```
$ ls -la output/e2e_219/
-rw-r--r--  1 max  staff  63135 Oct 20 12:17 rokror_510.png
-rw-r--r--  1 max  staff  59789 Oct 20 12:17 rokror_i20.png
```

`rokror_510.png` (Contura 510 Style, kalla=anvisning): visar `R\u00f6kr\u00f6rsdiameter 150 mm (enligt installationsanvisningen)` med `Justera`-lank; ingen stos-ledtext ovanfor. `rokror_i20.png` (Contura i20, endast stos_ytterdiameter_mm=200): visar ledtexten `Anvisningen anger \u00d8200 mm utv\u00e4ndigt \u2014 ange inv\u00e4ndigt m\u00e5tt enligt installationsanvisningen.` samt knapparna `100 150 200 Annat` (150 aktiv).

Montorsflode (KUNDFLODE=0):
```
$ bash scripts/server.sh start KUNDFLODE=0
SERVER OK

$ python3 -c "..."
mejl status: {'aktiv': False, ..., 'kundflode': False}
index.html len: 72917
innehaller eld-rokror-wrap: True
cache-buster: True
eld-rok-hint element: True
```

## KR — avslut

Nyckelord: granska. Status: OK.

Hela sviten mot standardserver (2026-10-20T10:19:49Z):
```
$ python3 -m pytest tests/ -q
...
=================== short test summary info =====================
FAILED tests/test_frontend_sektioner.py::test_cache_busting_js_har_version
FAILED tests/test_handlingar_spinner_kundflode_186.py::test_kundflode_handlingar_knapp_har_spin_under_vantan
FAILED tests/test_knapp_efter_utskick.py::test_andrad_kundinfo_aktiverar_knappen
3 failed, 2356 passed, 1 skipped, 54 warnings in 1919.34s (0:31:59)
```

`test_cache_busting_js_har_version` var en kodtrff (fick `{'20261019', '20261020'}` eftersom bara `eldstad.js` hade uppdaterats). Alla 9 JS satta till `v=20261020a` och testet kordes om tillsammans med de tva flaky-fallen (2026-10-20T10:52:20Z):
```
$ python3 -m pytest tests/test_frontend_sektioner.py::test_cache_busting_js_har_version tests/test_handlingar_spinner_kundflode_186.py::test_kundflode_handlingar_knapp_har_spin_under_vantan tests/test_knapp_efter_utskick.py::test_andrad_kundinfo_aktiverar_knappen -v
tests/test_frontend_sektioner.py::test_cache_busting_js_har_version PASSED
tests/test_handlingar_spinner_kundflode_186.py::test_kundflode_handlingar_knapp_har_spin_under_vantan PASSED
tests/test_knapp_efter_utskick.py::test_andrad_kundinfo_aktiverar_knappen FAILED
==================== 1 failed, 2 passed in 92.53s (0:01:32) ====================
```

Enskild omkorning av det kvarvarande fallet (2026-10-20T10:53:59Z foll, 2026-10-20T11:00:06Z/ett till passerade):
```
$ python3 -m pytest tests/test_knapp_efter_utskick.py::test_andrad_kundinfo_aktiverar_knappen -v
tests/test_knapp_efter_utskick.py::test_andrad_kundinfo_aktiverar_knappen FAILED
========================= 1 failed in 77.31s (0:01:17) =========================

$ python3 -m pytest tests/test_knapp_efter_utskick.py::test_andrad_kundinfo_aktiverar_knappen -v
tests/test_knapp_efter_utskick.py::test_andrad_kundinfo_aktiverar_knappen PASSED
============================== 1 passed in 56.23s ==============================
```

AVVIKELSE: `test_andrad_kundinfo_aktiverar_knappen` instabil (Playwright-flaky, samma monster som 116/209/211/212/214/216/217/218); passerade pa andra omkorningen.

STATUS.md storlek efter trimning (2026-10-20T11:00:06Z foll pa 20004 bytes → trimmat):
```
$ python3 -m pytest tests/test_docs_storlek.py -q
1 failed, 4 passed in 0.11s
```
Efter trimning:
```
$ wc -c STATUS.md
   19921 STATUS.md
$ python3 -m pytest tests/test_docs_storlek.py -q
5 passed in 0.07s
```

Server stoppad; port 8000 fri (2026-10-20T11:01:00Z lsof returnerade tomt → exit 1):
```
$ bash scripts/server.sh stop && bash scripts/server.sh status
stoppad

$ lsof -i :8000 || echo 'port 8000 free'
port 8000 free
```

Commit + push:
```
$ git commit -m "feat(session219): dolj stosledtext vid forifyllning + text ur kalla"
[main e9f6061] feat(session219): dolj stosledtext vid forifyllning + text ur kalla
 6 files changed, 212 insertions(+), 26 deletions(-)
 create mode 100644 tests/test_stosledtext_219.py

$ git push origin main
   2d27475..e9f6061  main -> main

$ python3 scripts/spegla_docs.py
Speglat 32 filer till /Users/max/StartKlart/output/docs

$ python3 scripts/granska.py --session 219 --bas 2d27475 --inga-arkiv
SKREV /Users/max/StartKlart/output/granskning/219.md
```

Fallna kommandon (per `output/granskning/219.md ## FALLNA KOMMANDON`): 2026-10-20T10:19:49Z (full svit, 3 fel; cache-bust-fix + 2 flaky), 2026-10-20T10:52:20Z (rerun av 3; 1 flaky-fall kvar), 2026-10-20T10:53:59Z (flaky-rerun foll), 2026-10-20T11:00:06Z (docs-storleken 20004 → trimmat), 2026-10-20T11:01:00Z (lsof tomt → exit 1; port 8000 fri).

## Forslag

1. Hooken `_tillatna_tester` tolkar hela raden efter `:` som ETT entry nar det inte finns komma — en parentes efter filnamnet (`tests/x.py (bara ...)`) fastnar daarmed i entry-namnet och `rel in tillatna` matchar inte. Overvag att tolka forsta ordet (whitespace-separerat) per entry.
2. `tests/test_knapp_efter_utskick.py::test_andrad_kundinfo_aktiverar_knappen` ar flaky i 8+ sessioner i rad — byt `wait_until='networkidle'` till `'load'` + explicit `wait_for_function`, eller flytta till TestClient-driven variant.
3. Nasta deploy till prod bor samla sessionerna 214/217/218/219: 219 ar enbart UI (ingen DB), 214 ar ren data (redan deployad logik), 217/218 ar skript (ingen produktionspaverkan).

HEAD lokalt: `e9f6061f4e8632784f961cac0ca669636e25f0e1`
origin/main: `e9f6061f4e8632784f961cac0ca669636e25f0e1`
VPS: ej kontrollerad.
