Session 733 - Pilotkontroll efter deploy 730 + Lidingo bygglov-kontroll. Las-bar: inga kodandringar, inga commits, ingen deploy, inga mejl.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/733_pilotkontroll_lidingo.md (2195 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns output/ko/732/PAGAR utan KLAR eller AVBRUTEN: STOPP direkt.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar). Aldrig git stash, reset, clean, rebase, commit eller push. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Inga filer utanfor output/korningar/733/ andras. Inga ssh/scp/rsync, ingen deploy, inga mejl, inget mot produktionen eller Neon, ingen webblasare mot produktionen. HELA SVITEN KORS INTE. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor, TaskOutput eller run_in_background. Doda aldrig processer; las aldrig inloggningsuppgifter eller .env. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP. Avsluta utan fragor.

Beteckningar:
BKY - pilotkontroll
BKZ - Lidingo 0186

Nyckelord:
BKY: PASS
BKZ: Lidingo

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/733/rapport.md.
Rapportrad: BKY, BKZ
Sist i rapporten: HEAD lokalt, origin/main, git status (ska vara ren).
