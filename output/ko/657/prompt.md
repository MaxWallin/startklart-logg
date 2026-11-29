Session 657 — Pilotkontrollen datadriven ur kommunprofilerna (testverktyg). Pa main. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/657_pilotkontroll_datadriven.md (1657 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns output/ko/656/PAGAR utan KLAR eller AVBRUTEN: STOPP direkt (inget andras).

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash, aldrig git push --force, aldrig git reset, aldrig git clean. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Bara pilotkontrollens fil under scripts/ och den nya filen tests/test_pilotkontroll_657.py far andras. startklart/, static/, config/, .claude/, hooken, kommunprofilerna och befintliga tester rors inte. Kor inte vakten eller bevakaren, inga launchctl-kommandon, starta eller stoppa inga processer. output/ko/ rors inte. Ingen deploy, inga mejl, inga kommandon mot servern eller VPS, inget mot produktionen eller Neon. HELA SVITEN KORS INTE. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Hanger git push: STOPP, las aldrig inloggningsuppgifter eller .env. Hogst 60 rader per Write/Edit. Ren ASCII-Python, enkla citattecken, inga kommentarer i try/except. Effektivt, spara tokens. Avsluta utan fragor.

Tillatna testandringar: tests/test_pilotkontroll_657.py (ny fil)

Beteckningar:
BCI — kartlaggning
BCJ — andring och test

Nyckelord:
BCI: MATRIS
BCJ: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/657/rapport.md.
Rapportrad: BCI, BCJ
Sist i rapporten: HEAD main, origin/main, git status (ska vara ren), sedan raden SAMLAT. VPS ej kontrollerad.
