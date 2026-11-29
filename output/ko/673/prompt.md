Session 673 — Natt: skordaren PDF-filnamn som bilageindikation och 2380 via sok_kommun.py. Gren natt/2026-11-28. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/673_natt_skordare_pdf_2380.md (2526 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns output/ko/672/PAGAR utan KLAR eller AVBRUTEN: STOPP direkt (inget andras).

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash, aldrig git reset, aldrig git clean. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Gren natt/2026-11-28 skapas fran origin/main, INGET committas eller pushas pa main; ingen merge. Sist: git checkout main (ren). Ingen deploy, inga riktiga mejl, inga kommandon mot servern eller VPS, inget mot produktionen, inget mot Neon. Natverk bara las-bara GET mot kommunernas publika webbplatser (robots.txt per URL, minst 1 s mellan anrop, hogst 15 per kommun) och WebSearch; PDF-filer laddas aldrig ner; ingen inloggning, inga formular, inga e-tjanster. Stang aldrig av TLS-verifiering. Hooken, .claude/, config/, data/regler, docs/regler, startklart/, static/, tests/fixtures och requirements.txt rors inte. Bara scripts/skordare_290/, tests/test_skordare_621.py och output/kartlaggning_621/ far andras. Inga kundtexter andras. Befintliga testforvantningar andras inte. HELA SVITEN KORS INTE. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP for den delen. Fel: redovisa. Status OK bara nar det provats och malet natts, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Hanger eller misslyckas git push: STOPP direkt - las ALDRIG inloggningsuppgifter. Las aldrig hemligheter ur .env. Hogst 60 rader per Write/Edit. Ren ASCII-Python, enkla citattecken, inga kommentarer i try/except. Effektivt, spara tokens. Avsluta utan fragor.

Tillatna testandringar: tests/test_skordare_621.py (bara nya tester)

Beteckningar:
BEN — grund
BEO — PDF-filnamn och 2380
BEP — kalibrering och avslut

Nyckelord:
BEN: natt/2026-11-28
BEO: pdf-indikation
BEP: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/673/rapport.md.
Rapportrad: BEN, BEO, BEP
Sist i rapporten: HEAD natt/2026-11-28, origin/natt/2026-11-28, origin/main och git branch --show-current (ska vara main), sedan raden SAMLAT. VPS ej kontrollerad.
