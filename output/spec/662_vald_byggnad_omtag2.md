# Session 662 — 647/648 omtag 2 pa main: Vald byggnad + BYA-text + inget 'registret' i produktvalet, med ALLA berorda tester. Max Godkanns testandringar. Ingen deploy.

Las om den har filen efter varje kontextsammanfattning. Rapportera under BCX, BCY, BCZ, exakt de och inga andra.

## Bakgrund
660 (output/korningar/660/rapport.md) STOPP: hooken tillat bara filnamn som star uttryckligen pa raden Tillatna testandringar i prompten - nu star alla dar. Samma innehall i output/parkerat_647_648/660.patch som 658.patch.
658 (output/korningar/658/rapport.md - las den) STOPP korrekt: utover de godkanda 470/469/472:56 foll 21 befintliga tester som greppar de borttagna texterna ('Ur registret', badgen 'ur registret', 'Registret svarar inte', 'Min modell finns inte i registret', 'registret anger utvandigt'). Max har godkant att aven dessa andras till de nya texterna (2026-11-27 08:35), och testmandatet i LAGE.md galler. Hela arbetet (kod + de godkanda testandringarna i 469/470/472:56) ligger i output/parkerat_647_648/658.patch; de nya testfilerna i output/parkerat_647_648/test_vald_byggnad_647.py och test_inget_register_648.py. 659-661 committades inte; main ar 89fafdb (eller nyare om 661/663 hunnit fore).

Godkanda testfiler (bara de rader som greppar de borttagna texterna):
tests/test_visa_hamtade_470.py, tests/test_fastighetstyp_tilluft_469.py, tests/test_visa_skorsten_472.py (56, 199, 214), tests/test_ordning_steg3_284.py:163, tests/test_faktaruta_rokror_387.py (128, 151, 176), tests/test_frontend_kontrakt.py:51, tests/test_rokror_stos150_282.py (160, 182, 212), tests/test_rokror_forifyllning_211.py (153, 188, 224), tests/test_rokror_alternativ_297.py (151, 170, 189), tests/test_stosledtext_219.py:118, tests/test_paket_a_466.py:139, tests/test_matt_ruta_189.py:99.

## BCX — patch
1. Finns output/ko/661/PAGAR utan KLAR eller AVBRUTEN: STOPP. git status ren pa main, git pull --ff-only.
2. git apply --3way output/parkerat_647_648/658.patch. Satt alltid v=20261127f pa alla assets i static/index.html (ska vara nyare an dagens commits). Annan konflikt: git checkout -- ., STOPP. Kopiera de tva nya testfilerna till tests/.
Nyckelord: patch.

## BCY — testandringar
Andra de godkanda raderna sa de foljer de nya texterna: 'Ur registret: ' -> inget prefix; badgen 'ur registret' -> ingen badge (eller ny text om koden visar en); 'Registret svarar inte just nu' -> 'Produktinformationen kan inte laddas just nu'; 'Min modell finns inte i registret' -> 'Min modell finns inte'; 'registret anger utvandigt' -> 'tillverkaren anger utvandigt'; 'ur registret' i skorstensbredd -> 'tillverkarens uppgift'. Samma beteende (synlig/dold, varden) som fore. Faller ett test av NAGOT ANNAT skal an textbytet: andra det inte, STOPP. Redovisa git diff tests/ per fil.
Nyckelord: forvantning.

## BCZ — svit, bild och commit
1. Riktat: alla andrade testfiler + de tva nya.
2. Sviten EXAKT EN GANG: bash scripts/svit.sh 662. Godkant: failed == 0 eller bara kanda instabila (362, 475, 463, 355).
3. Skarmbild steg 1 Vald byggnad och steg 2 produktval med vald modell (lokal server, MEJL_TRANSPORT=mock, 390 px) till output/korningar/662/.
4. Grona: commit pa main ('Ko 662: Vald byggnad + BYA-text + inget registret i produktvalet (647/648)') och git push origin main. Annars: spara git diff till output/parkerat_647_648/662.patch, git checkout -- . och ta bort nya filer, STOPP.
Nyckelord: SAMLAT.
