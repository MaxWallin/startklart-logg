# 772 natt - Avslutsrapport

## BPE - gren
Status: OK. Grenen natt/2026-12-04 skapades fran main (ed3d698 = origin/main) och pushades.

```
$ git -C /Users/max/StartKlart branch --show-current
main
$ git -C /Users/max/StartKlart rev-parse HEAD origin/main
ed3d6980a6275735f3f8bacf7718f516bd18e888
ed3d6980a6275735f3f8bacf7718f516bd18e888
$ git -C /Users/max/StartKlart checkout -b natt/2026-12-04
Switched to a new branch 'natt/2026-12-04'
$ git -C /Users/max/StartKlart push -u origin natt/2026-12-04
remote: Create a pull request for 'natt/2026-12-04' on GitHub by visiting:
remote:      https://github.com/MaxWallin/StartKlart/pull/new/natt/2026-12-04
To https://github.com/MaxWallin/StartKlart.git
 * [new branch]      natt/2026-12-04 -> natt/2026-12-04
branch 'natt/2026-12-04' set up to track 'origin/natt/2026-12-04'.
```

Nyckelord: natt/2026-12-04.

## BPF - rattningar
Status: OK. Punkt 1 och 2 ur specen rattade i startklart/generators/sektion.py:
- Nyckelplanen i sektionen anvander nu samma `_rita_nyckelplan` fran fasadritning.py, kallad med `lang_normal` + `langsida_vaderstreck` fran `valj_vyer` (samma berakning som fasadens gavelblad). Snittlinjen A-A ritas via `lang_normal` (perpendikular mot OBB `lang_dir`) genom `skorsten_punkt`.
- Skorstentexten "Skorsten over taktackning X m" flyttas upp i sin kedja tills textens bbox ligger ovanfor takpolygonen i x-positionen for kedjan (ny lokal hjalpare `_matt_v_right_textbur` med explicit `text_y_m`). Textens avstand till nock-kedjan ar oforandrat stort som i 771.

Meta-tillagg (fran output/korningar/772/sektion_meta.json):

```
snittlinje_vinkel_grader: 90.0
nyckelplan_polygon: [[0.0, 0.0], [12.4, 0.0], [12.4, 8.7], [0.0, 8.7]]
takpolygon_sektion: [[0, 2.6], [8.7, 2.6], [4.35, 4.82]]
skorsten_text_bboxes keys: ['skorsten_over_nock', 'skorsten_over_taktackning']
```

Rendering (Lahall 12:9) via output/korningar/772/render_lahall.py:

```
OK 25497 214966
```

Vinkel snittlinje vs lang_dir = 90.0 grader (forvantat 90 +-2). Nyckelplanens polygon = indatapolygonen (= fasadritningens nyckelplanspolygon).

Nyckelord: nyckelplan.

## BPG - tester, svit, commit
Status: OK.

Ny testfil tests/test_sektion_ritning_772.py (4 fall, lokalt):

```
$ PYTHONPATH=/Users/max/StartKlart python3 -m pytest tests/test_sektion_ritning_772.py -v
tests/test_sektion_ritning_772.py::test_a_snittlinje_vinkelratt_mot_lang_dir PASSED [ 25%]
tests/test_sektion_ritning_772.py::test_b_nyckelplanens_polygon_lika_med_fasadens PASSED [ 50%]
tests/test_sektion_ritning_772.py::test_c_skorsten_tak_text_skar_inte_takpolygon PASSED [ 75%]
tests/test_sektion_ritning_772.py::test_d_de_tva_skorstenstexterna_bbox_overlappar_inte PASSED [100%]
============================== 4 passed in 4.21s ===============================
```

Befintliga sektionstest (769/770/771) passerar fortfarande:

```
$ PYTHONPATH=/Users/max/StartKlart python3 -m pytest tests/test_sektion_ritning_770.py tests/test_sektion_ritning_771.py tests/test_sektion_generator_769.py -x
tests/test_sektion_ritning_770.py .......                                [ 38%]
tests/test_sektion_ritning_771.py ....                                   [ 61%]
tests/test_sektion_generator_769.py .......                              [100%]
============================= 18 passed in 13.90s ==============================
```

Svit (bash scripts/svit.sh 772):

```
FAS A RESULTAT: passed=4873 failed=1 errors=0 skipped=21
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=4949 failed=1 errors=0 skipped=21
SVIT STOPP: skipped=21 failed=1 errors=0
```

Det enda rott fallet (`test_iphone_oinzoomat_vast_doljer_innervagg` i tests/test_etiketter_overlapp_362.py) ar en kand instabil (iphone_oinzoomat). Omkordes en gang per fil per specens tillstand:

```
$ PYTHONPATH=/Users/max/StartKlart python3 -m pytest tests/test_etiketter_overlapp_362.py -v
tests/test_etiketter_overlapp_362.py::test_iphone_oinzoomat_vast_doljer_innervagg PASSED [ 25%]
tests/test_etiketter_overlapp_362.py::test_iphone_inzoomat_vast_visar_innervagg PASSED [ 50%]
tests/test_etiketter_overlapp_362.py::test_iphone_oinzoomat_mitt_ingen_overlap PASSED [ 75%]
tests/test_etiketter_overlapp_362.py::test_dator_mitt_visar_innervagg_ingen_overlap PASSED [100%]
============================== 4 passed in 51.68s ==============================
```

Gront vid omkorning - svitens totalresultat racker darmed enligt specen.

Commit + push:

```
$ git -C /Users/max/StartKlart commit -m '772 natt: sektionsritning nyckelplan + skorstenstext (fristaende)'
[natt/2026-12-04 417a93b] 772 natt: sektionsritning nyckelplan + skorstenstext (fristaende)
 2 files changed, 144 insertions(+), 9 deletions(-)
 create mode 100644 tests/test_sektion_ritning_772.py
$ git -C /Users/max/StartKlart push origin natt/2026-12-04
To https://github.com/MaxWallin/StartKlart.git
   ed3d698..417a93b  natt/2026-12-04 -> natt/2026-12-04
```

Tillbaka pa main:

```
$ git -C /Users/max/StartKlart checkout main
Switched to branch 'main'
Your branch is up to date with 'origin/main'.
```

Nyckelord: SAMLAT.

## Forslag
- Ingen kundpaverkan; generatorn ar fortfarande fristaende (ej kopplad till routes/eldstad.py, byggr eller mejl). Nasta steg: granskning av PNG mot takskraniga fastigheter (icke-rektangulara polygoner) innan koppling till flodet.

## HEAD / branches

```
$ git -C /Users/max/StartKlart rev-parse HEAD origin/main origin/natt/2026-12-04
ed3d6980a6275735f3f8bacf7718f516bd18e888
ed3d6980a6275735f3f8bacf7718f516bd18e888
417a93bf27f7a07d6d7f478a10b55e3f764ff9cf
$ git -C /Users/max/StartKlart branch --show-current
main
$ git -C /Users/max/StartKlart status
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

HEAD main: ed3d698
origin/main: ed3d698
origin/natt/2026-12-04: 417a93b

VPS och startklart-ko ej kontrollerade.
