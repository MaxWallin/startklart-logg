# Avslutsrapport Session 509 (2026-11-12) — Test 416 och karttester

Spec: `output/spec/509_test416_karttester.md` (3181 B). HEAD vid start lokalt = origin/main = `515aed658a33690956bde286f4cbc5d9fe2560f7`. Pa main, ingen deploy.

## AAU — test_rattning_416

Status: OK. Nyckelord: per blad.

`tests/test_rattning_416.py` (tillatna testandringar per spec): `_las_fasad_text` ersatt med `_las_fasad_sidor` som returnerar listan per sida ur `fasadritning_1.pdf`. `test_route_fasadritning_titelruta_har_taby_kommun_exakt_en_gang` bytt namn till `test_route_fasadritning_titelruta_har_taby_kommun_en_gang_per_blad` (per specens tillatelse: `exakt_en_gang` → `en_gang_per_blad`). Asserten `text.count('kommun') == 1` pa hela dokumentet ersatt med per-blad-assert `text.count('Taby kommun') == 1` + `'Taby kommun kommun' not in text` for bada bladen; `len(sidor) == 2` sakrar att det ar 2 blad. `test_route_fasadritning_visar_vagghojd_2_7_m` laser nu bara blad 1 (`sidor[0]`) och assertar `'Takfot 2,70 m' in blad1` + `'Takfot 2,60 m' not in blad1` — det nya formatet skriver takfotshojden som `Takfot X,XX m` i stallet for `Vagg X,X m`, se `startklart/generators/fasadritning.py:226`. Inga andra tester rorda.

Korning `pytest tests/test_rattning_416.py tests/test_fasadritning_tva_blad_501.py tests/test_docs_storlek.py`:

```
tests/test_rattning_416.py ss..                                          [ 11%]
tests/test_fasadritning_tva_blad_501.py ...........................     [ 86%]
tests/test_docs_storlek.py .....                                         [100%]

================== 34 passed, 2 skipped, 6 warnings in 50.11s ==================
```

0 failed. De 2 skipped ar Playwright-testen `test_nockhojd_*` som kraver localhost:8000 + playwright; samma skip som fore andringen.

## AAV — karttester pa nystartad Mac

Status: STOPP (rattning utan Maxs godkannande forbjuden). Nyckelord: karttester.

Internet verifierat i testwebblasaren fore kornig (Playwright chromium mot `https://service.taby.se`):

```
STATUS 200
```

Standardserver startad, sedan omstartad med `KUNDFLODE=1` for `test_skorstenar_ofiltrerade_500.py`. Tabell test x utfall (3 koringar vardera, HEAD `515aed6`):

| Test | KUNDFLODE | Utfall |
|------|-----------|--------|
| `tests/test_byggval_272.py::test_kartan_har_polygoner_pa_iphone_390` | standard | 0/3 passed, 3/3 failed |
| `tests/test_karta_byggnader_255.py::test_karta_byggnader_antal_och_farger` | standard | 0/3 passed, 3/3 failed |
| `tests/test_etiketter_overlapp_362.py::test_dator_mitt_visar_innervagg_ingen_overlap` | standard | 2/3 passed, 1/3 failed (flaky) |
| `tests/test_skorstenar_ofiltrerade_500.py` (hela filen, 12 tester) | =1 | 36/36 passed (12 per koring x 3) |

Ravdata per failen pa `test_byggval_272::test_kartan_har_polygoner_pa_iphone_390`:

```
E       AssertionError: invalidateSize kordes ej
E       assert 0 >= 1

tests/test_byggval_272.py:174: AssertionError
```

Omkorning i worktree `output/wt509` pa `25be524` (fore Leaflet-bytet 506) — samma tre forsta tester 3 ganger vardera:

```
tests/test_byggval_272.py .                                              [100%]
============================== 1 passed in 14.14s ==============================
tests/test_byggval_272.py .                                              [100%]
============================== 1 passed in 14.03s ==============================
tests/test_byggval_272.py .                                              [100%]
============================== 1 passed in 14.04s ==============================

tests/test_karta_byggnader_255.py .                                      [100%]
============================== 1 passed in 13.88s ==============================
tests/test_karta_byggnader_255.py .                                      [100%]
============================== 1 passed in 13.81s ==============================
tests/test_karta_byggnader_255.py .                                      [100%]
============================== 1 passed in 13.85s ==============================

tests/test_etiketter_overlapp_362.py .                                   [100%]
============================== 1 passed in 13.01s ==============================
tests/test_etiketter_overlapp_362.py .                                   [100%]
============================== 1 passed in 12.98s ==============================
tests/test_etiketter_overlapp_362.py .                                   [100%]
============================== 1 passed in 13.04s ==============================
```

