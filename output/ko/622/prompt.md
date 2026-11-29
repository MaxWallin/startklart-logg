Session 622 - Sla ihop natt/2026-11-24 (620, 621, 621b) till main, fast-forward. Bara verktyg. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/622_merge_natt_2026-11-24.md (1321 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Gren main. Inga kodandringar utover mergen. Ingen deploy, inga riktiga mejl, inga kommandon mot servern eller VPS, inget mot produktionen, inget mot Neon. Stang aldrig av TLS-verifiering. Hooken, .claude/, config/, data/regler, docs/regler, data/byggr och startklart/data/kommuner rors inte. HELA SVITEN KORS INTE. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Hanger eller misslyckas git push: STOPP direkt - las ALDRIG inloggningsuppgifter. Las aldrig hemligheter ur .env. Effektivt. Avsluta utan fragor.

Tillatna testandringar: inga

Beteckningar:
AWI — sla ihop
AWJ — prova
AWK — avslut

Nyckelord:
AWI: merge
AWJ: passed
AWK: SAMLAT

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/622/rapport.md.
Rapportrad: AWI, AWJ, AWK
Sist i rapporten: HEAD main, origin/main och git branch --show-current (ska vara main), sedan raden SAMLAT. VPS ej kontrollerad.
