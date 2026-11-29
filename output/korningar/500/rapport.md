# Session 500 — Skorstenar visas oavsett eldstad (rapport)

Spec: `output/spec/500_skorstenar_ofiltrerade.md` (3633 B).
Bas: `81c7f6df6dd79e195e78587649ac8c8a67a40c55` (lokal = origin/main vid start).

## ZI — kartlaggning, orsak

Status: OK. Nyckelord: BASLINJE.

HEAD vid start:
```
81c7f6df6dd79e195e78587649ac8c8a67a40c55   (HEAD)
81c7f6df6dd79e195e78587649ac8c8a67a40c55   (origin/main)
```

Server `startklart/routes/produkter.py`:
```
158:@router.get('/skorsten/varumarken')
159:def get_skorsten_varumarken():
160:    rows = _safe_db_query(
161:        "SELECT DISTINCT varumarke FROM produkt"
162:        " WHERE typ = 'skorsten' AND status = 'verifierad'"
163:        " AND NOT (specs ? 'dold')"
164:        " ORDER BY varumarke"
165:    )
169:@router.get('/skorsten/modeller')
170:def get_skorsten_modeller(varumarke: str = Query(...)):
171:    rows = _safe_db_query(
172:        'SELECT id::text, varumarke, tillverkare, modell, en_standard, specs'
173:        " FROM produkt"
174:        " WHERE varumarke = %s AND typ = 'skorsten' AND status = 'verifierad'"
175:        " AND NOT (specs ? 'dold')"
```

JS `static/js/eldstad.js`:
```
3610:function skLaddaVarumarken() {
3613:  fetch(API + '/api/produkter/skorsten/varumarken')
3637:function skVaruChange() {
3644:  fetch(API + '/api/produkter/skorsten/modeller?varumarke=' + encodeURIComponent(v))
3648:      SK_MODELLER = data.modeller || [];
3650:      SK_MODELLER.forEach(function(m) { ... });   // ingen .filter
3700:      led.push('innerdiameter ' + dStr + ' (passar eldstadens r\\u00f6kr\\u00f6r ' + Math.round(dRaw) + ' mm)');
```

Live-API mot localhost:8000 (KUNDFLODE=1):
```
GET /api/produkter/skorsten/varumarken
{"varumarken":["NVI","Premodul","Schiedel"]}

GET /api/produkter/skorsten/modeller?varumarke=NVI
NVI 3000 T450             (rokror_diameter_mm=125, EN 1856-1:2009)
NVI 3000 T450 Combi       (rokror_diameter_mm=125, EN 1856-1:2009)

GET /api/produkter/skorsten/modeller?varumarke=Premodul
130, 130 AIR, 150, 150 TL, 200, 200 AIR  (130/150/200 mm, alias ingar)

GET /api/produkter/skorsten/modeller?varumarke=Schiedel
PERMETER SMOOTH 130/150/160/180/200  (130-200 mm)
```

Reproduktion (eldstad | KUNDFLODE | varumarken | NVI 3000 synlig):

| eldstad                   | KUNDFLODE | varumarken              | NVI 3000 synlig |
|---------------------------|-----------|-------------------------|-----------------|
| Contura i8 (150 mm)       | 1         | NVI, Premodul, Schiedel | JA              |
| Jotul F 105 B (125 mm)    | 1         | NVI, Premodul, Schiedel | JA              |
| Contura i8 (150 mm)       | 0         | NVI, Premodul, Schiedel | JA              |
| Jotul F 105 B (125 mm)    | 0         | NVI, Premodul, Schiedel | JA              |

Konstaterad orsak: filtreringen pa eldstadens rokror/modell existerar inte i koden; API:et tar inte emot nagon eldstadsparameter, JS filtrerar inte SK_MODELLER. Ingen kodrad att ta bort.

Grep tests/ efter filtrering pa (sk-mod-sel, sk-brand, typ=skorsten, produkter): 16 filer, inget test asserterar att listan filtreras pa eldstadens diameter (kontrollerat: test_visa_skorsten_472, test_skorsten_ren_473, test_produkter_api behandlar bara lista-innehall). Ingen testandring kravs.

## ZJ — rattning

Status: OK. Nyckelord: verifierad.

Ingen kodrad borttagen (filter fanns inte). Ny regressionstest `tests/test_skorstenar_ofiltrerade_500.py` (12 testfunktioner) sakrar att filtret aldrig infors.

