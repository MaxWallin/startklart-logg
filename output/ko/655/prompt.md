Session 655 — Natt: vakten ser sessioner med bokstavssuffix (en rad i scripts/ko/vakt.py + nytt test). Gren natt/2026-11-27. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/655_natt_vakt_suffix.md (1729 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns output/ko/654/PAGAR utan KLAR eller AVBRUTEN: STOPP direkt (inget andras).

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash, aldrig git reset, aldrig git clean. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Arbetet sker pa befintlig gren natt/2026-11-27, INGET committas eller pushas pa main; ingen merge. Sist: git checkout main (ren). Bara scripts/ko/vakt.py (exakt raden i patchen) och den nya filen tests/test_vakt_sessionsnamn_655.py far andras. Kor inte vakten eller bevakaren, inga launchctl-kommandon, starta eller stoppa inga processer. output/ko/ rors inte. Ingen deploy, inga mejl, inget natverk utover git fetch/push, inga kommandon mot servern eller VPS, inget mot Neon. Hooken, .claude/, config/, startklart/, static/ och befintliga tester rors inte. HELA SVITEN KORS INTE. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Hanger eller misslyckas git push: STOPP direkt - las ALDRIG inloggningsuppgifter. Las aldrig hemligheter ur .env. Hogst 60 rader per Write/Edit. Ren ASCII-Python, enkla citattecken, inga kommentarer i try/except. Effektivt, spara tokens. Avsluta utan fragor.

Tillatna testandringar: tests/test_vakt_sessionsnamn_655.py (ny fil)

Beteckningar:
BCE — fix
BCF — test och avslut

Nyckelord:
BCE: suffix
BCF: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/655/rapport.md.
Rapportrad: BCE, BCF
Sist i rapporten: HEAD natt/2026-11-27, origin/natt/2026-11-27, origin/main och git branch --show-current (ska vara main), sedan raden SAMLAT. VPS ej kontrollerad.
