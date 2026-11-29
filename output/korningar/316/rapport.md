# AVSLUTSRAPPORT — Session 316

## ZK — baslinje

Nyckelord: BASLINJE. Status: OK.

```
Already on 'main'
Already up to date.
4c86c3ad249e3ec1184286a438b837ddfd1037cd
4c86c3ad249e3ec1184286a438b837ddfd1037cd
BASLINJE anvander HEAD 4c86c3ad249e3ec1184286a438b837ddfd1037cd
BASLINJE OK
```

Kartlaggningen fran 315 bekraftad: `eld-antal-van` mappar 1h/2/3 till antal>=2 (1,5+); `eld-rum-seg`; `startklart/rules/avstand_yttervagg.py:kortaste_avstand_m`; `startklart/generators/planritning_inomhus.py:_nearest_wall_info`; JS `eldNearestWall`.

## ZL — backend

Nyckelord: inre linje. Status: OK.

- `startklart/rules/avstand_yttervagg.py`: `kortaste_avstand_m` byggd om till shapely `buffer(-0.3, join_style=2, mitre_limit=5.0)`, matter pa `inner.exterior`; konstant `INRE_LINJE_M = 0.3`.
- `startklart/generators/planritning_inomhus.py`: `_inre_poly` + nytt `_nearest_wall_info` som matter mot inre linjen; `_draw_planritning_content` ritar dubbel ytterlinje (streckad #444), rumsnamn (VERSALER ovanfor eldstaden) + rum_overvaning (nederst innanfor ritytan); nya kwargs `rumsnamn`, `rum_overvaning` i `generate_planritning_inomhus` + `_pdf`.
- `startklart/routes/eldstad.py`: `rum`-fjaltet byttes till `rum_namn: str = Form('')`, lade till `rum_overvaning: str = Form('')`. Vid `target_poly is not None` skickas de till planritning-generatorn.
- Tester enligt Tillatna testandringar:
  - `tests/test_avstand_yttervagg.py`: 30 -> 0, 20 -> 10, False -> True, 400 -> 370, 10 -> 30.
  - `tests/test_steg3_nara_yttervagg.py`: `'30 cm'` -> `'0 cm'`.
- Nya `tests/test_planritning_rum_316.py` (8 tester).

```
collected 8 items

tests/test_planritning_rum_316.py::test_inre_linje_ar_0_3_m_innanfor_konturen PASSED
tests/test_planritning_rum_316.py::test_avstand_mot_inre_linjen_fran_mitten PASSED
tests/test_planritning_rum_316.py::test_avstand_fran_centrum PASSED
tests/test_planritning_rum_316.py::test_inre_linje_vriden_byggnad PASSED
tests/test_planritning_rum_316.py::test_rumsnamn_text_med PASSED
tests/test_planritning_rum_316.py::test_rumsnamn_text_utan PASSED
tests/test_planritning_rum_316.py::test_rum_overvaning_text PASSED
tests/test_planritning_rum_316.py::test_pdf_a3_oforandrad_med_nya_arg PASSED

============================== 8 passed in 1.79s ===============================
```

## ZM — frontend

Nyckelord: overvaning. Status: OK.

- `static/index.html`: ny sektion `#eld-rum-ov-wrap` (default hidden) med samma segment-struktur som rum-pickern + hidden input `#eld-rum-ov`.
- `static/js/eldstad.js`:
  - Nya `eldRumOvInit`, `eldRumOvValj`, `eldRumOvAnnatSync`, `eldRumOvToggle` (kallad fran `eldUpdateVaningar`).
  - `_eldPolygonInat` (miter-offset for CCW/CW) + `eldInnerCoords` berakna i `eldInitCanvas`.
  - `eldDrawCanvas` ritar inre linjen streckad; `eldNearestWall` matter mot inre coords.
  - `eldPtInInner` + `eldSnapTillInre` (snap mot inre linjen vid klick i vaggbandet).
  - FormData `rum` -> `rum_namn`, nytt `rum_overvaning`.
- 6 nya Playwright-tester i `tests/test_planritning_rum_ui_316.py`:

```
collected 10 items

tests/test_planritning_rum_ui_316.py::test_overvaning_dold_vid_1_vaning PASSED
tests/test_planritning_rum_ui_316.py::test_overvaning_synlig_vid_1h_vaning PASSED
tests/test_planritning_rum_ui_316.py::test_overvaning_synlig_vid_2_vaningar PASSED
tests/test_planritning_rum_ui_316.py::test_vaggvarning_matt_fran_inre_linjen PASSED
tests/test_planritning_rum_ui_316.py::test_klick_i_vaggbandet_snappas_till_inre_linjen PASSED
tests/test_planritning_rum_ui_316.py::test_formdata_har_rum_namn_och_rum_overvaning PASSED
tests/test_steg3_nara_yttervagg.py::test_nara_vagg_visar_ruta PASSED
tests/test_steg3_nara_yttervagg.py::test_langt_ifran_gommer_ruta PASSED
tests/test_steg3_nara_yttervagg.py::test_kundflode_0_ingen_ruta PASSED
tests/test_steg3_nara_yttervagg.py::test_saknar_varden_ingen_ruta PASSED

======================== 10 passed in 128.19s (0:02:08) ========================
```

## ZN — bevis

Nyckelord: e2e_316. Status: OK.

Lokal server startad med `bash scripts/k.sh bash scripts/server.sh start KUNDFLODE=1` -> `SERVER OK`. `scripts/e2e_316.py` kor 0160 LAHALL 12:9 (1 van, Kok) + 0117 MARGRETELUND 13:4 (2 van, Vardagsrum + Sovrum).

```
$ ls output/e2e_316/0160 output/e2e_316/0117
output/e2e_316/0117:
planritning_inomhus.pdf   (15 kB)
planritning_inomhus.png   (245 kB)
steg3_dator.png           (141 kB)
steg3_iphone.png          (120 kB)

output/e2e_316/0160:
planritning_inomhus.pdf   (14 kB)
planritning_inomhus.png   (137 kB)
steg3_dator.png           (108 kB)
steg3_iphone.png          (91 kB)
```

Berorda tester (spec):

```
collected 96 items

tests/test_planritning_rum_316.py ........                               [  8%]
tests/test_planritning_rum_ui_316.py ......                              [ 14%]
tests/test_placering.py ........                                         [ 22%]
tests/test_skala_pdf.py .............                                    [ 36%]
tests/test_max_justeringar_273.py .............                          [ 50%]
tests/test_montor_tilluft.py ...............................             [ 82%]
tests/test_avstand_yttervagg.py ........                                 [ 90%]
tests/test_steg3_nara_yttervagg.py ....                                  [ 94%]
tests/test_docs_storlek.py .....                                         [100%]

================== 96 passed, 1 warning in 136.19s (0:02:16) ===================
```

Mal 0 fel: 0 fel.

## ZO — avslut

Nyckelord: granska. Status: OK.

- STATUS.md 316 overst; session 313 flyttad till `docs/status_arkiv.md`. `test_docs_storlek` passerar.
- Commit (inkluderar STATUS.md + docs/status_arkiv.md): `1ba4f4a feat(session316): planritning med inre linje 0,3 m, rumsnamn och rum pa overvaningen`.
- `git push origin main` -> `4c86c3a..1ba4f4a  main -> main`.
- `python3 scripts/spegla_docs.py` -> `Speglat 36 filer till /Users/max/StartKlart/output/docs`.
- `bash scripts/server.sh stop` -> stoppad. `lsof -i:8000` -> port 8000 fri.
- `python3 scripts/granska.py --session 316 --bas 4c86c3a` -> `SKREV /Users/max/StartKlart/output/granskning/316.md`.

```
1ba4f4a514c60cf3fa55d25cae9a5bc00ed2f96d  HEAD lokalt
1ba4f4a514c60cf3fa55d25cae9a5bc00ed2f96d  origin/main
```

Fallna kommandon under sessionen (fran `output/granskning/316.md`):

```
2026-10-29T09:18:52Z  exit=1  python3 -m pytest tests/test_planritning_rum_316.py -v
2026-10-29T09:20:46Z  exit=2  grep -l data\\\|'rum'\\\|data\\['rum\\\|'rum' /Users/max/StartKlart/tests
2026-10-29T09:28:43Z  exit=1  python3 scripts/e2e_316.py
2026-10-29T09:29:48Z  exit=1  python3 scripts/e2e_316.py
2026-10-29T09:32:27Z  exit=1  python3 scripts/e2e_316.py
2026-10-29T09:33:58Z  exit=1  python3 scripts/e2e_316.py
2026-10-29T09:35:46Z  exit=1  python3 scripts/e2e_316.py
2026-10-29T09:38:52Z  exit=2  grep -n fasadritning_niva /Users/max/StartKlart/data/byggr/0117.json /Users/max/StartKlart/data/byggr/0160.json
2026-10-29T09:38:56Z  exit=1  ls /Users/max/StartKlart/data/byggr/
2026-10-29T09:39:44Z  exit=1  python3 scripts/e2e_316.py
2026-10-29T09:41:38Z  exit=1  python3 scripts/e2e_316.py
2026-10-29T09:44:54Z  exit=1  python3 scripts/e2e_316.py
2026-10-29T09:52:52Z  exit=1  lsof -i:8000
```

Orsaker: pytest-fel for A3-storlek i nytt test rattades med storre polygon; grep med special-tecken misslyckades utan att paverka arbetet; e2e_316.py utvecklades iterativt (networkidle-timeout, saknade fasad- och konstruktionsfalt, missad canvas-scroll, kundflodessvar som JSON istallet for zip, PDF/PNG via `/files/`-ruten); data/byggr/ finns inte lokalt (produktionsdata); lsof utan traffar har exit 1.

HEAD lokalt: `1ba4f4a514c60cf3fa55d25cae9a5bc00ed2f96d`.
origin/main: `1ba4f4a514c60cf3fa55d25cae9a5bc00ed2f96d`.
VPS: ej kontrollerad.

## Forslag

1. **Hook mot direkt API-fastighetssokning utan testfastigheter.csv-rad** (nytta: skydd for persondata; risk: ingen) — `scripts/hooks/sparra_kommando.py` kan blockera Bash-kommandon med `curl .*fastighet/search` eller `playwright.*fill.*#eld-(trakt|block|enhet)` nar fastighet inte matchar en rad i `config/testfastigheter.csv`.
2. **Inre linjen i planritningens legend** (nytta: handlaggaren forstar vad streckade linjen betyder; risk: liten) — lagg till en forklarande text under skalan i PDF:en: `Streckad linje = ytterväggens insida (0,3 m)`.
3. **Rum-pickern mobila layout** (nytta: 390 px kan ha segment-knappar som bryter rad snyggare; risk: liten) — overvanings-pickern delar struktur med rum-pickern; en skarmbild (`steg3_iphone.png`) i 390 px kan verifiera att knapp-raden `Vardagsrum / Kok / Sovrum / Hall / Annat` ryms utan sidledes rullning for bade rum och rum-pa-overvaningen.
