# Session 681 - Avslutsrapport

## BFI - klassning

Nyckelord: klassning

Status: OK

output/ko/680/ innehaller KLAR (jamte PAGAR); ingen STOPP-utlosning.

git status innan start:
```
On branch main
Your branch is up to date with 'origin/main'.
nothing to commit, working tree clean
```

git pull --ff-only:
```
From https://github.com/MaxWallin/StartKlart
 * branch            main       -> FETCH_HEAD
Already up to date.
```

Summa fas A: 68 failed (ur 'tail' pa fasA.log: `68 failed, 4412 passed, 10 skipped, 51 warnings in 1571.14s`).
Summa fas B1: 10 failed (`10 failed, 64 passed, 22 warnings in 117.19s`).
Summa fas B2: 0 failed (`2 passed in 9.33s`).
Totalt: 78 failed, varav 0 BETEENDE.

Alla 78 failar pa strangsokning i en kall-fil som laddats med open()/read_text()/Path - ingen page.*, expect_*, TimeoutError, TestClient/requests eller JS-fel i konsolen. Det enda testet som dekorerar sin kropp med Playwright (test_paket_a_466.py::test_payload_oforandrad...) failar i den efterfoljande open()-strangsokningen pa static/js/eldstad.js; browserdelen slutforde utan fel. test_dockerfile_python_306.py:8 lasar Dockerfile (inte static/js) och klassas som KALLKOD-ekvivalent eftersom BFJ 3 explicit planerar om forvantan.

Tabell (test-fil::test :: rad :: kategori):