Alla tre tester 3/3 PASS pa `25be524`. Falljakt pekar entydigt pa commit 506 (`af6d158`) som andrade `static/index.html` till att ladda Leaflet lokalt `/static/vendor/leaflet/1.9.4/leaflet.js` (synkron script-tag) i stallet for `https://unpkg.com/leaflet@1.9.4/dist/leaflet.js`.

Rotorsak: testerna installerar `window.L = <mock>` via `p.add_init_script(_MOCK_L)` (`tests/test_byggval_272.py:52-82` och `tests/test_karta_byggnader_255.py:91-143`) som laggs INNAN sidscripten korts. Den lokala leaflet.js laddar synkront direkt efterat och skriver over mocken, sa `window._invLog` / `window._polyLog` forblir tomma. Pa `25be524` nadde `unpkg.com`-begaran aldrig fram tillrackligt snabbt (eller blockades under sviten som tar ner webblasarnas internet) och mocken behols.

Inget av de tre fallande testen har `p.route('**/unpkg.com/**', ...)` eller motsvarande mock mot vendor-sokvagen. Specens tillatelse 'ratta i testets mock bara om mocken pekar pa unpkg' galler alltsa inte. Rattning i `static/` skulle brotta ned produktionens Leaflet-laddning. Per spec: `testandring utover 416 = STOPP och redovisa, fraga Max` — ingen rattning gjord. Fraga Max.

## AAW — avslut

Status: OK. Nyckelord: granska.

STATUS.md uppdaterad: '## Session 509 (2026-11-12) — Test 416 och karttester' overst, 'Senast uppdaterad: 2026-11-12 (session 509)'. Session 505c flyttad till `docs/status_arkiv.md`. Storlek:

```
   16388 STATUS.md
```

`test_docs_storlek`:

```
tests/test_docs_storlek.py .....                                         [100%]
============================== 5 passed in 0.14s ===============================
```

Commit och push pa main:

```
[main 054063f] 509: test_rattning_416 till nya fasadformatet (per blad), karttester kartlagda
 3 files changed, 30 insertions(+), 21 deletions(-)

To https://github.com/MaxWallin/StartKlart.git
   515aed6..054063f  main -> main
```

Spegla docs:

```
Speglat 37 filer till /Users/max/StartKlart/output/docs
```

Servern stoppad:

```
stoppad
```

Worktree borttagen:

```
/Users/max/StartKlart  515aed6 [main]
```

Granska:

```
SKREV /Users/max/StartKlart/output/granskning/509.md
```

`output/granskning/509.md` noterar 3/3 fallna for `test_karta_byggnader_255`, 2/3 fallna for `test_byggval_272` (en korning var `-v`, en utan), 1/3 fallna for `test_etiketter_overlapp_362`. Inga produktionskommandon, inga sakerhetsrelaterade fallna kommandon. granska

## Forslag

- Lag `p.route('**/vendor/leaflet/**', lambda r: r.abort())` i `_blockera_externa`-liknande block i de tre karttesterna (byggval_272, karta_byggnader_255, etiketter_overlapp_362), analogt med hur `test_rattning_416._blockera_externa` redan blockar `**/unpkg.com/**`. Da aterfar mocken `window.L` kontroll och testerna blir deterministiska oavsett natverk eller leaflet-laddningssatt. Ar en testandring utover 416 — krav Maxs godkannande.
- Alternativt: lagg till en `?playwright=1`-flagga i `static/index.html` som hoppar over leaflet-script-taggen. Mer invasivt i produkten.
- `test_etiketter_overlapp_362::test_dator_mitt_visar_innervagg_ingen_overlap` ar flaky aven pa 25be524 (2/3 pa HEAD, 3/3 pa 25be524 i den har omgangen). Overvag ett `wait_for_function` innan assert for att undvika race.

## HEAD

- Lokalt: `054063fdb4bbac7fc436caadaf94c895eacbe26a`
- origin/main: `054063fdb4bbac7fc436caadaf94c895eacbe26a`
- VPS: ej kontrollerad.
