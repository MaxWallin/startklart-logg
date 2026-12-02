# Session 729 - Kundguiden en sida aven for 0186 Lidingo och 2380 Ostersund med produktionens e2e-indata. Kod pa main, ingen deploy.

Las om den har filen efter varje kontextsammanfattning. Rapportera under BKH, BKI, BKJ, exakt de och inga andra.

## Bakgrund
Deploy 726b (422daa2) e2e (bj): kundguiden for 0162 = 1 sida, men 0186 och 2380 = 2 sidor (output/e2e_prod_726b/bj_resultat.json, kundguide_0186.txt, kundguide_2380.txt; indata i output/e2e_prod_726b/kor_bj.py: ny braskamin + ny skorsten NVI 3000, testprodukten). tests/test_kundguide_z3.py (_KODER 10 kommuner sedan 720) anvander annan indata och fangar inte detta. Mal: en sida for alla 10 kommuner med e2e-indata, utan att innehall forsvinner.

## BKH - orsak
Generera lokalt (utan server mot produktion; testklient eller generatorn direkt) kundguiden for alla 10 pilotkommuner (0160, 0115, 0188, 0117, 0162, 0123, 0163, 0186, 2380, 2580) med samma indata som kor_bj.py. Redovisa sidantal per kommun och, for varje kommun med 2 sidor, vad som tar plats (tabellrader, fritext, noter, skala z).
Nyckelord: sidantal.

## BKI - rattning och test
Tillatna filer: startklart/generators/kundguide.py, startklart/data/kommuner/*.json (bara text i kundguidens falt: kortare formuleringar med samma innehall), tests/test_kundguide_en_sida_729.py (ny), tests/fixtures/ (bara om en fixtur andras av rattningen; da kors HELA sviten och fixturdiffen redovisas).
Ingen uppgift, falt, bilaga eller kontrollpunkt tas bort; ordet 'Kontrollera:' och 'Granska och klicka <sista knapp>' finns kvar. Ingen andring av regler, bilagemappning, routes, mejl eller static/. Lagsta skala z far inte ga under dagens minsta varde om texten da blir mindre an 7 pt; annars kortas formuleringar.
Ny test tests/test_kundguide_en_sida_729.py: parametriserad over alla 10 kommuner med kor_bj.py-indata; sidantal == 1 och 'Fyll i så här i e-tjänsten' finns. Befintliga tester far inte smalnas eller tas bort (testmandat 2026-11-27: andrade forvantningar bara om de foljer av andringen, redovisas med diff).
Kor: den nya testfilen, tests/test_kundguide_z3.py, tests/test_kundguide_etjanst_717.py, tests/test_produktblad_720.py, tests/test_kundguide.py, och sedan HELA sviten EN gang (bash scripts/svit.sh 729). Kanda instabila (362, 475, 282, 425, 439, test_admin Neon) far koras om seriellt en gang per fil.
Nyckelord: passed.

## BKJ - commit
En commit pa main: 'Ko 729: kundguiden en sida for alla 10 med e2e-indata (0186, 2380)'. git push origin main. Ingen deploy (Max godkanner deploy separat).
Nyckelord: SAMLAT.
