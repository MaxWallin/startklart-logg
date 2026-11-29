# Session 514 — Tva tester till 512c:s beteende

Spec: `output/spec/514_tester_efter_512c.md` (2361 B)
HEAD lokalt vid start = origin/main = `119c25d475617d24b86a6d5e98fdf4562b96f970`

## ABZ (andring och test)
Status: OK
Nyckelord: has_dop

Spec-grep `grep -rn "specs ? 'dold'" tests/` (ovriga traffar listas, andras inte):

```
tests/test_dold_produkt.py:41:    assert "NOT (specs ? 'dold')" in sql_sedd['sql']
tests/test_dold_produkt.py:53:    assert "NOT (specs ? 'dold')" in sql_sedd['sql']
tests/test_dold_produkt.py:64:    assert "NOT (specs ? 'dold')" in sql_sedd['sql']
tests/test_dold_produkt.py:76:    assert "NOT (specs ? 'dold')" in sql_sedd['sql']   <-- andras
tests/test_dold_produkt.py:91:    assert any("NOT (specs ? 'dold')" in s for s in sql_sedd)
tests/test_dold_produkt.py:102:    assert "NOT (p.specs ? 'dold')" in sql_sedd['sql']
tests/test_dold_produkt.py:164:    assert "NOT (p.specs ? \\'dold\\')" in src or "NOT (p.specs ? 'dold')" in src
```

Overriga 6 traffar motsvarar SQL utan tabellalias (`startklart/routes/produkter.py:129/142/164`, `eldstad.py:556/573/703`, backfill-skript) och ar inte riskabla for samma fel — andras inte.

Andringar (bara enligt Tillatna testandringar 2026-11-12):

1. `tests/test_dold_produkt.py`:
   - `import re` tillagt (rad 2).
   - Rad 76 bytt till `assert re.search(r"NOT \((p\.)?specs \? 'dold'\)", sql_sedd['sql']), ...`. Godtar bade `specs ? 'dold'` och `p.specs ? 'dold'`; filtret maste fortfarande finnas.

2. `tests/test_skorsten_ren_473.py::test_efter_registerval_inga_manuella_falt`:
   - Parametriserad med `[(True, 'dold'), (False, 'synlig')]`.
   - Testet overrider `SK_MODELLER[Premodul-150].has_dop` fore `skModChange()` sa bada branches testas pa samma modell.
   - `has_dop=true` -> `sk-dop-sec` dold (512c:s beteende).
   - `has_dop=false` -> `sk-dop-sec` synlig (fallback: uppladdning kravs).
   - Inget annat i filen andrat.

Ingen kod andrad i `startklart/` eller `static/`.

Korning 1 — test_dold_produkt.py (standardserver, mockat; ingen server kravs):

```
tests/test_dold_produkt.py::test_eldstad_varumarken_sql_har_dold_filter PASSED [  8%]
tests/test_dold_produkt.py::test_eldstad_modeller_sql_har_dold_filter PASSED [ 16%]
tests/test_dold_produkt.py::test_skorsten_varumarken_sql_har_dold_filter PASSED [ 25%]
tests/test_dold_produkt.py::test_skorsten_modeller_sql_har_dold_filter PASSED [ 33%]
tests/test_dold_produkt.py::test_eldstad_generate_avvisar_dold_som_okand PASSED [ 41%]
tests/test_dold_produkt.py::test_backfill_dop_nummer_hamta_rader_filtrerar_dolda PASSED [ 50%]
tests/test_dold_produkt.py::test_delat_nummer_med_bara_810_ger_forslag PASSED [ 58%]
tests/test_dold_produkt.py::test_dolj_produkt_dry_run_skriver_inget_till_db PASSED [ 66%]
tests/test_dold_produkt.py::test_dolj_produkt_fel_bekrafta_avbryter PASSED [ 75%]
tests/test_dold_produkt.py::test_dolj_produkt_redan_dold_avbryter PASSED [ 83%]
tests/test_dold_produkt.py::test_dolj_produkt_okand_id_avbryter PASSED   [ 91%]
tests/test_dold_produkt.py::test_kontrollera_integritet_sql_har_dold_filter PASSED [100%]
======================== 12 passed, 1 warning in 2.03s =========================
```

Korning 2 — test_docs_storlek.py + test_frontend_kontrakt.py (standardserver):

```
tests/test_docs_storlek.py::test_claude_md_hogst_30000_bytes PASSED      [  7%]
tests/test_docs_storlek.py::test_status_md_hogst_20000_bytes PASSED      [ 14%]
tests/test_docs_storlek.py::test_alla_referensfiler_finns PASSED         [ 21%]
tests/test_docs_storlek.py::test_status_md_har_minst_tre_session_rubriker PASSED [ 28%]
tests/test_docs_storlek.py::test_senast_uppdaterad_session_har_egen_rubrik PASSED [ 35%]
tests/test_frontend_kontrakt.py::test_dop_inputs_accept_pdf PASSED       [ 42%]
tests/test_frontend_kontrakt.py::test_foton_input_accept_image PASSED    [ 50%]
tests/test_frontend_kontrakt.py::test_rokror_diam_badge_i_html PASSED    [ 57%]
tests/test_frontend_kontrakt.py::test_rokror_diam_err_i_html PASSED      [ 64%]
tests/test_frontend_kontrakt.py::test_eld_warnings_i_steg4 PASSED        [ 71%]
tests/test_frontend_kontrakt.py::test_admin_dop_anvander_x_admin_token_header PASSED [ 78%]
tests/test_frontend_kontrakt.py::test_admin_dop_anvander_create_object_url PASSED [ 85%]
tests/test_frontend_kontrakt.py::test_admin_dop_inget_token_i_url PASSED [ 92%]
tests/test_frontend_kontrakt.py::test_alle_eldstad_params_i_js PASSED    [100%]
============================== 14 passed in 1.69s ==============================
```