| # | Test | Rad | Kategori |
|---|------|-----|----------|
| 1 | test_kartlagg_kommuner.py::test_las_kommuner_antal | 226 | KALLKOD (kommuner.js) |
| 2 | test_kartlagg_kommuner.py::test_las_kommuner_taby | 232 | KALLKOD |
| 3 | test_kartlagg_kommuner.py::test_las_kommuner_norrtalje | 238 | KALLKOD |
| 4 | test_frontend_sektioner.py::test_konstruktionshandling_dold_vid_latt_eldstad | 87 | KALLKOD (eldstad.js) |
| 5 | test_frontend_sektioner.py::test_konstruktionshandling_visas_vid_tung | 92 | KALLKOD |
| 6 | test_frontend_sektioner.py::test_konstruktionshandling_visas_vid_okand_vikt | 102 | KALLKOD |
| 7 | test_frontend_sektioner.py::test_konstruktionshandling_visas_vid_utanpaliggande | 107 | KALLKOD |
| 8 | test_frontend_sektioner.py::test_eldModChange_anropar_konstruktionshandling | 120 | KALLKOD |
| 9 | test_frontend_sektioner.py::test_eldUpdateRokkanal_anropar_konstruktionshandling | 129 | KALLKOD |
| 10 | test_frontend_sektioner.py::test_dropdown_eldstad_etikett_utan_en_standard_i_option_text | 144 | KALLKOD |
| 11 | test_kundguide_rivning_244.py::test_startsidekort_rivning_har_ny_text | 123 | KALLKOD (ui.js) |
| 12 | test_kundguide_rivning_244.py::test_startsidekort_eldstad_oforandrat | 134 | KALLKOD |
| 13 | test_fasad_nvi3000_408.py::test_js_sander_inte_skorsten_utan_justera | 155 | KALLKOD |
| 14 | test_rivning_varning_pilotruta_292.py::test_js_rivning_laser_saknade_handlingar | 88 | KALLKOD (rivning.js) |
| 15 | test_max_justeringar_273.py::test_td_komplement_byggval_icon_24 | 33 | KALLKOD (byggval.js) |
| 16 | test_max_justeringar_273.py::test_te_manual_rokror_toggle_finns | 60 | KALLKOD |
| 17 | test_max_justeringar_273.py::test_te_eldstad_js_har_korrekt_apply_falt_falseshow | 65 | KALLKOD |
| 18 | test_rivning_lista_293.py::test_js_har_filterfunktion_som_speglar_zip | 32 | KALLKOD |
| 19 | test_rivning_lista_293.py::test_js_dogenerate_satter_data_doc_attribut | 45 | KALLKOD |
| 20 | test_rivning_lista_293.py::test_js_dogenerate_kollar_r_ok_innan_klar | 51 | KALLKOD |
| 21 | test_rivning_lista_293.py::test_js_rvhamtazip_anropar_filter_fore_saknade | 57 | KALLKOD |
| 22 | test_rivning_materialsteg_237.py::test_hantering_forifylld_i_rivning_js | 130 | KALLKOD |
| 23 | test_steg4_rader_414.py::test_stavning_a_punkt_och_cc_i_js | 251 | KALLKOD |
| 24 | test_frontend_kontrakt.py::test_alle_eldstad_params_i_js | 114 | KALLKOD |
| 25 | test_faktaruta_rokror_387.py::test_h_faktaruta_bygger_rokror_rad | 290 | KALLKOD |
| 26 | test_regelgaranti_434.py::test_sparr1_inga_okanda_regelforekomster | 102 | KALLKOD (skannar static/js) |
| 27 | test_rivning_heltal_snurra_227.py::test_eldstad_alias_delegerar_till_delad | 56 | KALLKOD |
| 28 | test_rivning_heltal_snurra_227.py::test_rivning_js_byter_inner_till_spin_vid_generate | 102 | KALLKOD |
| 29 | test_visa_hamtade_470.py::test_js_etikett_har_unicode_escape | 63 | KALLKOD |
| 30 | test_visa_skorsten_472.py::test_js_las_rad_har_korrekta_etiketter_med_aao | 62 | KALLKOD |
| 31 | test_visa_skorsten_472.py::test_fasadsteget_las_rad_texter_oforandrade_i_js | 254 | KALLKOD |
| 32 | test_fasad_steg2.py::test_js_har_fd_append_for_falten | 84 | KALLKOD |
| 33 | test_gra_karta_263.py::test_js_har_rv_stil_gra | 102 | KALLKOD (map.js) |
| 34 | test_gra_karta_263.py::test_map_js_hint_text_byter_pa_kartbakgrund | 117 | KALLKOD |
| 35 | test_rivning_fotosteg_230.py::test_wizstep_loop_till_fem | 80 | KALLKOD (wizard.js) |
| 36 | test_rivning_fotosteg_230.py::test_btn_rv_next_visibilitet_fors_av_renderBedomning | 94 | KALLKOD |
| 37 | test_materialinventering_235.py::test_rivning_js_anropar_materialinventering | 156 | KALLKOD |
| 38 | test_innervagg_etikett_361.py::test_canvas_innerv_label_offset_fran_eldstad | 122 | KALLKOD |
| 39 | test_kh_kundflode_522.py::test_src_banner_text_och_src_sec_dold_i_kundflode | 179 | KALLKOD |
| 40 | test_kh_kundflode_522.py::test_c_kundflode_utan_vikt_banner_och_skarmbilder | 169 | KALLKOD (via helper) |
| 41 | test_ag2_pilotrutan.py::test_ag2_js_visar_eld_pilot_info_under_kundflode | 62 | KALLKOD |
| 42 | test_rivning_sista_sidan_250.py::test_format_zip_storlek_46000_byte_blir_46_kB | 32 | KALLKOD (via _las_formatfn) |
| 43 | test_rivning_sista_sidan_250.py::test_format_zip_storlek_stor_fil_fortfarande_mb | 32 | KALLKOD |
| 44 | test_rivning_karta_236.py::test_initmap_anropar_ortofoto_endpoint | 81 | KALLKOD |
| 45 | test_v6_du_texter.py::test_js_har_kundflode_swap_funktion | 85 | KALLKOD |
| 46 | test_vald_byggnad_647.py::test_eld_sel_sub_visar_byggnadsarea_efter_dot | 39 | KALLKOD |
| 47 | test_vald_byggnad_647.py::test_eldstad_js_rorer_inte_de_borttagna_raderna | 49 | KALLKOD |
| 48 | test_entreprenor_bara_namn_591.py::test_b_rensar_gamla_sparade_varden | 47 | KALLKOD |
| 49 | test_rivning_pilotruta_227.py::test_eldstad_js_fyller_och_visar_rv_pilot_info | 64 | KALLKOD |
| 50 | test_rivning_karta_238.py::test_initmap_har_en_zoomkontroll | 73 | KALLKOD |
| 51 | test_rivning_karta_238.py::test_rvhamta_ortofoto_satter_minzoom_maxbounds_setview | 94 | KALLKOD |
| 52 | test_byggval_272.py::test_map_js_anvander_byggvalrubrik_i_sbc_sub | 35 | KALLKOD |
| 53 | test_byggval_272.py::test_map_js_invalidatesize_fore_fitbounds | 43 | KALLKOD |
| 54 | test_rokror_0188_353.py::test_rokror_oanvanda_mapping_har_0188 | 137 | KALLKOD |
| 55 | test_karta_byggnader_255.py::test_map_js_har_stilkonstant_rv_stil | 50 | KALLKOD |
| 56 | test_karta_byggnader_255.py::test_map_js_bygger_halo_och_bldgs_lista | 72 | KALLKOD |
| 57 | test_karta_byggnader_255.py::test_map_js_hover_mouseout_vald_anvander_rv_stil | 80 | KALLKOD |
| 58 | test_rivning_area_449.py::test_f_map_js_fyller_rv_area_fran_vald_byggnad | 24 | KALLKOD |
| 59 | test_rivning_byggval_situationsplan_277.py::test_byggval_och_karta_delar_selectBuilding | 94 | KALLKOD |
| 60 | test_rivning_pilot_223.py::test_ui_rivning_dropdown_har_bara_pilotkommunerna | 32 | KALLKOD (kommuner.js) |
| 61 | test_eldstad_flamma_274.py::test_eldstad_card_har_flammans_bada_paths | 23 | KALLKOD (ui.js via helper) |
| 62 | test_eldstad_flamma_274.py::test_eldstad_card_har_inte_blixt_polygon | 23 | KALLKOD |
| 63 | test_eldstad_flamma_274.py::test_installationer_kategori_oforandrad | 32 | KALLKOD |
| 64 | test_rivning_karttext_260.py::test_rv_stil_har_facc15_som_fyllning | 44 | KALLKOD |
| 65 | test_paket_a_466.py::test_payload_oforandrad_mellan_invandig_och_befintlig_fore_efter | 198 | KALLKOD (Playwright-kropp men assert pa open() av eldstad.js; browserdelen slutforde utan fel) |
| 66 | test_rivning_pilot_laddning_257.py::test_mapjs_laddning_box_och_doljning | 80 | KALLKOD |
| 67 | test_raknare_f2.py::test_eldstad_js_hoppar_over_kundguide_i_raknaren | 83 | KALLKOD |
| 68 | test_dockerfile_python_306.py::test_dockerfile_borjar_med_python312_slim | 8 | KALLKOD-ekvivalent (laser Dockerfile; forvantan andras i BFJ 3) |
| 69 | test_mejl_kund_541.py::test_a_knapp_visas_endast_i_kundflode | 54 | KALLKOD |
| 70 | test_mejl_kund_541.py::test_b_zip_knappen_oforandrad | 73 | KALLKOD |
| 71 | test_mejl_kund_541.py::test_c_klient_validerar_ogiltig_epost | 186 | KALLKOD |
| 72 | test_skorstenar_ofiltrerade_500.py::test_js_sk_laddning_filtrerar_inte_pa_eldstad | 95 | KALLKOD |
| 73 | test_skorstenar_ofiltrerade_500.py::test_js_skmodchange_satter_eld_sk_produkt_id | 110 | KALLKOD |
| 74 | test_skorstenar_ofiltrerade_500.py::test_js_skrensa_rensar_eld_sk_produkt_id | 121 | KALLKOD |
| 75 | test_skorstenar_ofiltrerade_500.py::test_js_formular_skickar_sk_produkt_id | 128 | KALLKOD |
| 76 | test_skorstenar_ofiltrerade_500.py::test_js_mattruta_visar_passar_bara_vid_lika_diameter | 140 | KALLKOD |
| 77 | test_skorsten_ren_473.py::test_js_har_skToggleDop | 263 | KALLKOD |
| 78 | test_skorsten_ren_473.py::test_js_skVaruChange_doljer_man_sec_i_kundflode | 274 | KALLKOD |

