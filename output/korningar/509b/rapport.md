# Session 509b — Avslutsrapport

Spec: `output/spec/509b_karttester_vendor.md` (2206 B). HEAD vid start lokalt = origin/main = `054063fdb4bbac7fc436caadaf94c895eacbe26a`.

## AAX — ändring och test

**Status: OK**

Grep i de tre tillåtna filerna (`add_init_script|window.L|unpkg|route(`):

```
tests/test_byggval_272.py:
56:window.L = {
121:        p.add_init_script(_MOCK_L)
122:        p.route('**/fastighet/search', lambda r: r.fulfill(
125:        p.route('**/ortofoto*', lambda r: r.fulfill(

tests/test_karta_byggnader_255.py:
94:window.L = {
183:        p.route('**/fastighet/search', lambda r: r.fulfill(
186:        p.route('**/ortofoto*', lambda r: r.fulfill(
189:        p.add_init_script(_MOCK_L)

tests/test_etiketter_overlapp_362.py:
50:    p.route('**/api/mejl/status', lambda route: route.fulfill(
```

`test_etiketter_overlapp_362.py` har INGEN `window.L`-mock → rörs inte per spec ("test_etiketter_overlapp_362 rors bara om den har window.L-mock").

Ändringen: en rad `p.route('**/static/vendor/leaflet/**', lambda r: r.abort())` i:
- `tests/test_byggval_272.py` direkt före `p.add_init_script(_MOCK_L)` (bredvid befintlig blockering/mock).
- `tests/test_karta_byggnader_255.py` direkt efter `p = ctx.new_page()` och före första `route(...)` (bredvid befintlig blockering/mock).

Inga förväntningar, timeouts eller asserts ändrade. Inget i `static/` eller `startklart/` rört.

Tabell test × utfall (3 körningar var, standardserver, HEAD `054063f`):

| Test | Run 1 | Run 2 | Run 3 | Resultat |
|------|-------|-------|-------|----------|
| test_byggval_272 (hela filen, 4 tester) | 4 passed in 39.40s | 4 passed in 27.78s | 4 passed in 27.78s | 3/3 PASS, 0 failed |
| test_karta_byggnader_255 (hela filen, 4 tester) | 4 passed in 13.86s | 4 passed in 13.80s | 4 passed in 13.79s | 3/3 PASS, 0 failed |
| test_etiketter_overlapp_362 (hela filen, 4 tester) | 4 passed in 51.33s | 1 failed (`test_iphone_inzoomat_vast_visar_innervagg`) in 51.49s | 4 passed in 51.35s | 2/3 (instabil även före 506 per spec) |

Rå utdata run 3 av vardera:

```
tests/test_byggval_272.py: ....    [100%]
4 passed in 27.78s

tests/test_karta_byggnader_255.py: ....    [100%]
4 passed in 13.79s

tests/test_etiketter_overlapp_362.py: ....    [100%]
4 passed in 51.35s
```

Extra körningar:

```
pytest tests/test_leaflet_lokal_506.py tests/test_frontend_kontrakt.py tests/test_docs_storlek.py
...................    [100%]
19 passed in 15.54s
```

Nyckelord: vendor.

## AAY — avslut

**Status: OK**

- STATUS.md: `## Session 509b (2026-11-12) — Karttester och vendor-Leaflet` överst; "Senast uppdaterad: 2026-11-12 (session 509b)"; Session 505b flyttad till `docs/status_arkiv.md` överst (direkt efter rubriken, före 505c).
- STATUS.md storlek: 14622 B (< 20000 B).
- `pytest tests/test_docs_storlek.py`: `5 passed in 0.12s`.
- Server stoppad: `bash scripts/server.sh stop` (tyst, OK).
- `python3 scripts/spegla_docs.py`: `Speglat 37 filer till /Users/max/StartKlart/output/docs`.
- Commit `29f333a` på main: "509b: blockera /static/vendor/leaflet i karttester sa window.L-mock galler". `git push origin main`: `054063f..29f333a  main -> main`.
- `python3 scripts/granska.py --session 509b --bas 054063fdb4bbac7fc436caadaf94c895eacbe26a`: `SKREV /Users/max/StartKlart/output/granskning/509b.md`.

Nyckelord: granska.

## Förslag

- 272 och 255 är nu robusta mot vendor-Leaflet. 362 kvarstår instabil även efter denna ändring (1/3 failed i AAX run 2) — samma flakiness som noterades i 509 AAV ("instabil aven fore 506"). Det kan vara värt en egen session att utreda `test_iphone_inzoomat_vast_visar_innervagg`:s intermittens isolerat.
- `tests/test_etiketter_overlapp_362.py` har ingen `window.L`-mock och berörs inte av Leaflet-bytet; dess instabilitet ligger någon annanstans (troligen etikett-/layoutrelaterad timing vid iPhone-viewport). Rotorsak bör sökas i etikettlogiken, inte i vendor-laddningen.

## HEAD

- HEAD lokalt: `29f333a1b2103045bb246ecf29a4e120b0c2b536`
- origin/main: `29f333a1b2103045bb246ecf29a4e120b0c2b536`
- VPS: ej kontrollerad.
