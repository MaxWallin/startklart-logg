Session 640 — Natt: skordaren h2/h3-sektion och Ostersund. Gren natt/2026-11-26. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/640_skordare_rubriker_ostersund.md (2587 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns output/ko/639/PAGAR utan KLAR eller AVBRUTEN: STOPP direkt (inget andras).

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Gren natt/2026-11-26 skapas fran origin/main, INGET committas eller pushas pa main; ingen merge. Sist: git checkout main (ren). Ingen deploy, inga riktiga mejl, inga kommandon mot servern eller VPS, inget mot produktionen, inget mot Neon. Natverk bara las-bara GET mot kommunernas publika webbplatser (robots.txt per URL, minst 1 s mellan anrop, hogst 15 per kommun) och WebSearch; ingen inloggning, inga formular, inga e-tjanster utover att lasa publika sidor. Stang aldrig av TLS-verifiering. Hooken, .claude/, config/, data/regler, docs/regler, startklart/, static/, tests/fixtures och requirements.txt rors inte. Bara scripts/skordare_290/, tests/test_skordare_621.py och output/kartlaggning_621/ far andras. Inga kundtexter andras. HELA SVITEN KORS INTE. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP for den delen. Fel: redovisa. Status OK bara nar det provats och malet natts, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Hanger eller misslyckas git push: STOPP direkt - las ALDRIG inloggningsuppgifter. Las aldrig hemligheter ur .env. Hogst 60 rader per Write/Edit. Ren ASCII-Python, enkla citattecken, inga kommentarer i try/except. Effektivt, spara tokens. Avsluta utan fragor.

Tillatna testandringar: tests/test_skordare_621.py

Beteckningar:
BAW — grund
BAX — rubriker och sektion
BAY — kalibrering och avslut

Nyckelord:
BAW: natt/2026-11-26
BAX: sektion
BAY: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/640/rapport.md.
Rapportrad: BAW, BAX, BAY
Sist i rapporten: HEAD natt/2026-11-26, origin/natt/2026-11-26, origin/main och git branch --show-current (ska vara main), sedan raden SAMLAT. VPS ej kontrollerad.