Summa per kategori:
- KALLKOD: 78
- BETEENDE: 0

## BFJ - Dockerfile pa main

Nyckelord: SAMLAT

Status: OK

1. Dockerfile kopierad fran output/parkerat_680/Dockerfile. Jamforelse mot specen 680 BFF 2: tvastegs node:20-slim AS jsmin + python:3.12-slim, esbuild@0.24.2, --minify, --outdir=/b/out, COPY --from=jsmin /b/out/ /app/static/js/ efter COPY . ., CMD oforandrat. Ingen avvikelse.

Dockerfile:
```
FROM node:20-slim AS jsmin
WORKDIR /b
COPY static/js/ /b/js/
RUN npx --yes esbuild@0.24.2 js/*.js --minify --outdir=/b/out --log-level=warning
FROM python:3.12-slim
RUN apt-get update && apt-get install -y --no-install-recommends gdal-bin libgdal-dev libgeos-dev libproj-dev && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
COPY --from=jsmin /b/out/ /app/static/js/
CMD ["python3", "-m", "uvicorn", "startklart.server:app", "--host", "0.0.0.0", "--port", "10000"]
```

2. static/index.html: alla v=20261127k -> v=20261128a. 12 forekomster bytta (css/main.css + 11 js-filer).

3. tests/test_dockerfile_python_306.py och tests/test_minifiering_680.py uppdaterade/skapade. Testet 306 kontrollerar nu att SISTA FROM-raden ar 'FROM python:3.12-slim' och att CMD ligger efter. test_minifiering_680.py kontrollerar 'FROM node:20-slim AS jsmin', 'esbuild@0.24.2', '--minify', franvaro av '--bundle' / '--format' / 'sourcemap', samt 'COPY --from=jsmin /b/out/ /app/static/js/' efter 'COPY . .'.

