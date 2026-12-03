Session 756 - LAS-BAR jamforelse inloggad kartlaggning Fas C (7 kommuner i Stockholms lan) mot profiler och kundguide. Inga commits. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/756_fasC_diff.md (3051 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns en annan PAGAR utan KLAR eller AVBRUTEN i output/ko/: STOPP direkt (inget andras).

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar, git -C). Aldrig git stash, git reset, git clean, checkout av filer eller push. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. INGET committas eller pushas. Inga andringar i kod, profiler, data, config eller tester; bara nya filer under output/kartlaggning_756/ och output/korningar/756/. HELA SVITEN KORS INTE. Ingen deploy, inga mejl, inget mot servrar, VPS eller Neon, inga ssh-kommandon, ingen webblasare, inget natverk. Kor inte vakten eller bevakaren, inga launchctl-kommandon. output/ko/ rors inte. Las aldrig .env eller lokal_hemligt/; kor aldrig git credential, security, gh auth eller keychain-kommandon. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor, TaskOutput eller run_in_background. Doda aldrig processer. Hogst 60 rader per Write/Edit. Ren ASCII-Python, enkla citattecken, inga kommentarer i try/except. Spara tokens. Avsluta utan fragor.

Beteckningar:
BNM - jamforelse
BNN - avslut

Nyckelord:
BNM: diff.md
BNN: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/756/rapport.md.
Rapportrad: BNM, BNN
Sist i rapporten: HEAD main, origin/main, git branch --show-current (ska vara main), git status. VPS ej kontrollerad.
