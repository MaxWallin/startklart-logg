Session 737 - Natt: LAS-BAR jamforelse inloggad kartlaggning fas B (7 kommuner) mot kommunprofiler och kundguide. Gren natt/2026-12-02. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/737_natt_fasB_diff.md (3023 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns en annan PAGAR utan KLAR eller AVBRUTEN i output/ko/: STOPP direkt (inget andras).

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar, git -C). Aldrig git stash, git reset, git clean eller push --force. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Bash-anrop med git push: timeout 600000 ms. INGET committas eller pushas pa main; ingen merge; enda push ar grenen natt/2026-12-02 i BLI. Inga andringar i kod, profiler, data, config eller tester; bara nya filer under output/kartlaggning_737/ och output/korningar/737/. HELA SVITEN KORS INTE. Ingen deploy, inga mejl, inget mot servrar, VPS eller Neon, inga ssh-kommandon, ingen webblasare, inget natverk utom git. Kor inte vakten eller bevakaren, inga launchctl-kommandon. output/ko/ rors inte. Las aldrig .env eller lokal_hemligt/; kor aldrig git credential, security, gh auth eller keychain-kommandon. Hanger eller misslyckas git push: STOPP. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor, TaskOutput eller run_in_background. Doda aldrig processer. Hogst 60 rader per Write/Edit. Ren ASCII-Python, enkla citattecken, inga kommentarer i try/except. Spara tokens. Avsluta utan fragor.

Beteckningar:
BLI - gren
BLJ - jamforelse
BLK - avslut

Nyckelord:
BLI: natt/2026-12-02
BLJ: diff.md
BLK: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/737/rapport.md.
Rapportrad: BLI, BLJ, BLK
Sist i rapporten: HEAD main, origin/main, origin/natt/2026-12-02, git branch --show-current (ska vara main), git status. VPS ej kontrollerad.
