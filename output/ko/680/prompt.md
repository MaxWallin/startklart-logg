Session 680 — Skydd: minifiering av static/js i Docker-bygget (esbuild). Pa main, ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/680_minifiering_esbuild.md (3528 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns output/ko/679/PAGAR utan KLAR eller AVBRUTEN: STOPP direkt (inget andras).

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash, aldrig git reset, aldrig git clean, aldrig git push --force. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Commit och push pa main utan fraga; ingen merge, ingen annan gren. Ingen deploy, inga riktiga mejl (MEJL_TRANSPORT=mock, aldrig KUNDFLODE=1 i en lokal server utan mock), inga kommandon mot servern eller VPS, inget mot produktionen, inga skrivningar mot Neon. Stang aldrig av TLS-verifiering. Hooken, .claude/, config/, data/regler, docs/regler, kommunprofilerna och requirements.txt rors inte. Ingen docker build mot servern; lokalt far docker bara anvandas for esbuild-kommandot i specen. Kor inte vakten eller bevakaren, inga launchctl-kommandon. output/ko/ rors inte. Sviten EXAKT EN GANG (nohup & disown + sleep i forgrunden). Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP for den delen. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Hanger git push: STOPP, las aldrig inloggningsuppgifter eller .env. Hogst 60 rader per Write/Edit. Ren ASCII-Python, enkla citattecken, inga kommentarer i try/except. Effektivt, spara tokens. Avsluta utan fragor. Bara Dockerfile, static/index.html (cacheversion), static/js/ (TILLFALLIGT under BFG, aterstalld fore commit) och testfilerna pa raden Tillatna testandringar far andras (plus output/korningar/680/ och output/parkerat_680/).

Tillatna testandringar: tests/test_dockerfile_python_306.py tests/test_minifiering_680.py

Beteckningar:
BFF — Dockerfile och lokal minifiering
BFG — svit med minifierade filer
BFH — tester och commit

Nyckelord:
BFF: esbuild
BFG: minifierad
BFH: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/680/rapport.md.
Rapportrad: BFF, BFG, BFH
Sist i rapporten: HEAD main, origin/main, git status (ska vara ren), git diff --stat de20950..HEAD -- static/js (ska vara tom), sedan raden SAMLAT. VPS ej kontrollerad.
