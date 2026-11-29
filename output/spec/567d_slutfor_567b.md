# 567d — Slutfor 567b: 9 fallande tester. Bara main, ingen deploy.

567b (output/korningar/567b/rapport.md) STOPP i AMH: koden ar klar men OCOMMITTAD i arbetskopian (HEAD = origin/main = 95f151c). 9 tester faller nar gamla override-vagen ar borta. Claude har granskat dem 2026-11-19 17:00 och delat upp dem:

A. Testar GAMLA beteendet (anvandarens hojd styr) — Max beslut 14:35 'ta bort allt gammalt' galler, far andras/raderas:
- tests/test_fasadritning_y4.py::test_y3b_skorsten_over_nock_for_lagt och ::test_y3b_skorsten_over_nock_for_hogt (ValueError for anvandarvarde): radera.
- tests/test_skorstenshojd_544.py::test_0_35_over_nock_ar_inte_uppfyllt (anvandarvarde 0,35): radera eller skriv om till befintlig skorsten med uppmatt hojd under kravet -> uppfyllt False.
- tests/test_fasad_takbelaggning_326.py::test_sadeltak_skorsten_i_nock_sneddras_och_takbel_sanks och ::test_pulpettak_har_matt_over_takbelaggning (forvantar > 1.0 som foljd av nock+1): andra till NVI-kravet (>= kravet, +-0,05).
- tests/test_genomforing_410.py::test_valmat_takbel_nara_valmningen_x_0_3 (forvantar > 1.5): andra till NVI-kravet for den geometrin.

B. Allmanna kvalitetsregler — testet andras INTE, KODEN ska rattas:
- tests/test_fasad_takbel_placering_330.py::test_text_krockar_inte_med_skorsten
- tests/test_a_matt_562.py::test_565c_vinkeltext_overlappar_inga_andra_texter[kw2-bort_fran_nock]
- tests/test_genomforing_410.py::test_cc_mattlinje_langd_mm_matchar_varde
Med NVI-hojd hamnar skorsten och etiketter annorlunda an med nock+1. Ratta placeringen i fasadritning.py (etiketter, vinkelns takfot-val, cc-mattlinjen) sa att reglerna haller for alla hojder.

## AMM — lage
- git status: 567b:s andringar ska finnas ocommittade (fasadritning.py, routes/eldstad.py, static/index.html, sex testfiler, scripts/bilder_567b.py). Saknas de: STOPP. Gor INTE git stash/checkout/reset.

## AMN — ratta
- Grupp A: andra/radera enligt ovan, redovisa varje rad.
- Grupp B: ratta koden, redovisa fil:rad och orsak. Andra inte testerna.

## AMO — tester, avslut
- Kor samma grupper som 567 AMA plus tests/test_fasad_takbel*.py tests/test_fasadritning_y4.py tests/test_skorstenshojd_544.py. Krav 0 failed. Inga nya skip. HELA SVITEN KORS INTE.
- Bilder: kor scripts/bilder_567b.py till output/korningar/567d/bilder/ (varden identiska med 567).
- Commit 'Skorstenshojd: sista resterna av gamla regeln bort (567b+567d)' med ALLA 567b- och 567d-andringar, push pa main; origin/main = lokal HEAD EFTER push. Rapport output/korningar/567d/rapport.md, sista raden 'SAMLAT: OK' eller 'SAMLAT: STOPP'.
