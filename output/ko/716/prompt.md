Session 716 - LAS-BAR jamforelse: inloggad kartlaggning 2026-11-30 (10 kommuner) mot kommunprofiler och kundguide. Inga andringar.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/716_kartlaggning_mot_profiler.md (2931 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP. Finns output/ko/715/PAGAR utan KLAR eller AVBRUTEN: STOPP direkt (inget andras).

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar, git -C). Aldrig git stash/reset/clean/push --force. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Inga andringar i kod, profiler, data eller tester; bara nya filer under output/kartlaggning_716/ och output/korningar/716/. Inga commits. HELA SVITEN KORS INTE. Ingen deploy, inga mejl, inget mot servrar eller Neon, inga ssh-kommandon, ingen webblasare. Kor inte vakten eller bevakaren, inga launchctl-kommandon. output/ko/ rors inte. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Avsluta utan fragor.

Beteckningar:
BIV - jamforelse
BIW - avslut

Nyckelord:
BIV: diff.md
BIW: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/716/rapport.md.
Rapportrad: BIV, BIW
Sist i rapporten: HEAD main, origin/main, git status. VPS ej kontrollerad.
