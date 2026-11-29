# Session 465 — Rattning efter 463: (A) bilderna i 463 togs inte via riktiga flodet (stegmataren visar steg 1 'Fastighet' medan fasadsektionen syns; hojdreglaget saknas), (B) orsaken till produktionens 400 'taklutning_grader: 0-60 grader' ar inte hittad (463 mockade fetch), (C) 9 tester faller i tests/test_frontend_eldstad_behavior.py (test_c3_0xxx x8 + test_a7_0115_hacksta) — de var grona i deploysviten 454, sa nagon commit efter 8c1199b eller miljon har brutit dem. Dagtid pa main. Ingen deploy.

Granskning av Claude (output/e2e_463/efter_dator_1440.png, output/korningar/463/rapport.md). 463:s klientklampning (eldstad.js 2403-2440) behalls om inte (B) visar att den ar fel. Rattning av fel inom gransen.

Las om den har filen efter varje kontextsammanfattning. Rapportera under UB, UC, UD, exakt de och inga andra.

## Regler
- Som output/spec/459_kontrollplan_firma_bock_rivningstext.md ## Regler. Inga befintliga tester andras, tas bort eller skippas (ingen rad Tillatna). 'Flakigt' ar ingen orsak.
- Bilder bara via riktiga flodet: Nasta-knapparna fran steg 1, kontrollera att stegmatarens aktiva steg ar 'Fasad' innan bilden sparas. Ingen fetch-mock av /api/eldstad/* (bara unpkg/OSM/LM-kartbilder far mockas).
- Aldrig git checkout/switch av arbetskatalogen till aldre commit — aldre versioner bara via git worktree i /tmp.

## UB — orsak
1. git switch main, git pull --ff-only, HEAD = origin/main (alla 40 tecken, 01c88e5 eller senare efter 464:s docs-commit). 
2. (C) Kor de 9 testerna pa HEAD och i en worktree i /tmp pa 8c1199b, 2839bfb (459), 5984e18 (461), 47d4623 (462) — samma lokala server-port och miljo. Redovisa per commit passed/failed och felraden. Hitta forsta commit dar de faller och orsaken (kod eller miljo, t.ex. Chrome/natverk). 
3. (B) I riktiga flodet lokalt (KUNDFLODE=1, Taby LAHÄLL 12:9, Contura i8, Ny invändig rökkanal), utan fetch-mock: logga varje anrop till /api/eldstad/fasad_forhandsvisning (kropp + svar) fran steg 1 till Handlingar, pa dator och iPhone, och med 463:s andring bortplockad i en worktree pa 47d4623. Vilket varde gav 400 i produktion (jamfor output/e2e_prod_460/*/api_fel.txt)? 
Skriv BASLINJE.
Nyckelord: BASLINJE.

## UC — rattning
(C) Ar orsaken kod: minsta rattning i koden (inte i testerna). Ar orsaken miljo: redovisa bevis (samma test gront i worktree med samma kod) och STOPP for (C). (B) Ratta rotorsaken om den skiljer sig fran 463:s klampning; behall klampningen som skydd.
Nyckelord: orsak.

## UD — tester, bilder, avslut
Kor de 9 + test_fasad_forhandsvisning_463 + test_fasad_forhandsvisning + test_hojdreglage_449 + test_steg4_rader_414 + test_frontend_kontrakt + test_frontend_eldstad_behavior (hela filen) + test_firma_bock_459 + test_rivning_ui_439 + test_docs_storlek med lokal server: 0 failed, inga nya skipped. Bilder -> output/e2e_465/: fasad_dator_1440.png och fasad_iphone.png via riktiga flodet (aktivt steg 'Fasad', hojdreglaget 1,0 och forhandsvisningen synliga). Oppna med Read och beskriv stegmataren, reglaget och forhandsvisningen.
Commit med STATUS.md i SAMMA commit ('## Session 465 (2026-11-09) — Rattning efter 463' overst, 'Senast uppdaterad: 2026-11-09 (session 465)', under 20000 byte). Push main. spegla_docs.py. Servern stoppad. granska.py --session 465 --bas <HEAD fran UB, alla 40 tecken> sist; rapporten aven till output/korningar/465/rapport.md. Skriv ordet granska.
Nyckelord: granska.
