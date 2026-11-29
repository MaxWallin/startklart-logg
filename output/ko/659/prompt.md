Session 659 — Skydd C2a omtag: konstruktionshandling-beslutet till servern (Max Godkanns testandringar). Pa main, ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/659_skydd_c2a_omtag.md (3499 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns output/ko/658/PAGAR utan KLAR eller AVBRUTEN: STOPP direkt (inget andras).

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash, aldrig git reset, aldrig git clean, aldrig git push --force. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Commit och push pa main utan fraga; ingen merge, ingen annan gren. Ingen deploy, inga riktiga mejl (MEJL_TRANSPORT=mock, aldrig KUNDFLODE=1 i en lokal server utan mock), inga kommandon mot servern eller VPS, inget mot produktionen, inga skrivningar mot Neon. Stang aldrig av TLS-verifiering. Hooken, .claude/, config/, data/regler, docs/regler, kommunprofilerna och requirements.txt rors inte. Kor inte vakten eller bevakaren, inga launchctl-kommandon. output/ko/ rors inte. Sviten EXAKT EN GANG (nohup & disown + sleep i forgrunden). Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP for den delen. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Hanger git push: STOPP, las aldrig inloggningsuppgifter eller .env. Hogst 60 rader per Write/Edit. Ren ASCII-Python, enkla citattecken, inga kommentarer i try/except. Effektivt, spara tokens. Avsluta utan fragor. Bara startklart/rules/konstruktionshandling.py, startklart/routes/eldstad.py, static/js/eldstad.js, static/index.html (cacheversion), tests/fixtures/konstruktionshandling_651.json och de tillatna testfilerna far andras (plus output/korningar/659/ och output/parkerat_651/). startklart/routes/produkter.py och nyckeln tung_eldstad_kg rors inte.

Tillatna testandringar: tests/test_konstruktionshandling_651.py tests/fixtures/konstruktionshandling_651.json (nya) tests/test_frontend_sektioner.py (de 2 namngivna testerna) tests/test_frontend_eldstad_behavior.py (de 7 test_kh_c6_-testerna) tests/test_kh_kundflode_522.py (test_b_montor_tung_utanpaliggande_sec_synlig)

Beteckningar:
BCN — patch
BCO — 400 bort ur JS
BCP — testandringar
BCQ — svit, bild och commit

Nyckelord:
BCN: patch
BCO: trosk
BCP: forvantning
BCQ: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/659/rapport.md.
Rapportrad: BCN, BCO, BCP, BCQ
Sist i rapporten: HEAD main, origin/main, git status (ska vara ren), sedan raden SAMLAT. VPS ej kontrollerad.
