# Session 526 — Avslutsrapport

Spec: `output/spec/526_fasad_bredd.md` (3066 B, kontrollerad).
Bas (HEAD fran ADK start): `424ee8f9efab3d1b19e175d1b8569f82cbab321b`.

## ADK — kartlaggning och andring

Status: OK. Nyckelord: bredd.

Kartlaggning:
- Hojdmatt i bada bladen: `_matt_v_right` for 'Skorstenens topp ' + _fmt(sk_topp) + ' m' och 'Skorsten over nock ' + _fmt(_diff) + ' m' i `_rita_matt_vy` (`startklart/generators/fasadritning.py:241-253`), samt 'Skorsten over takbelaggning ' + _fmt(diff) + ' m' nar valmat i gavel + langside (`:255-258`).
- Bredd som skorstenen ritas med: fast varde `_SKORSTEN_BREDD_M = 0.5` (`startklart/generators/fasadritning.py:23`). Inga Neon-/produktdatafalt kallas idag (grep bekraftar: endast fasadritning.py + 3 tester anvander begreppet).
- Bredden finns for bada typer (`utanpaliggande` och `genomgaende`): samma `_SKORSTEN_BREDD_M` anvands i `_rita_vy_langsida` och `_rita_vy_gavel` for bada fallen; ingen gren saknar varde.

Andring (bara `startklart/generators/fasadritning.py`):

```
 startklart/generators/fasadritning.py |  66 ++++++++++--
 tests/test_fasad_bredd_526.py         | 184 ++++++++++++++++++++++++++++++++++
```

- Ny `_matt_h_over` (horisontellt matt med texten ovanfor linjen, samma linjetyp/pilar/typsnitt/enhet som befintliga matt).
- Ny `_skorsten_bredd_matt_m(d)` (default `_SKORSTEN_BREDD_M`; `skorsten_bredd_m=None` i dict -> inget matt ritas).
- I `_rita_vy_langsida` + `_rita_vy_gavel`: ritar bredd-matt vid y=`max(sk_topp, nock)+0.22` och skiftar Skorsten-etikettens y till `max(sk_topp, nock)+0.75` nar matt finns.
- `_rita_cc_matt_h` fick valbar `chimney_hjalp_start_m` for att inte dra dashed-leader genom bredd-mattets textbox (krav fran `test_501f`/`test_510b`).
- `meta['matt_overst_*']` visar nu bredd-mattets linje-y nar bredd finns.

Rakning av tester (ADK):

```
tests/test_fasad_bredd_526.py::test_a_genomgaende_bredd_matt_i_bada_vyerna PASSED
tests/test_fasad_bredd_526.py::test_b_utanpaliggande_bredd_matt_i_bada_vyerna PASSED
tests/test_fasad_bredd_526.py::test_c_bredd_saknas_inget_matt_inget_fel PASSED
tests/test_fasad_bredd_526.py::test_d_inga_textkrockar_med_bredd_matt PASSED
tests/test_fasad_bredd_526.py::test_e_pdf_har_bredd_matt_i_meta_posisjon PASSED
tests/test_fasad_bredd_526.py::test_f_rendera_png_till_output_e2e_526 PASSED
============================== 6 passed in 4.52s ===============================
```

```
=========== 198 passed, 25 skipped, 6 warnings in 121.49s (0:02:01) ============
```
(Kommandot: `pytest tests/test_fasad_bredd_526.py + test_fasad_*.py + test_fasadritning_*.py + test_fasad_api134.py motsvarande + test_skorsten_*.py + test_befintlig_skorsten_424.py + test_docs_storlek.py`.)

Brodare uppfoljning:
```
================== 70 passed, 2 skipped, 6 warnings in 37.91s ==================
```
(`test_ad_fasad_136 + test_fasad_api134 + test_not_under_nock_496 + test_not_layout_496b + test_lahall_vyer_449 + test_skala_ritningar_409 + test_skala_ovriga_412 + test_genomforing_410`.)

Inga nya skipped. Inga befintliga tester andrade. 0 failed.

