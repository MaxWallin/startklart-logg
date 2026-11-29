# Session 658 — 647/648 in pa main: Vald byggnad (byggnadstyp + BYA), ny BYA-text, bort med 'ur registret'. Max Godkanns testandringar 2026-11-27. Ingen deploy.

Las om den har filen efter varje kontextsammanfattning. Rapportera under BCK, BCL, BCM, exakt de och inga andra.

## Bakgrund
647 och 648 stoppade pa befintliga tester som kraver de gamla texterna. Andringarna ligger som patch i output/parkerat_647_648/ (647_648.patch + test_vald_byggnad_647.py + test_inget_register_648.py), apply --check OK mot aefb0ac. main ar nu 3b1769e (bara scripts/ och tests/ andrade sedan dess). Max har 2026-11-27 godkant att foljande befintliga tester andras till de nya texterna: tests/test_visa_hamtade_470.py (test_js_laser_narmaste_bostad_fran_byggnaden, test_mappning_kand_avstand_dator, test_mappning_kand_avstand_iphone, test_mappning_okant_avstand_utelamnar_raden, test_reservfallet_visar_valjfaltet), tests/test_fastighetstyp_tilluft_469.py:295 och :304, tests/test_visa_skorsten_472.py:56. Inga andra befintliga tester far andras.

## BCK — patch
1. git status ren pa main, git pull --ff-only. git apply --check output/parkerat_647_648/647_648.patch, sedan git apply. Misslyckas: STOPP.
2. Kopiera de tva testfilerna fran output/parkerat_647_648/ till tests/.
Nyckelord: patch.

## BCL — testandringar
1. 470 och 472:56: andra bara forvantningarna sa de foljer de nya texterna (raden Narmaste bostadshus, Fastighetstyp-raden och 'Hamtat automatiskt fran Lantmateriet' visas inte i rutan; 'Ur registret:' visas inte i produktvalet). Avstandet ska fortfarande raknas i bakgrunden: finns ett test som visar att vardet anvands i handlingarna, behall det.
2. 469:295/304: las testet forst. Kontrollerar det att fastighetstypens VAL (select-vardet, forval ur kartan) fungerar, ar det funktion: ratta KODEN sa forvalet fungerar, andra inte testet. Kontrollerar det bara den borttagna visningstexten i rutan: andra forvantningen. Redovisa vilket.
3. Redovisa diff for varje andrat test (git diff tests/).
Nyckelord: forvantning.

## BCM — svit och commit
1. Riktat: de andrade testfilerna + tests/test_vald_byggnad_647.py, tests/test_inget_register_648.py, tests/test_byggval_272.py, tests/test_cacheversion_519.py.
2. Sviten EXAKT EN GANG: bash scripts/svit.sh 658. Godkant: failed == 0 eller bara kanda instabila (362, 475, 463, 355).
3. Skarmbild steg 1 Vald byggnad (lokal server, MEJL_TRANSPORT=mock, 390 px) till output/korningar/658/steg1.png.
4. Grona: commit pa main ('Ko 658: Vald byggnad + BYA-text + inget ur registret (647/648)') och git push origin main. Annars: spara git diff till output/parkerat_647_648/658.patch, git checkout -- . och ta bort nya filer du skapat, STOPP.
Nyckelord: SAMLAT.
