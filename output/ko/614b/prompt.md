Session 614b — Skorstenshojd: hanvisningar enligt formulering A (BFS 2024:7 + tillverkarnas anvisningar), berakningen oforandrad. Gren main. Ingen deploy.
Regeländring godkänd: _kanda_forekomster
Regeländring godkänd: kontrollplan_eldstad
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/614b_formulering_a.md (2754 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Las aven output/korningar/614/rapport.md.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Gren main. Ingen deploy, inga riktiga mejl (MEJL_TRANSPORT=mock), inga kommandon mot servern eller VPS, inget mot produktionen, inget mot Neon. Stang aldrig av TLS-verifiering. Hooken, .claude/, config/, docs/regler, data/byggr och startklart/data/kommuner rors inte; i data/regler far BARA kontrollplan_eldstad.json och _sparrar/kanda_forekomster.json andras; skorstenshojd_nvi3000.json och berakningen i startklart/rules/nvi3000.py rors inte. Lokal server bara via bash scripts/server.sh. Svit bara via bash scripts/svit.sh 614b, EN gang. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP for den delen. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer (server.sh stop tillatet). Hanger eller misslyckas git push: STOPP direkt - las ALDRIG inloggningsuppgifter. Las aldrig hemligheter ur .env. Hogst 60 rader per Write/Edit. Ren ASCII-Python, enkla citattecken, inga kommentarer i try/except. Effektivt. Avsluta utan fragor.

Tillatna testandringar: tests/test_kommunprofil_2380_595.py, tests/test_skorstenshojd_544.py, tests/test_befintlig_skorsten_424.py, tests/test_not_layout_496b.py, tests/test_visa_skorsten_472.py, tests/test_steg4_rader_414.py, tests/test_fasadlayout_449.py, tests/test_fasad_nvi3000_408.py, tests/test_fasadvarning_varfor_589.py, tests/test_rattning_425.py, tests/test_not_under_nock_496.py, tests/data/kontrollplan_eldstad_befintlig_fore.txt, tests/test_entreprenor_bara_namn_591.py

Beteckningar:
AUM — texterna
AUN — prova
AUO — avslut

Nyckelord:
AUM: tillverkarnas anvisningar
AUN: SVIT RESULTAT
AUO: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/614b/rapport.md.
Rapportrad: AUM, AUN, AUO
Sist i rapporten: HEAD main, origin/main och git branch --show-current (ska vara main), sedan raden SAMLAT. VPS ej kontrollerad.
