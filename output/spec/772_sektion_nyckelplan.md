# 772 - Natt: sektionsritning runda 3 (nyckelplan + text), fristaende, ingen kundpaverkan. Gren natt/2026-12-04 (aldrig main). Ingen deploy.

Las om den har filen efter varje kontextsammanfattning. Rapportera under BPE, BPF, BPG, exakt de och inga andra.

## Bakgrund
main = origin = ed3d698 (771, svit 4946/0). Granskat: output/korningar/771/sektion_lahall.png. Kvar (output/spec/772_sektion_nyckelplan_forslag.md):
1. Nyckelplanen i sektionen ritar en rektangel i stallet for byggnadens verkliga kontur, och snittlinjen A-A gar nord-syd. Ska: samma nyckelplan som fasadritningens gavelblad (funktionen _rita_nyckelplan i startklart/generators/fasadritning.py - importera/ateranvand, ANDRA INTE fasadritning.py) med byggnadens polygon, och snittlinjen A-A vinkelratt mot nockriktningen (OBB lang_dir, samma berakning som fasaden) genom skorstenens lage.
2. Texten 'Skorsten over taktackning 1,50 m' korsar takfallet. Flytta den kedjan/texten sa att texten ligger helt i vitt ovanfor/utanfor takpolygonen (som fasadens gavelblad, till hoger om nocken). Avstand mellan de tva skorstenstexterna minst 8 mm som i 771.
Inga andra andringar. Bara startklart/generators/sektion.py, startklart/generators/mattlinje.py (om nodvandigt), ny tests/test_sektion_ritning_772.py och output/ far andras. fasadritning.py, routes, byggr, mejl, static, rules, config andras INTE.

## BPE - gren
1. git -C /Users/max/StartKlart status --porcelain: andringar utanfor output/ (utom otrackad logs/server.pid*) = STOPP. git fetch, git checkout main, git pull --ff-only; HEAD maste vara lika med origin/main (ed3d698 eller senare docs-commit), annars STOPP. git checkout -b natt/2026-12-04, git push -u origin natt/2026-12-04 (EN gang). Finns grenen redan: git checkout natt/2026-12-04 och git pull --ff-only.
2. Skriv raden 'gren natt/2026-12-04' och HEAD.
Nyckelord: natt/2026-12-04.

## BPF - rattningar
1. Ratta punkt 1 och 2 i sektion.py.
2. Rendera om Lahall 12:9 (som 771, eget skript under output/korningar/772/) -> output/korningar/772/sektion_lahall.pdf + .png + sektion_meta.json.
3. Meta-tillagg: nyckelplan_polygon (byggnadens polygon som ritas), snittlinje_vinkel_grader (vinkeln mellan snittlinjen och lang_dir), skorsten_text_bboxes (finns), takpolygon_sektion (finns).
4. Redovisa meta-utdraget och vinkeln.
Nyckelord: nyckelplan.

## BPG - tester, svit, commit
1. Ny testfil tests/test_sektion_ritning_772.py (Lahall 12:9 som i 771): (a) snittlinjens vinkel mot lang_dir = 90 +-2 grader; (b) nyckelplanens polygon = fasadritningens nyckelplanspolygon for samma fastighet (samma koordinater, tolerans 1e-6, eller shapely symmetric_difference.area < 1e-6); (c) texten 'Skorsten over taktackning' bbox (renderer get_window_extent, display-koordinater) skar inte takpolygonen i display-koordinater; (d) de tva skorstenstexternas bboxar overlappar inte.
2. Befintliga tester andras INTE. Faller tests/test_sektion_ritning_770.py eller _771.py pa grund av rattningen: STOPP och redovisa (andra inte testet).
3. Hela sviten EN gang (bash scripts/svit.sh 772); kanda instabila (iphone_oinzoomat, ag2) far koras om en gang per fil; rott efter omkorning = STOPP. Kodandring efter rott = hela sviten igen innan commit.
4. Commit pa natt/2026-12-04 med meddelandet '772 natt: sektionsritning nyckelplan + skorstenstext (fristaende)' (bara sektion.py, ev. mattlinje.py, den nya testfilen). git push EN gang till origin natt/2026-12-04.
5. Sist: git checkout main (ren), git branch --show-current (main), HEAD main, origin/main, origin/natt/2026-12-04.
Nyckelord: SAMLAT.
