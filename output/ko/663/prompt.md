Session 663 — Skydd C2a omtag 3: konstruktionshandling pa servern + utred test_sidnamn_532. Pa main, ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/663_skydd_c2a_omtag3.md (2604 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns output/ko/662/PAGAR utan KLAR eller AVBRUTEN: STOPP direkt (inget andras).

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash, aldrig git reset, aldrig git clean, aldrig git push --force. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Commit och push pa main utan fraga; ingen merge, ingen annan gren. Ingen deploy, inga riktiga mejl (MEJL_TRANSPORT=mock, aldrig KUNDFLODE=1 i en lokal server utan mock), inga kommandon mot servern eller VPS, inget mot produktionen, inga skrivningar mot Neon. Stang aldrig av TLS-verifiering. Hooken, .claude/, config/, data/regler, docs/regler, kommunprofilerna och requirements.txt rors inte. Kor inte vakten eller bevakaren, inga launchctl-kommandon. output/ko/ rors inte. Sviten EXAKT EN GANG (nohup & disown + sleep i forgrunden). Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP for den delen. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Hanger git push: STOPP, las aldrig inloggningsuppgifter eller .env. Hogst 60 rader per Write/Edit. Ren ASCII-Python, enkla citattecken, inga kommentarer i try/except. Effektivt, spara tokens. Avsluta utan fragor. Bara startklart/rules/konstruktionshandling.py, startklart/routes/eldstad.py, static/js/eldstad.js, static/index.html (cacheversion), tests/fixtures/konstruktionshandling_651.json och testfilerna pa raden Tillatna testandringar far andras (plus output/korningar/663/ och output/parkerat_651/). startklart/routes/produkter.py och nyckeln tung_eldstad_kg rors inte.

Tillatna testandringar: tests/test_konstruktionshandling_651.py tests/fixtures/konstruktionshandling_651.json tests/test_frontend_sektioner.py tests/test_frontend_eldstad_behavior.py tests/test_kh_kundflode_522.py tests/test_sidnamn_532.py

Beteckningar:
BDA — orsak
BDB — rattning
BDC — svit, bild och commit

Nyckelord:
BDA: orsak
BDB: hjalptext
BDC: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/663/rapport.md.
Rapportrad: BDA, BDB, BDC
Sist i rapporten: HEAD main, origin/main, git status (ska vara ren), sedan raden SAMLAT. VPS ej kontrollerad.
