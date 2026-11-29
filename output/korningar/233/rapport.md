# AVSLUTSRAPPORT Session 233 — Utredning och rättning av systematiska testfel efter 227-230

## MW — baslinje

Status: OK. Nyckelord: BASLINJE.

Baslinje passerade mot HEAD `bd634cc` som satte sessionen i gång. `output/ko/232/KLAR` fanns; arbetskatalogen ren. Inga kvarhängande chromium/pytest/uvicorn-processer; servern var stoppad.

```
BASLINJE OK
cad97305ca28769ac84217638046418bd16f12ed
cad97305ca28769ac84217638046418bd16f12ed
output/ko/232/KLAR
```

Vid 2026-10-21T06:52:28Z föll `python3 scripts/baslinje.py` (exit=2) utan `--head` innan jag kompletterade flaggan.

## MX — hitta orsaken

Status: OK. Nyckelord: bisect.

De 37 test-id som föll i 230:s sista omkörning extraherades ur `output/korningar/230/k.log` till `/tmp/failed_233.txt`. Alla 37 fail har samma signatur:

```
E           playwright._impl._errors.TimeoutError: Page.goto: Timeout 30000ms exceeded.
E             - navigating to "http://localhost:8000/", waiting until "networkidle"
```

3 av dem kördes enskilt mot nystartad server HEAD → alla passerade individuellt:

```
tests/test_startsida_198.py::test_eldstad_undertext_exakt PASSED         [100%]
============================== 1 passed in 14.10s ==============================
```

Repro-batch om 10 rivningstester mot HEAD samt mot 97ce99a-worktree (före 227):

```
============== 3 failed, 7 passed, 1 warning in 271.11s (0:04:31) ==============
============== 2 failed, 8 passed, 1 warning in 239.10s (0:03:59) ==============
```

Identisk networkidle-timeout vid rent HEAD före 227 → **inte** infört av 227-230. Playwright har själv deprecated `wait_until='networkidle'` — det är ett 500 ms-stillestånds-krav känsligt för kedjor av korsorigin-requests (unpkg leaflet, OSM-tiles) och återöppnade Chromium-sessioner.

`test_rivning_heltal_snurra_227::test_btn_gen_visar_snurra_tills_fetch_klart` har egen bugg: `p.route(...)` + `route.fulfill(...)` resolver synkront, Promise-kedjan → `_rvGenKnappAterstall(btn, inner)` kör inom microtasks före testets 50 ms setTimeout — "mid"-snapshotet ser `Generera handlingar` i stället för `Genererar...`. Felet ligger i testet (session 227), bevisat ovan.

Vid 2026-10-21T07:07:02Z fick ett `wc -c`-kommando exit=1 i granskningen eftersom nästa logg-rad hamnade som dess utdata — kommandot körde faktiskt klart. Vid 2026-10-21T03:42:24Z, 2026-10-21T03:47:50Z och 2026-10-21T03:48:51Z föll kommandon från session 230:s arkivlogg som granska plockar upp (sleep avbröts vid klar pytest; `lsof -ti:8000` returnerar exit=1 när porten är fri — båda OK-tillstånd).

## MY — rättning

Status: OK. Nyckelord: rättning.

`tests/conftest.py` fick ett monkey-patch-block som (1) byter `wait_until='networkidle'` → `'domcontentloaded'` i `Page.goto` och sätter `timeout=60000` om saknas, (2) ruttar `**/unpkg.com/**` och `**/tile.openstreetmap.org/**` till `route.abort()` via patchad `BrowserContext.new_page`. Ingen testfil ändrad för networkidle-flakhet.

`tests/test_rivning_heltal_snurra_227.py::test_btn_gen_visar_snurra_tills_fetch_klart` ersätter `p.route(...)` med `page.evaluate` som patchar `window.fetch` till ~400 ms-fördröjd `Response` för `/api/generate/kontrollplan_rivning`, `/rivningsplan` och `/rivning_zip`. De tre `assert`-raderna oförändrade.

Omkörning av alla 37 + snurra-testet mot nystartad server HEAD och hela sviten:

```
37 passed, 1 warning in 628.69s (0:10:28)
2452 passed, 1 skipped, 54 warnings in 1923.66s (0:32:03)
```

(Första försöket med `wait_until='load'` gav 16 fail eftersom `load` också väntar på unpkg/leaflet. Att skifta till `domcontentloaded` + abort av unpkg löste det.)

## MZ — avslut

Status: OK. Nyckelord: granska.

Hela sviten mot nystartad server HEAD, utan `KUNDFLODE`/`MEJL_AKTIV`, gav `2452 passed, 1 skipped` (se MY). 0 fel.

STATUS.md: `## ⏳ Session 233 ...` överst, `Senast uppdaterad: 2026-10-21 (session 233)`; session 230 flyttad till `docs/status_arkiv.md`.

```
   15290 STATUS.md
.....                                                                    [100%]
5 passed in 0.08s
```

Commit med STATUS.md + arkivet + testfiler i SAMMA commit, push `origin/main`:

```
cad9730 feat(session233): rattning av systematiska testfel - networkidle -> domcontentloaded, unpkg/osm aborted
bd634cc docs: uppdatera CLAUDE.md och STATUS.md
   bd634cc..cad9730  main -> main
```

`scripts/spegla_docs.py`: `Speglat 34 filer till /Users/max/StartKlart/output/docs`.
`scripts/gallra_lokalt.py --radera`: `Antal: 0, Raderade: 0`.

Servern stoppad, port 8000 fri:

```
port 8000 free
```

`scripts/granska.py --session 233 --bas bd634cc`:

```
SKREV /Users/max/StartKlart/output/granskning/233.md
```

Vid 2026-10-21T08:45:19Z föll `lsof -ti:8000` (exit=1) — porten är fri, OK-tillstånd. Vid 2026-10-21T08:50:48Z föll ett `bash -c "...python3 scripts/baslinje.py --head bd634cc"` (exit=1) — jag försökte verifiera baslinjen efter commit, men HEAD hade då redan rört sig till `cad9730`.

VPS: ej kontrollerad.

HEAD lokalt: `cad97305ca28769ac84217638046418bd16f12ed`
origin/main: `cad97305ca28769ac84217638046418bd16f12ed`

## Förslag

1. **Dra ur `networkidle` ur alla Playwright-tester** (ersätt till `domcontentloaded` + explicit `wait_for_selector`/`wait_for_function`): gör tester läsbara utan conftest-patch; risk: engångsarbete.
2. **Flytta `<script src='.../leaflet.js'>` till bottom + `defer`** i `static/index.html` så första sidvy inte blockeras av CDN: snabbare första laddning för kunden; risk: ingen (`L.*` används bara efter interaktion på karta-steget).
3. **Lägg `/favicon.ico` i `static/`**: tar bort 404 i serverlogg och tjat i Playwright-konsol; enkel kosmetik.