Bilder (180 dpi) under `output/e2e_526/`:
```
output/e2e_526/genomgaende_F-01_langsida.png 162293 bytes
output/e2e_526/genomgaende_F-02_gavel.png 179586 bytes
output/e2e_526/utanpaliggande_F-01_langsida.png 150116 bytes
output/e2e_526/utanpaliggande_F-02_gavel.png 153939 bytes
```
Claude lasning av varje bild: 'Skorsten 0,50 m' syns ovanfor skorstenstoppen i samtliga 4 bilder, med samma tick-pilar och typsnitt som befintliga matt; 'Skorsten'-etiketten sitter ovanfor bredd-mattet; 'Skorsten over nock 1,00 m' och 'Skorstenens topp 5,74 m' oforandrade i hogerkolumnen; nivatrianglar och takfotsmatt inte beroda; 'Avstand cc skorsten-nock 2,29 m' hogst upp i gavelvyn (genomgaende) utan krock med bredd-mattet. Inga krockar.

## ADL — dokument

Status: OK. Nyckelord: STATUS.

`STATUS.md` fatt ny `## Session 526 (2026-11-14) — Fasadritning: skorstenens bredd mattsatt` overst; aldsta session (520) flyttad till `docs/status_arkiv.md` (overst). `Senast uppdaterad: 2026-11-14 (session 526)`.

```
   16422 /Users/max/StartKlart/STATUS.md
    8607 /Users/max/StartKlart/CLAUDE.md
```

STATUS.md < 20000 B (OK), CLAUDE.md < 30000 B (OK).

```
tests/test_docs_storlek.py::test_claude_md_hogst_30000_bytes PASSED
tests/test_docs_storlek.py::test_status_md_hogst_20000_bytes PASSED
tests/test_docs_storlek.py::test_alla_referensfiler_finns PASSED
tests/test_docs_storlek.py::test_status_md_har_minst_tre_session_rubriker PASSED
tests/test_docs_storlek.py::test_senast_uppdaterad_session_har_egen_rubrik PASSED
============================== 5 passed in 0.13s ===============================
```

## ADM — avslut

Status: OK. Nyckelord: granska.

Commits + push (main):
```
72d2618 docs: uppdatera CLAUDE.md och STATUS.md
0e66158 526: mattsatt skorstenens bredd i fasadritningen (badda vyerna)
424ee8f docs: uppdatera CLAUDE.md och STATUS.md
```

```
   424ee8f..72d2618  main -> main
```

Spegla docs:
```
Speglat 37 filer till /Users/max/StartKlart/output/docs
```

Granska:
```
SKREV /Users/max/StartKlart/output/granskning/526.md
```
granska.py korde `--session 526 --bas 424ee8f9efab3d1b19e175d1b8569f82cbab321b`. Granskningen listar 2 commits sedan basen, diff-stat for 4 filer, 1 ny fil (`tests/test_fasad_bredd_526.py`). FALLNA KOMMANDON: 1 kort `python -c` som fell med exit 127 (fel binarnamn — `python3` kordes istallet och fungerade), 1 pytest-korning som felade (de 2 initialt failda testerna i `test_fasadritning_tva_blad_501.py`) och sedan korde gront efter andring i `_rita_cc_matt_h`. Inga aktiva fall efter andring.

AVVIKELSE: typo i commit-meddelandet `0e66158`: 'badda vyerna' ska vara 'bada vyerna'. Ingen amend eftersom CLAUDE.md foredrar nya commits over amend; kod och diff ar korrekta.

## Forslag

- Lagg till en `skorsten_bredd_m`-kolumn i produktregistret (tillverkarens fysiska bredd pa skorstenen ur DoP eller teknisk ritning) och lat `rita_fasadritning` lasa den dar istallet for fast `_SKORSTEN_BREDD_M=0.5`. Sa fort det ar pa plats kan bredd-mattet visa faktiskt varde per modell. Spec `output/spec/526_fasad_bredd.md` sager 'kalla: produktdata/Neon-falt eller fast varde' och accepterar tv begge; detta skulle uppfylla alternativ 1.
- Danderyd kraver bredd OCH hojd — hojden ar redan mattsatt (`Skorstenens topp`, `Skorsten over nock`, `Skorsten over takbelaggning`). Bade krav uppfyllda i Danderyd-case nar denna deploy ar ute. Rekommendera Max att plocka in 526 i nasta samlingsdeploy.
- Nasta session: styr sakra att nya `test_fasad_bredd_526.py` ligger i svit.sh-korningen (inte extra lista). Spec `526` sager explicit vilka tester som ska koras, och de listas redan.

HEAD lokalt: 72d2618352e7d71cbf360dd3a0e2dc05eba61448
origin/main: 72d2618352e7d71cbf360dd3a0e2dc05eba61448
VPS: ej kontrollerad (ingen deploy, pilot ligger kvar pa `a9bf157`).