4. static/js/ orort. git diff --stat de20950..HEAD -- static/js tom (se slutet).

5. Sviten kordes EXAKT EN GANG via scripts/svit.sh 681 (nohup & disown i svit.sh, foregrund-sleep for vantan). Slutrader:
```
FAS A RESULTAT: passed=4487 failed=0 errors=0 skipped=10
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=4563 failed=0 errors=0 skipped=10
```

6. Commit och push pa main:
```
[main 353c876] Ko 681: minifiering av static/js i Docker-bygget
 4 files changed, 77 insertions(+), 14 deletions(-)
 create mode 100644 tests/test_minifiering_680.py
To https://github.com/MaxWallin:StartKlart.git
   de20950..353c876  main -> main
```

7. git show --stat HEAD:
```
commit 353c876667db4240ce344850c641ea0a33114efe
Author: Max Wallin <max@Maxs-MBP.lan>
Date:   Sat Nov 28 14:09:06 2026 +0100

    Ko 681: minifiering av static/js i Docker-bygget

 Dockerfile                          |  5 ++++
 static/index.html                   | 24 ++++++++---------
 tests/test_dockerfile_python_306.py |  9 +++++--
 tests/test_minifiering_680.py       | 53 +++++++++++++++++++++++++++++++++++++
 4 files changed, 77 insertions(+), 14 deletions(-)
```

## Slutlag

HEAD main: 353c876667db4240ce344850c641ea0a33114efe
origin/main: 353c876667db4240ce344850c641ea0a33114efe
git status: ren (inga andringar)
git diff --stat de20950..HEAD -- static/js: tom
VPS ej kontrollerad.

SAMLAT

## Forslag

- Flera KALLKOD-tester (ex. test_kartlagg_kommuner, test_frontend_sektioner, test_regelgaranti_434) laser static/js med regex pa citattecken och variabel-satser som esbuild normaliserar. Dessa tester ar fortfarande gronna pa kallkod i repot nu, men nar nagon byter till ett bygge dar repot checkar in minifierad JS (t.ex. CI-steg) foller samma 78. En rost infor framtida minifierings-anvandningar: fluk-markera testerna som "lasar kallkod" via en pytest.mark.kallkod och hoppa over automatiskt om static/js uppvisar enradig minifiering. Men ingen akut atgard - minifieringen sker bara i Docker-bilden idag.
- test_paket_a_466.py::test_payload_oforandrad gor Playwright-arbete bara for att slutligen oppna eldstad.js och gora en strangsokning. Enklare testform: dra ut strangsokningen till en egen rent file-based test och skippa Playwright-boilerplaten.