```
tests/test_skorstenar_ofiltrerade_500.py::test_api_signatur_har_inga_eldstadsparametrar PASSED
tests/test_skorstenar_ofiltrerade_500.py::test_api_sql_filtrerar_bara_pa_typ_status_och_varumarke PASSED
tests/test_skorstenar_ofiltrerade_500.py::test_js_sk_laddning_filtrerar_inte_pa_eldstad PASSED
tests/test_skorstenar_ofiltrerade_500.py::test_js_mattruta_visar_passar_bara_vid_lika_diameter PASSED
tests/test_skorstenar_ofiltrerade_500.py::test_api_varumarken_innehaller_nvi_premodul_schiedel PASSED
tests/test_skorstenar_ofiltrerade_500.py::test_api_nvi_har_bade_t450_och_combi PASSED
tests/test_skorstenar_ofiltrerade_500.py::test_api_inga_kandidater_inga_permeter25_eller_smooth_air PASSED
tests/test_skorstenar_ofiltrerade_500.py::test_api_listan_ar_oberoende_av_query_parametrar PASSED
tests/test_skorstenar_ofiltrerade_500.py::test_lista_dator_contura_i8_150mm PASSED
tests/test_skorstenar_ofiltrerade_500.py::test_lista_iphone_contura_i8_150mm PASSED
tests/test_skorstenar_ofiltrerade_500.py::test_lista_dator_jotul_f105_125mm PASSED
tests/test_skorstenar_ofiltrerade_500.py::test_mattruta_pa_contura_i8_och_nvi_125mm_visar_bara_innerdiameter PASSED
======================== 12 passed in 102.56s (0:01:42) ========================
```

Relaterade tester (test_frontend_kontrakt + test_regelgaranti_434 + test_docs_storlek + test_visa_skorsten_472 + test_skorsten_ren_473 + test_produkter_api):

```
================== 74 passed, 1 warning in 107.63s (0:01:47) ===================
```

Skarmdumpar av steg 2 (Contura i8 150 mm, invandig rokkanal, sk-varu-sel + sk-mod-sel utsträckta) sparade:
```
output/korningar/500/steg2_lista_dator.png    (1440 bred, listan visar NVI/Premodul/Schiedel + NVI 3000 T450 + Combi)
output/korningar/500/steg2_lista_iphone.png   (390 bred, samma lista)
```

`scripts/svit_kundflode.txt` kompletterad med `tests/test_skorstenar_ofiltrerade_500.py` (Playwright-del kraver kundflode).

## ZK — avslut

Status: OK. Nyckelord: granska.

STATUS.md: `## Session 500 (2026-11-11) — Skorstenar visas oavsett eldstad` overst, `Senast uppdaterad: 2026-11-11 (session 500)`. 497b flyttad till `docs/status_arkiv.md`. Storlek: 19134 B (< 20 000). Test:
```
tests/test_docs_storlek.py::test_claude_md_hogst_30000_bytes PASSED
tests/test_docs_storlek.py::test_status_md_hogst_20000_bytes PASSED
tests/test_docs_storlek.py::test_alla_referensfiler_finns PASSED
tests/test_docs_storlek.py::test_status_md_har_minst_tre_session_rubriker PASSED
tests/test_docs_storlek.py::test_senast_uppdaterad_session_har_egen_rubrik PASSED
============================== 5 passed in 0.14s ===============================
```

Commit + push:
```
[main 2dca965] 500: regressionstest for skorstenslistan (oavsett eldstad) + docs
 4 files changed, 363 insertions(+), 8 deletions(-)
 create mode 100644 tests/test_skorstenar_ofiltrerade_500.py
To https://github.com/MaxWallin/StartKlart.git
   81c7f6d..2dca965  main -> main
```

`python3 scripts/spegla_docs.py`:
```
Speglat 37 filer till /Users/max/StartKlart/output/docs
```

`bash scripts/server.sh status`:
```
stoppad
```

`python3 scripts/granska.py --session 500 --bas 81c7f6df6dd79e195e78587649ac8c8a67a40c55`:
```
SKREV /Users/max/StartKlart/output/granskning/500.md
```

## Forslag

- Playwright-testerna i `test_skorstenar_ofiltrerade_500.py::test_lista_*` (Playwright-delen) ar mycket starkt beroende av att Neon-databasen har NVI 3000 T450 + Combi verifierade. Om nagon verifieringsandring skulle avmarkera dem skulle testerna falla; overvag att i framtiden mocka ut `/api/produkter/skorsten/*` i de testerna for isolering, pa samma satt som `test_visa_skorsten_472.py`.
- Live-API-delen (`test_api_*` med `_server_up()`-skip) ger stark end-to-end-signal men hoppar utan lokal server. Ta med dem som opt-in i fas B i stallet for att forlita sig pa `_SKIP`.
- Ingen deploy behovs (ingen produktionskod har andrats).

## HEAD

```
HEAD lokalt:   2dca965a9c36daed27785f00dd3574c5ec9bd0dc
origin/main:   2dca965a9c36daed27785f00dd3574c5ec9bd0dc
VPS:           ej kontrollerad
```
