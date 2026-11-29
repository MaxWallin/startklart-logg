Session 621b — Natt: rattning av skordaren (djupa eldstadssidor, ratt kommunnamn, bara relevanta bilagor). Gren natt/2026-11-24. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/621b_skordare_djup.md (3026 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Saknas output/ko/621/KLAR: STOPP direkt (inget andras).

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Gren natt/2026-11-24, INGET committas eller pushas pa main; ingen merge. Sist: git checkout main (ren). Ingen deploy, inga riktiga mejl, inga kommandon mot servern eller VPS, inget mot produktionen, inget mot Neon. Natverk bara las-bara GET mot kommunernas publika webbplatser (robots.txt, minst 1 s mellan anrop, hogst 15 per kommun) och WebSearch; ingen inloggning, inga formular, inga e-tjanster. Stang aldrig av TLS-verifiering. Hooken, .claude/, config/, data/regler, docs/regler, startklart/data/byggr, startklart/data/kommuner, startklart/, static/ och tests/fixtures rors inte. Inga kundtexter andras. HELA SVITEN KORS INTE. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP for den delen. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Hanger eller misslyckas git push: STOPP direkt - las ALDRIG inloggningsuppgifter. Las aldrig hemligheter ur .env. Hogst 60 rader per Write/Edit. Ren ASCII-Python, enkla citattecken, inga kommentarer i try/except. Effektivt, spara tokens. Avsluta utan fragor.

Tillatna testandringar: tests/test_skordare_621.py

Beteckningar:
AWE — grund
AWF — djup
AWG — prova
AWH — avslut

Nyckelord:
AWE: titel
AWF: sitemap
AWG: kalibrering
AWH: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/621b/rapport.md.
Rapportrad: AWE, AWF, AWG, AWH
Sist i rapporten: HEAD natt/2026-11-24, origin/natt/2026-11-24, origin/main och git branch --show-current (ska vara main), sedan raden SAMLAT. VPS ej kontrollerad.
