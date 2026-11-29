Session 662 — 647/648 omtag 2: Vald byggnad + BYA-text + inget registret i produktvalet, alla testfiler uttryckligen tillatna. Pa main, ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/662_vald_byggnad_omtag2.md (3408 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns output/ko/661/PAGAR utan KLAR eller AVBRUTEN: STOPP direkt (inget andras).

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash, aldrig git reset, aldrig git clean, aldrig git push --force. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Commit och push pa main utan fraga; ingen merge, ingen annan gren. Ingen deploy, inga riktiga mejl (MEJL_TRANSPORT=mock, aldrig KUNDFLODE=1 i en lokal server utan mock), inga kommandon mot servern eller VPS, inget mot produktionen, inga skrivningar mot Neon. Stang aldrig av TLS-verifiering. Hooken, .claude/, config/, data/regler, docs/regler, kommunprofilerna och requirements.txt rors inte. Kor inte vakten eller bevakaren, inga launchctl-kommandon. output/ko/ rors inte. Sviten EXAKT EN GANG (nohup & disown + sleep i forgrunden). Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP for den delen. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Hanger git push: STOPP, las aldrig inloggningsuppgifter eller .env. Hogst 60 rader per Write/Edit. Ren ASCII-Python, enkla citattecken, inga kommentarer i try/except. Effektivt, spara tokens. Avsluta utan fragor. Bara filerna i output/parkerat_647_648/658.patch, static/index.html (cacheversion) och testfilerna pa raden Tillatna testandringar far andras. Plus output/korningar/662/ och output/parkerat_647_648/.

Tillatna testandringar: tests/test_visa_hamtade_470.py tests/test_fastighetstyp_tilluft_469.py tests/test_visa_skorsten_472.py tests/test_ordning_steg3_284.py tests/test_faktaruta_rokror_387.py tests/test_frontend_kontrakt.py tests/test_rokror_stos150_282.py tests/test_rokror_forifyllning_211.py tests/test_rokror_alternativ_297.py tests/test_stosledtext_219.py tests/test_paket_a_466.py tests/test_matt_ruta_189.py tests/test_vald_byggnad_647.py tests/test_inget_register_648.py

Beteckningar:
BCX — patch
BCY — testandringar
BCZ — svit, bild och commit

Nyckelord:
BCX: patch
BCY: forvantning
BCZ: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/662/rapport.md.
Rapportrad: BCX, BCY, BCZ
Sist i rapporten: HEAD main, origin/main, git status (ska vara ren), sedan raden SAMLAT. VPS ej kontrollerad.
