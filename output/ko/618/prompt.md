Session 618 — Skorsten under nock: neutral Not 1 + varning till montoren. Berakningen oforandrad. Gren main. Ingen deploy.
Regeländring godkänd: _kanda_forekomster
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/618_not1_varning_nock.md (2985 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Gren main; borja med git status - smutsig arbetskopia: STOPP. Ingen deploy, inga riktiga mejl (MEJL_TRANSPORT=mock), inga kommandon mot servern eller VPS, inget mot produktionen, mot Neon bara SELECT. Kor vack_neon.py fore serverstart. Lokal server bara via bash scripts/server.sh. Stang aldrig av TLS-verifiering. Hooken, .claude/, config/, docs/regler och startklart/data rors inte; i data/regler far BARA _sparrar/kanda_forekomster.json andras; skorstenshojd_nvi3000.json och berakningen i startklart/rules/nvi3000.py rors inte. HELA SVITEN KORS INTE. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP for den delen. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer (server.sh stop tillatet). Hanger eller misslyckas git push: STOPP direkt - las ALDRIG inloggningsuppgifter. Las aldrig hemligheter ur .env. Hogst 60 rader per Write/Edit. Ren ASCII-Python, enkla citattecken, inga kommentarer i try/except. Effektivt. Avsluta utan fragor.

Tillatna testandringar: ny fil tests/test_not_under_nock_618.py, tests/test_not_under_nock_496.py, tests/test_not_layout_496b.py, tests/test_fasadvarning_varfor_589.py, tests/test_visa_skorsten_472.py, tests/test_kommunprofil_2380_595.py, tests/test_entreprenor_bara_namn_591.py

Beteckningar:
AVI — ritningen
AVJ — varningen
AVK — prova och avslut

Nyckelord:
AVI: når inte nock
AVJ: monteringsanvisningen
AVK: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/618/rapport.md.
Rapportrad: AVI, AVJ, AVK
Sist i rapporten: HEAD main, origin/main och git branch --show-current (ska vara main), sedan raden SAMLAT. VPS ej kontrollerad.
