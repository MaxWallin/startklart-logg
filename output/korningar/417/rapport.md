# AVSLUTSRAPPORT — Session 417

## MX — baslinje och orsak

Status: OK

`output/ko/415/KLAR` finns. `git switch main` + `git pull --ff-only`: `Already up to date.` HEAD = origin/main = `8f41aaf10dddaf72b62130bddc593a989d69577a`. BASLINJE.

Server startad via `scripts/server.sh start KUNDFLODE=1`.

Logg-kopia `output/e2e_417/test_416_med_logging.py` (page.on('request') för URL utanfor 127.0.0.1/localhost) kord mot lokal server med `KUNDFLODE=1`.

```
nock1 REQ GET https://unpkg.com/leaflet@1.9.4/dist/leaflet.css
nock1 REQ GET https://unpkg.com/leaflet@1.9.4/dist/leaflet.js
nock1 FAIL GET https://unpkg.com/leaflet@1.9.4/dist/leaflet.css net::ERR_TIMED_OUT
nock1 FAIL GET https://unpkg.com/leaflet@1.9.4/dist/leaflet.js net::ERR_TIMED_OUT
```

Jamforelse med andra Playwright-tester: `tests/test_steg4_rader_414.py:105-115`, `tests/test_justeringar_376.py:68-72`, `tests/test_mejl_h8.py` mockar `/api/mejl/status` + `/api/actions/kommunkrav/**` via `page.route(..., route.fulfill(...))`. `tests/conftest.py:40-41` blockerar `**/unpkg.com/**` och `**/tile.openstreetmap.org/**` via `page.route(..., r.abort())` i patchad `ctx.new_page`.

Orsak: Leaflet laddas fran unpkg.com i sidans head; nar Chrome tappar natet efter hela sviten slapper unpkg-anropen aldrig och sidan fastnar innan `eldFasadForhandsvisa` kan kora.

## MY — rattning

Status: OK

Hjalparen `_blockera_externa(p)` i `tests/test_rattning_416.py` route-mockar `**/unpkg.com/**` → `fulfill(200, text/plain, '')`, `**/tile.openstreetmap.org/**` + `**://*.openstreetmap.org/**` → `fulfill(204)`. Kallas efter `p.set_default_timeout(60000)` i de tva Playwright-testerna. Testet ar nu hermetisk — inga anrop lamnar 127.0.0.1.

Git diff (assert-rader oforandrade):

```
diff --git a/tests/test_rattning_416.py b/tests/test_rattning_416.py
index b206ee8..bd124ed 100644
--- a/tests/test_rattning_416.py
+++ b/tests/test_rattning_416.py
@@ -40,6 +40,15 @@ _SKIP = pytest.mark.skipif(not _server_up(),
                             reason='kravs: localhost:8000 + playwright')


+def _blockera_externa(p):
+    p.route('**/unpkg.com/**', lambda r: r.fulfill(
+        status=200, content_type='text/plain', body=''))
+    p.route('**/tile.openstreetmap.org/**', lambda r: r.fulfill(
+        status=204, body=''))
+    p.route('**://*.openstreetmap.org/**', lambda r: r.fulfill(
+        status=204, body=''))
+
+
 def _oppna_till_steg4(p):
     p.goto(_URL, timeout=60000, wait_until='load')
     p.evaluate('() => { try { localStorage.clear(); } catch(e){} }')
@@ -181,6 +190,7 @@ def test_nockhojd_rad_visar_siffra_sadeltak_lahall():
         ctx = br.new_context(viewport={'width': 1440, 'height': 900})
         p = ctx.new_page()
         p.set_default_timeout(60000)
+        _blockera_externa(p)
         try:
             _oppna_till_steg4(p)
             txt = p.evaluate(
@@ -202,6 +212,7 @@ def test_nockhojd_andras_nar_taklutning_justeras():
         ctx = br.new_context(viewport={'width': 1440, 'height': 900})
         p = ctx.new_page()
         p.set_default_timeout(60000)
+        _blockera_externa(p)
         try:
             _oppna_till_steg4(p)
             fore = p.evaluate(
```

`tests/test_rattning_416.py` tre ganger i rad med `KUNDFLODE=1`:

