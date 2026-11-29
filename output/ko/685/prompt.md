Session 685 — Natt: niva 1 for alla 290 (skordaren over kommun_register.csv) och 0117-regel. Gren natt/2026-11-29. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/685_natt_niva1_290.md (4115 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns output/ko/684/PAGAR utan KLAR eller AVBRUTEN: STOPP direkt (inget andras).

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash, aldrig git reset, aldrig git clean. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Satt Bash-timeout 600000 for kor_290-anropen och hall varje anrop under 9 min (--max-sekunder 480). Gren natt/2026-11-29 skapas fran origin/main, INGET committas eller pushas pa main; ingen merge. Sist: git checkout main (ren). Ingen deploy, inga riktiga mejl, inga kommandon mot servern eller VPS, inget mot produktionen, inget mot Neon. Natverk bara las-bara GET mot kommunernas publika webbplatser via hamta.py (robots.txt per URL, minst 1 s mellan anrop per vard, hogst 15 per kommun); ingen WebSearch i denna session; PDF-filer laddas aldrig ner; ingen inloggning, inga formular, inga e-tjanster. Stang aldrig av TLS-verifiering. Hooken, .claude/, config/ (bara lasas), data/regler, docs/regler, startklart/, static/, tests/fixtures och requirements.txt rors inte. Bara scripts/skordare_290/, tests/test_skordare_621.py, output/kartlaggning_685/ och output/kartlaggning_621/cache/ far andras. Inga kundtexter, kommunprofiler eller nivaer andras. Befintliga testforvantningar andras inte. HELA SVITEN KORS INTE. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP for den delen. Fel: redovisa. Status OK bara nar det provats och malet natts, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Hanger eller misslyckas git push: STOPP direkt - las ALDRIG inloggningsuppgifter. Las aldrig hemligheter ur .env. Hogst 60 rader per Write/Edit. Ren ASCII-Python, enkla citattecken, inga kommentarer i try/except. Effektivt, spara tokens. Avsluta utan fragor.

Tillatna testandringar: tests/test_skordare_621.py (bara nya tester)

Beteckningar:
BFX — grund
BFY — 0117-regel och kor_290.py
BFZ — korning, kalibrering och avslut

Nyckelord:
BFX: natt/2026-11-29
BFY: kor_290
BFZ: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/685/rapport.md.
Rapportrad: BFX, BFY, BFZ
Sist i rapporten: HEAD natt/2026-11-29, origin/natt/2026-11-29, origin/main och git branch --show-current (ska vara main), sedan raden SAMLAT. VPS ej kontrollerad.
