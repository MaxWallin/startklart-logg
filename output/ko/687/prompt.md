Session 687 - A-matt-validering pa servern (hogst 6,0 m). Pa main, ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/687_amatt_servervalidering.md (3036 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns output/ko/686/PAGAR utan KLAR eller AVBRUTEN: STOPP direkt (inget andras).

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash, aldrig git reset, aldrig git clean, aldrig git push --force. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Commit och push pa main utan fraga; ingen merge, ingen annan gren. Ingen deploy, inga riktiga mejl (MEJL_TRANSPORT=mock overallt, aldrig KUNDFLODE=1 i en lokal server utan mock), inga kommandon mot servern eller VPS, inget mot produktionen, inga skrivningar mot Neon. Stang aldrig av TLS-verifiering. Hooken, .claude/, data/regler, docs/regler, kommunprofilerna och requirements.txt rors inte. static/ rors inte. Kor inte vakten eller bevakaren, inga launchctl-kommandon. output/ko/ rors inte. Sviten EXAKT EN GANG (nohup & disown + sleep i forgrunden). Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP for den delen. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Hanger git push: STOPP, las aldrig inloggningsuppgifter eller .env. Hogst 60 rader per Write/Edit. Ren ASCII-Python, enkla citattecken, inga kommentarer i try/except. Effektivt, spara tokens. Avsluta utan fragor. Bara startklart/routes/eldstad.py och testfilerna pa raden Tillatna testandringar far andras (plus output/korningar/687/ och output/parkerat_687/).

Tillatna testandringar: tests/test_amatt_grans_687.py

Beteckningar:
BGC - kod
BGD - tester
BGE - svit och commit

Nyckelord:
BGC: amatt
BGD: tester
BGE: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/687/rapport.md.
Rapportrad: BGC, BGD, BGE
Sist i rapporten: HEAD main, origin/main, git status (ska vara ren), sedan raden SAMLAT. VPS ej kontrollerad.
