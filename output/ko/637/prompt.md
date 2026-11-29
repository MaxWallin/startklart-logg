Session 637 - Skordaren: 11 av 11 pilotkommuner + bilagerubriker. Gren main. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/637_skordare_11av11.md (2073 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Gren main; borja med git status - smutsig arbetskopia: STOPP. HEAD main ska vara origin/main; redovisa git log -1. Ingen deploy, inga riktiga mejl (MEJL_TRANSPORT=mock), inga kommandon mot servern eller VPS, inget mot produktionen, mot Neon bara SELECT. Kor vack_neon.py fore serverstart. Lokal server bara via bash scripts/server.sh. Stang aldrig av TLS-verifiering. Hooken, .claude/, config/, data/regler och docs/regler rors inte. Bara scripts/skordare_290/, tests/test_skordare_621.py och output/kartlaggning_621/ far andras. startklart/ rors inte. data/byggr, static/ och requirements.txt rors inte. Natverk: bara publika kommunsidor, robots.txt respekteras, 1 s mellan anrop. HELA SVITEN KORS INTE. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP for den delen. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer (server.sh stop tillatet). Hanger eller misslyckas git push: STOPP direkt - las ALDRIG inloggningsuppgifter. Las aldrig hemligheter ur .env. Hogst 60 rader per Write/Edit. Ren ASCII-Python, enkla citattecken, inga kommentarer i try/except. Effektivt. Avsluta utan fragor.

Tillatna testandringar: tests/test_skordare_621.py

Beteckningar:
BAF — 11 av 11
BAG — bilagerubriker
BAH — prova och avslut

Nyckelord:
BAF: citat
BAG: bilaga_rader
BAH: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/637/rapport.md.
Rapportrad: BAF, BAG, BAH
Sist i rapporten: HEAD main, origin/main och git branch --show-current (ska vara main), sedan raden SAMLAT. VPS ej kontrollerad.
