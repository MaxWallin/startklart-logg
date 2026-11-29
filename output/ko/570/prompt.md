Session 570 — Ta in natt/2026-11-19 (564) i main via cherry-pick. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/570_cherrypick_natt_2026-11-19.md (1507 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash. sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Bara cherry-pick av 08b28f3 till main och push. Ingen deploy, inga riktiga mejl, mejl_demo_541.py kors aldrig, inga kommandon mot servern, inget mot produktionen, inget mot Neon. Hooken, .claude/, data/regler, docs/regler och data/byggr rors inte. Inga tester andras eller kors. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Hanger eller misslyckas git push: STOPP direkt — las ALDRIG inloggningsuppgifter. Las aldrig hemligheter/varden ur .env. Push till main utan fraga, avsluta utan fragor.

Tillatna testandringar: inga

Beteckningar:
ANP — kontroll
ANQ — cherry-pick
ANR — avslut

Nyckelord:
ANP: 08b28f3
ANQ: cherry-pick
ANR: rapport.md

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/570/rapport.md.
Rapportrad: ANP, ANQ, ANR
Sist i rapporten: HEAD lokalt (main), origin/main och origin/natt/2026-11-19 (VPS ej kontrollerad), sedan raden SAMLAT.