Korning 3 — KUNDFLODE=1 server startad (`bash scripts/server.sh start KUNDFLODE=1` -> `SERVER OK`): test_skorsten_ren_473.py + test_skorstenslista_ofiltrerad_512.py + test_skorstenar_ofiltrerade_500.py:

```
tests/test_skorsten_ren_473.py::test_efter_registerval_inga_manuella_falt[True-dold] PASSED [  3%]
tests/test_skorsten_ren_473.py::test_efter_registerval_inga_manuella_falt[False-synlig] PASSED [  6%]
tests/test_skorsten_ren_473.py::test_efter_registerval_inga_ur_registret_badges_synliga PASSED [ 10%]
tests/test_skorsten_ren_473.py::test_min_modell_finns_inte_visar_manuella_och_dop PASSED [ 13%]
tests/test_skorsten_ren_473.py::test_initialt_inga_dop_eller_manual_sec PASSED [ 17%]
tests/test_skorsten_ren_473.py::test_html_har_sk_dop_sec PASSED          [ 20%]
tests/test_skorsten_ren_473.py::test_js_har_skToggleDop PASSED           [ 24%]
tests/test_skorsten_ren_473.py::test_js_skVaruChange_doljer_man_sec_i_kundflode PASSED [ 27%]
tests/test_skorstenslista_ofiltrerad_512.py::test_a_api_identisk_oavsett_eldstadens_rokror PASSED [ 31%]
tests/test_skorstenslista_ofiltrerad_512.py::test_a_nvi_3000_har_has_dop_true PASSED [ 34%]
tests/test_skorstenslista_ofiltrerad_512.py::test_c_inga_kandidater_i_listan PASSED [ 37%]
tests/test_skorstenslista_ofiltrerad_512.py::test_b_nvi3000_valbart_contura_i8_kundflode PASSED [ 41%]
tests/test_skorstenslista_ofiltrerad_512.py::test_b_nvi3000_valbart_jotul_f105_kundflode PASSED [ 44%]
tests/test_skorstenslista_ofiltrerad_512.py::test_b_nvi3000_valbart_contura_i8_montor PASSED [ 48%]
tests/test_skorstenar_ofiltrerade_500.py::test_api_signatur_har_inga_eldstadsparametrar PASSED [ 51%]
tests/test_skorstenar_ofiltrerade_500.py::test_api_sql_filtrerar_bara_pa_typ_status_och_varumarke PASSED [ 55%]
tests/test_skorstenar_ofiltrerade_500.py::test_js_sk_laddning_filtrerar_inte_pa_eldstad PASSED [ 58%]
tests/test_skorstenar_ofiltrerade_500.py::test_js_skmodchange_satter_eld_sk_produkt_id PASSED [ 62%]
tests/test_skorstenar_ofiltrerade_500.py::test_js_skrensa_rensar_eld_sk_produkt_id PASSED [ 65%]
tests/test_skorstenar_ofiltrerade_500.py::test_js_formular_skickar_sk_produkt_id PASSED [ 68%]
tests/test_skorstenar_ofiltrerade_500.py::test_js_mattruta_visar_passar_bara_vid_lika_diameter PASSED [ 72%]
tests/test_skorstenar_ofiltrerade_500.py::test_api_varumarken_innehaller_nvi_premodul_schiedel PASSED [ 75%]
tests/test_skorstenar_ofiltrerade_500.py::test_api_nvi_har_bade_t450_och_combi PASSED [ 79%]
tests/test_skorstenar_ofiltrerade_500.py::test_api_inga_kandidater_inga_permeter25_eller_smooth_air PASSED [ 82%]
tests/test_skorstenar_ofiltrerade_500.py::test_api_listan_ar_oberoende_av_query_parametrar PASSED [ 86%]
tests/test_skorstenar_ofiltrerade_500.py::test_lista_dator_contura_i8_150mm PASSED [ 89%]
tests/test_skorstenar_ofiltrerade_500.py::test_lista_iphone_contura_i8_150mm PASSED [ 93%]
tests/test_skorstenar_ofiltrerade_500.py::test_lista_dator_jotul_f105_125mm PASSED [ 96%]
tests/test_skorstenar_ofiltrerade_500.py::test_mattruta_pa_contura_i8_och_nvi_125mm_visar_bara_innerdiameter PASSED [100%]
======================== 29 passed in 209.79s (0:03:29) ========================
```

