Session 658 — 647/648 in pa main: Vald byggnad + BYA-text + inget 'ur registret' (Max Godkanns testandringar). Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/658_vald_byggnad_647_648.md (2710 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns output/ko/657/PAGAR utan KLAR eller AVBRUTEN: STOPP direkt (inget andras).

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash, aldrig git reset, aldrig git clean, aldrig git push --force. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Commit och push pa main utan fraga; ingen merge, ingen annan gren. Ingen deploy, inga riktiga mejl (MEJL_TRANSPORT=mock, aldrig KUNDFLODE=1 i en lokal server utan mock), inga kommandon mot servern eller VPS, inget mot produktionen, inga skrivningar mot Neon. Stang aldrig av TLS-verifiering. Hooken, .claude/, config/, data/regler, docs/regler, kommunprofilerna och requirements.txt rors inte. Kor inte vakten eller bevakaren, inga launchctl-kommandon. output/ko/ rors inte. Sviten EXAKT EN GANG (nohup & disown + sleep i forgrunden). Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP for den delen. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Hanger git push: STOPP, las aldrig inloggningsuppgifter eller .env. Hogst 60 rader per Write/Edit. Ren ASCII-Python, enkla citattecken, inga kommentarer i try/except. Effektivt, spara tokens. Avsluta utan fragor. Bara filerna i output/parkerat_647_648/647_648.patch, de tva nya testfilerna och de godkanda testfilerna far andras; om 469 visar sig vara funktion ocksa static/js/ for forvalet. Plus output/korningar/658/ och output/parkerat_647_648/.

Tillatna testandringar: tests/test_visa_hamtade_470.py (de 5 namngivna testerna) tests/test_fastighetstyp_tilluft_469.py (rad 295 och 304, bara om det ar visningstext) tests/test_visa_skorsten_472.py (rad 56) tests/test_vald_byggnad_647.py tests/test_inget_register_648.py (nya)

Beteckningar:
BCK — patch
BCL — testandringar
BCM — svit och commit

Nyckelord:
BCK: patch
BCL: forvantning
BCM: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/658/rapport.md.
Rapportrad: BCK, BCL, BCM
Sist i rapporten: HEAD main, origin/main, git status (ska vara ren), sedan raden SAMLAT. VPS ej kontrollerad.
