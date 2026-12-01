Session 709 — Natt: skordaren andra pass via startsidan (forts. 706). Gren natt/2026-11-30. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/709_natt_pass2_startsida.md (3093 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns output/ko/708/PAGAR utan KLAR eller AVBRUTEN: STOPP direkt (inget andras).

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash, aldrig git reset, aldrig git clean. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Satt Bash-timeout 600000 for andra_pass-anropen och git push, hall varje anrop under 9 min (--max-sekunder 480). Gren natt/2026-11-30 finns (checkout + pull --ff-only), INGET committas eller pushas pa main; ingen merge. Sist: git checkout main (ren). Ingen deploy, inga riktiga mejl, inga kommandon mot servern eller VPS, inget mot produktionen, inget mot Neon. Natverk bara las-bara GET mot kommunernas publika webbplatser via hamta.py (robots.txt per URL, minst 1 s mellan anrop per vard, hogst 15 per kommun); ingen WebSearch; PDF-filer laddas aldrig ner; ingen inloggning, inga formular, inga e-tjanster. Stang aldrig av TLS-verifiering. Hooken, .claude/, config/ (bara lasas), output/kartlaggning_685/ (bara lasas), data/regler, docs/regler, startklart/, static/, tests/fixtures och requirements.txt rors inte. Bara scripts/skordare_290/, tests/test_skordare_621.py, output/kartlaggning_706/ och output/kartlaggning_621/cache/ far andras. Inga kundtexter, kommunprofiler eller nivaer andras. Befintliga testforvantningar andras inte. HELA SVITEN KORS INTE. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP for den delen. Fel: redovisa. Status OK bara nar det provats och malet natts, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Hanger eller misslyckas git push: STOPP direkt - las ALDRIG inloggningsuppgifter. Las aldrig hemligheter ur .env. Hogst 60 rader per Write/Edit. Ren ASCII-Python, enkla citattecken, inga kommentarer i try/except. Effektivt, spara tokens. Avsluta utan fragor.

Tillatna testandringar: tests/test_skordare_621.py (bara nya tester)

Beteckningar:
BIC — grund
BID — startsidelage
BIE — korning, kalibrering och avslut

Nyckelord:
BIC: natt/2026-11-30
BID: pass2_start
BIE: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/709/rapport.md.
Rapportrad: BIC, BID, BIE
Sist i rapporten: HEAD natt/2026-11-30, origin/natt/2026-11-30, origin/main och git branch --show-current (ska vara main), sedan raden SAMLAT. VPS ej kontrollerad.
