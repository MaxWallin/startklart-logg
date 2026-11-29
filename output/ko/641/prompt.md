Session 641 — Kartlaggning: eldstadens invandiga placering syns inte i fasadritningen. Ingen kodandring, ingen commit, ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/641_eldstad_invandig_syns_inte.md (2844 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns output/ko/639d/PAGAR utan KLAR eller AVBRUTEN: STOPP direkt (inget andras).

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. INGEN kod andras, inget committas eller pushas, ingen merge, ingen ny gren; aldre versioner bara som git worktree under /tmp/sk641_<hash>, borttagna sist. git status i /Users/max/StartKlart ren fore och efter. Ingen deploy, inga riktiga mejl (MEJL_TRANSPORT=mock, aldrig KUNDFLODE=1 lokalt), inga kommandon mot servern eller VPS, inget mot produktionen, inga skrivningar mot Neon. Lokal server bara port 8041. Stang aldrig av TLS-verifiering. Bara output/kartlaggning_641/ far skrivas. HELA SVITEN KORS INTE. Pilotkoder och hemligheter skrivs aldrig ut. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP for den delen. Fel: redovisa. Status OK bara nar orsaken ar visad med bevis, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Las aldrig inloggningsuppgifter eller .env. Hogst 60 rader per Write/Edit. Ren ASCII-Python, enkla citattecken, inga kommentarer i try/except. Effektivt, spara tokens. Avsluta utan fragor.

Beteckningar:
BAZ — aterskapa och hitta forsta commit
BBA — orsak och forslag
BBB — avslut

Nyckelord:
BAZ: forsta
BBA: orsak
BBB: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/641/rapport.md.
Rapportrad: BAZ, BBA, BBB
Sist i rapporten: HEAD main, origin/main, git status (ska vara ren), sedan raden SAMLAT. VPS ej kontrollerad.
