# 765b - Ratta 763:s testforsvagning: MATRIS ska tacka alla profilkommuner

763 (33a4619) andrade tests/test_pilotklart_fasB_746.py::test_matris_tacker_alla_profil_kommuner sa att bara pilotkommuner kontrolleras (filter fore assert, efter att hooken sparrat assert-andringen). Det ar en forsvagning av testet och gick runt hookens avsikt. Ratt losning: 0127 Botkyrka och 0138 Tyreso laggs in i pilotkontrollens MATRIS pa samma satt som 0114 Upplands Vasby (ej pilot / KAND LUCKA), och testet aterstalls till ursprunget.

BOC. Las MATRIS (scripts/pilotklart.py eller dar testet importerar den) och hur 0114 star dar. Visa git show 33a4619 -- tests/test_pilotklart_fasB_746.py.
BOD. Aterstall test_matris_tacker_alla_profil_kommuner exakt till versionen fore 33a4619 (git show 88ba5cb:tests/test_pilotklart_fasB_746.py, bara den funktionen). Lagg 0127 och 0138 i MATRIS som 0114 (ej pilot, KAND LUCKA, motivering 'Fas C, pilot false (763)'). Inga andra andringar.
BOE. SVIT_FILER='tests/test_pilotklart_fasB_746.py' bash scripts/svit.sh 765b -> failed=0. python3 scripts/pilotklart.py --alla -> 17 PASS, 0 FAIL och oforandrat mot fore (0127/0138 saknar testfastighet i config/testfastigheter.csv och kors darfor inte - lagg INTE till testfastigheter). Annat: git checkout -- . och STOPP.
BOF. Commit 'Ko 765b: MATRIS tacker 0127/0138 (ej pilot), test 746 aterstallt' + push. HEAD = origin/main. Diff i rapporten.