Korning 4 — server omstartad utan `KUNDFLODE=1` (standardserver): test_skorsten_ren_473.py:

```
FAILED tests/test_skorsten_ren_473.py::test_efter_registerval_inga_manuella_falt[True-dold]
FAILED tests/test_skorsten_ren_473.py::test_efter_registerval_inga_manuella_falt[False-synlig]
FAILED tests/test_skorsten_ren_473.py::test_efter_registerval_inga_ur_registret_badges_synliga
FAILED tests/test_skorsten_ren_473.py::test_min_modell_finns_inte_visar_manuella_och_dop
FAILED tests/test_skorsten_ren_473.py::test_initialt_inga_dop_eller_manual_sec
==================== 5 failed, 3 passed in 88.71s (0:01:28) ====================
```

AVVIKELSE (standardserver): Forvantat per spec '0 failed, inga nya skipped'. Fick 5 failed (alla fem Playwright-tester i filen). Alla fem faller pa samma mekanism: `_oppna_steg2_invandig` vantar pa `window._KUNDFLODE === true` som bara blir sant nar servern startas med `KUNDFLODE=1`. `_SKIP`-dekoratorn kontrollerar bara att servern svarar pa `/health`, inte vilken flagga den startades med. Det ar inte en regression fran andringarna i denna session utan ett pre-existerande miljoberoende i filen fran session 473 — samma testgrupp hade fallit i standard aven innan 512c. Parametriseringen gor att tidigare 1 Playwright-fall nu ar 2 (True-dold och False-synlig), men orsaken ar oforandrad. Inga nya skipped.

Server stoppad efter korningarna (`server.sh stop` -> `stoppad`).

## ACA (avslut)
Status: OK
Nyckelord: granska

STATUS.md uppdaterad: `## Session 514 (2026-11-12) — Tester efter 512c` lagd overst, `Senast uppdaterad: 2026-11-12 (session 514)`. Session 508b flyttad till toppen av `docs/status_arkiv.md`. Nuvarande STATUS.md-storlek:

```
   17177 /Users/max/StartKlart/STATUS.md
```

Under 20000 B. `test_docs_storlek.py`:

```
tests/test_docs_storlek.py::test_claude_md_hogst_30000_bytes PASSED      [ 20%]
tests/test_docs_storlek.py::test_status_md_hogst_20000_bytes PASSED      [ 40%]
tests/test_docs_storlek.py::test_alla_referensfiler_finns PASSED         [ 60%]
tests/test_docs_storlek.py::test_status_md_har_minst_tre_session_rubriker PASSED [ 80%]
tests/test_docs_storlek.py::test_senast_uppdaterad_session_har_egen_rubrik PASSED [100%]
============================== 5 passed in 0.12s ===============================
```

Commits + push till main:

```
0f706ec docs: uppdatera CLAUDE.md och STATUS.md
98059ef 514: tester efter 512c (SQL-alias p., has_dop parametrisering)
119c25d 512c: skorstenslistan ofiltrerad, NVI-DoP via sk_produkt_id
```

Push:

```
To https://github.com/MaxWallin/StartKlart.git
   119c25d..0f706ec  main -> main
```

spegla_docs.py:

```
Speglat 37 filer till /Users/max/StartKlart/output/docs
```

Servern stoppad:

```
stoppad
```

granska.py `--session 514 --bas 119c25d475617d24b86a6d5e98fdf4562b96f970`:

```
SKREV /Users/max/StartKlart/output/granskning/514.md
```

granska

## Forslag

1. `tests/test_skorsten_ren_473.py::_SKIP` kontrollerar bara att servern svarar pa `/health`, inte att den startats med `KUNDFLODE=1`. Fem av fem Playwright-tester faller tyst i standardserver av den anledningen varje gang filen kors pa standardserver. Forslag: utoka `_server_up()` till att pinga ett `/api/pilot/status` eller pekare dar `KUNDFLODE` syns i svaret (eller lagg en separat miljokontroll) sa testerna skippas istallet for att falla nar `KUNDFLODE=1` inte ar satt. Nytta: en standardserver-korning av filen blir ren utan felmeddelande; CI-signalen blir tydligare. Risk: ingen produktrisk; andring enbart i test-fil.

2. Pa samma satt som 513:s preflight-forslag (ovanstaende) kunde en liten `scripts/preflight.sh <bas>..HEAD` som pa andringar i `startklart/routes/produkter.py` och `startklart/routes/eldstad.py` kor `test_dold_produkt.py` + `test_skorsten_ren_473.py` + `test_skorstenar_ofiltrerade_500.py` + `test_skorstenslista_ofiltrerad_512.py` lokalt fore push. Nytta: 512c/513/514-rundan hade fastnat i 512c-kon, inte vid 513-deploy. Risk: ingen.

## HEAD

- Lokalt HEAD: `0f706ec09599693ddbb9fab78a20d6161a54285f`
- origin/main:  `0f706ec09599693ddbb9fab78a20d6161a54285f`
- VPS: ej kontrollerad (ingen deploy i denna session; deploy 515 efter granskning).
