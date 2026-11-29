# Session 648 — Produktval: ta bort alla formuleringar om att uppgifterna kommer 'ur registret' (Max 2026-11-26 20:10: 'Det racker med produktinformationen, vi behover inte saga att den kommer fran ett register'). Pa main, ingen deploy (foljer med nasta deploy).

Las om den har filen efter varje kontextsammanfattning. Rapportera under BBN, BBO, BBP, exakt de och inga andra.

## BBN — andring
1. Sok i static/index.html och static/js/*.js efter kundsynlig text i produktvalet (eldstad, skorsten/rokkanal, solceller m.fl.) som namner register: grep -in 'registret\|register\|produktregist\|ur reg' (redovisa alla traffar med fil:rad innan andring).
2. Ta bort de orden/fraserna sa att bara produktinformationen star kvar (t.ex. 'Uppgifter ur registret: X' -> 'X'; en hel rad/etikett som bara sager att data kommer fran registret tas bort). Meningar som blir ofullstandiga skrivs om minimalt. Ingen annan text, inga varden, inget flode andras. Variabelnamn, API-vagar, kommentarer och serverkod (startklart/) rors inte - bara text kunden ser i webblasaren.
3. Hittas kundsynlig 'register'-text i genererade handlingar (PDF via startklart/generators/): andra INTE, redovisa fil:rad under Forslag (Max beslutar).
4. Cacheversion hojs enligt befintligt monster om JS andras (tests/test_cacheversion_519.py).
Nyckelord: registret.

## BBO — tester
1. Ny tests/test_inget_register_648.py: static/index.html och static/js/*.js innehaller inte kundsynlig text med 'ur registret'/'fran registret'/'produktregistret' (avgransa till strangliteraler/HTML-text sa variabelnamn inte traffas).
2. Kor riktat: den nya filen + alla tests/*.py som innehaller 'registret' eller 'register' (grep -il) + tests/test_cacheversion_519.py. Fallerar ett BEFINTLIGT test for att det kraver den gamla texten: andra INTE testet, STOPP for commit, redovisa testnamn och rad.
3. Hela sviten EXAKT EN GANG (bash scripts/svit.sh 648). Krav: failed == 0 eller bara kanda instabila (362, 475, 463, 355) grona vid seriell omkorning.
4. Skarmbild av produktvalet for eldstad efter vald modell (lokal server, MEJL_TRANSPORT=mock, Playwright, 390 px bredd) till output/korningar/648/produktval.png; las med Read och beskriv.
Nyckelord: passed.

## BBP — avslut
Commit pa main med 648 i meddelandet, push. git status ren. Rapport output/korningar/648/rapport.md med git show --stat --format= for commiten.
Nyckelord: SAMLAT.