```
4 passed, 6 warnings in 43.18s
4 passed, 6 warnings in 42.56s
4 passed, 6 warnings in 42.61s
```

Kombinerad kombination (`test_rattning_416 x3 + test_rokror_forifyllning_211 + test_steg4_rader_414 + test_docs_storlek`):

```
28 passed, 6 warnings in 153.96s (0:02:33)
```

0 failed, 0 skipped.

Verifikation hermetisk via samma logg-kopia (med `_blockera_externa`):

```
nock1 REQ GET https://unpkg.com/leaflet@1.9.4/dist/leaflet.css
nock1 REQ GET https://unpkg.com/leaflet@1.9.4/dist/leaflet.js
nock1 TXT 'Nockhöjd 4,9 m (beräknad)'
```

Inga FAIL-rader; unpkg-anropen fulfillas internt i Playwright. Playwright kor `fulfill` innan browsern gar ut i natet, sa inga externa paket skickas.

## MZ — avslut

Status: OK

STATUS.md: Session 417 overst. Session 413 flyttad till `docs/status_arkiv.md`. `wc -c STATUS.md` = 17560 (< 20000). `test_docs_storlek.py`:

```
5 passed in 0.12s
```

Commit + push:

```
[main 5ad61c4] 417: test_rattning_416 hermetisk - unpkg och OSM-mocklares i page.route
 3 files changed, 29 insertions(+), 10 deletions(-)
```

```
To https://github.com/MaxWallin/StartKlart.git
   8f41aaf..5ad61c4  main -> main
```

Spegla:

```
Speglat 37 filer till /Users/max/StartKlart/output/docs
```

Granska:

```
SKREV /Users/max/StartKlart/output/granskning/417.md
```

Server stoppad, port 8000 fri:

```
port 8000 fri
```

Fallna kommandon ur `output/granskning/417.md`:

- 2026-11-06T07:58:32Z `python3 -m pytest tests/test_rattning_416.py -q -rs` — forsta kombinationskorning utan `KUNDFLODE=1` (server startad utan env); frontend sitter i montorsflode och testet misslyckades vid `wait_for_selector '#eldp4f.active'`. Atgardat genom att starta om server med `KUNDFLODE=1`.
- 2026-11-06T08:17:23Z `env KUNDFLODE=1 python3 -m pytest output/e2e_417/test_416_med_logging.py` — logg-kopian utan mock + ingen conftest (koran utanfor `tests/`) → unpkg timeout + `#eldp4f.active` tidsstamplat ut. Det ar den avsedda baslinjen for MX (visar orsaken).
- 2026-11-06T08:18:51Z `env KUNDFLODE=1 python3 -m pytest tests/test_rattning_416.py::test_nockhojd_rad_visar_siffra_sadeltak_lahall` — samma rotorsak: server startad utan `KUNDFLODE=1`. Atgardat.
- 2026-11-06T08:31:25Z `lsof -i :8000` — Mac-lsof returnerar exit=1 nar inget lyssnar pa porten (= server stoppad). Forvantat.

Gallra: `Antal: 0`, `Raderade: 0`.

VPS: ej kontrollerad.

granska.

HEAD lokalt: `5ad61c41890097f4e8df511ecc602eb0a4f81a05`
origin/main: `5ad61c41890097f4e8df511ecc602eb0a4f81a05`
VPS: ej kontrollerad.

## Forslag

1. Flytta `_blockera_externa` till en fixture i `tests/conftest.py` sa alla Playwright-tester faller tillbaka pa `fulfill` istallet for `abort`; nagra browser-timeouts kvarstar nar `abort` lamnar handlern tidigt.
2. Byt ut `unpkg.com/leaflet` i `static/*.html` mot en lokal kopia av Leaflet i `static/vendor/` sa forsta sidbladdningen ar hermetisk fran start — tar bort hela klassen av efter-sviten-fel pa en gang.
3. Lagg till test i `tests/test_hook_rapport.py` som bevisar att Playwright-tester inte far hamta fran origo utanfor 127.0.0.1 (grep i `tests/` efter `unpkg.com`/`openstreetmap.org` utan omringande `page.route`/`r.abort`/`r.fulfill`).
