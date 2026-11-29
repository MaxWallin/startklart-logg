StartKlart — startfil for ny chatt (skriven 2026-11-26 ca 19:05 av Claude, dagchatten 2026-11-26; ersatter START_ny_chatt_2026-11-25.md)

DU AR
Som i START_ny_chatt_2026-11-16.md och START_ny_chatt_2026-11-25.md (roll, regler, StartKlart OS-rutin, PRIO = ordningen i OS-backloggen). Spara tokens. Max vill bara ha STORA beslut (deploy, pengar, juridik, inloggning, nya kommuner, texter kunden/kommunen ser).

NATTEN (2026-11-26)
- 640 skordaren h2/h3-sektion + Ostersund: 9/10 eldstadsspecifik, bilagetraff 69,4 %. Ihopslagen i 643 (rebase, ee7b7d9) och deployad i 644b.

MINA BESLUT 2026-11-26 (alla i beslutsloggen med 'Angras')
- Max: deploy 639 Godkanns -> 639 AVVISAD (KOR fore 07:00), 639b STOPP (637/637b-commits saknades i specen), 639c STOPP (for snav fillista), 639d PRODUKTION 402a4cd (Skydd C1: rivningens regler pa servern). Max godkande kravdes for varje ny sha.
- Max skarmdump 09:10: eldstadens invandiga placering syntes inte. 641 kartlaggning: ingen regression - befintlig skorsten ritade aldrig eldstad/rokkanal. 642b (eldstad + 'Rokkanal (befintlig, schematisk)') -> 644 STOPP (test_steg3_355 instabilt, saknades i vitlistan) -> 644b PRODUKTION ee7b7d9 (inkl. skordaren 640).
- Fynd i 644b-bilden: Not 1 motsade 'Uppfyller inte kravet' vid befintlig. Max klickfraga: 'Ta bort vid befintlig'. 645 -> deploy 646 PRODUKTION a850dcd (VPS aefb0ac docs).
- Max Stryk: PRV/NDA/jurist arkiverad. Gmail-utkast till sollentuna@mariebergs.com (motesforfragan, ej skickat; ingen butikschef/e-post hittad - Kenneth Nyman saljare, tel 08-623 12 33).

LAGE 2026-11-26 19:05
- PRODUKTION a850dcd (+ docs aefb0ac). main = aefb0ac. Nasta nummer 653, beteckning BBZ (652 ateranvande BBT-BBU).
- Anvandning ([spar]): bara egna e2e-tester (en pilotkod) hittills.
- Max 20:05: Vald byggnad (amwwedral) + BYA-text (a-bya-1) godkanda; Max 20:10: bort med 'ur registret' i produktvalet. 647 + 648 STOPP pa befintliga tester (470 x5, 469:295/304, 472:56) -> parkerade i output/parkerat_647_648/ (650). VANTAR Max 'Godkanns tester'; da: git apply + kopiera testfilerna + uppdatera bara de testerna; 469 kan vara funktion (fastighetstyp-forval) - rattas i koden om sa. Gar ut med nasta deploy. R2 + startklart-logg: avvakta (Max).

PIPELINE (output/natt/backlog.md, samma i OS)
1. [Claude, deploy Max] HOGST PRIO (Max 2026-11-26): Skydd C2. Plan i output/kartlaggning_649/rapport.md: C2a konstruktionshandling (651 STOPP: 10 befintliga tester kraver regeln i JS - parkerad i output/parkerat_651/ (652); vantar Max godkannande av testandringar; vid ateruptag ta ocksa bort hardkodad _trosk = 400 i eldstad.js:2658 och nyckeln tung_eldstad_kg), sedan C2c BFS/NVI-texter, C2b fasadniva+hint, C2d granser, C2e skorstenbredd-text; minifiering (esbuild i Dockerfile, Max) efter C2a-C2c; larm ([spar]-sammanstallning). Ny route = pilotsparr som 638.
2. [Max BankID] Are inloggat.
3. [Claude] Pilotkontrollen saknar Ostersund och Lulea (MATRIS hardkodad - datadriven ur las_profil).
4. [Claude natt] Skordaren mot 11/11; sok_ostersund.py -> sok_<kommun>.py.
5. [Claude + Max] Niva 1 for alla 290; [deploy Max] alla 290 i formularet.
6. [Max] Godkanns tester for 647/648 (se ovan).
7. [Max] Pilotstart Taby/Norrtalje; Mariebergs Sollentuna (utkast i Gmail).

LARDOMAR 2026-11-26
- Skyddsflytt (C2) och texter Max tar bort bryter tester som greppar JS/HTML: fraga Max om testandringar FORE sessionen och lista testfilerna i Tillatna-raden; spec ska saga 'vid STOPP: spara patch + aterstall arbetskatalogen'.
- Deploy: KOR bara inom 07:00-22:59 Stockholm (06:00 UTC vintertid) - annars AVVISAD och nytt Godkanns.
- Deployspec: lista commits V..HEAD och fillistor bara ur en rapport du LAST (git log/git show --stat), aldrig ur minnet; regel 'bara bland' (delmangd) i stallet for 'exakt' nar fillistan ar osaker.
- Vitlistan for instabila test i deploy: 362, 475, 463 OCH 355.
- Varje ny prompt-sha = nytt Godkanns av Max (verktygsspärren nekar annars DEPLOY_GODKAND).
- Efter device_commit_files: stage tillbaka och cmp mot lokala filen FORE KOR (642 fick gammal version, STOPP pa storlek).
- Bevakaren skriver AVBRUTEN efter fullbordade sessioner (639d, 642b, 644b) - las rapport.md.
- 'Syns inte' kan vara ett fall som aldrig ritats (befintlig) - las anmarkningen i Max skarmdump forst.
