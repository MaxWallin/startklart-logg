Session 558 — Sla ihop natt/2026-11-18 i main (fast-forward). Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/558_merge_natt_2026-11-18.md (1299 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash. sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Bara fast-forward-merge av natt/2026-11-18 till main och push. Ingen deploy, inga riktiga mejl, mejl_demo_541.py kors aldrig, inga kommandon mot servern, inget mot produktionen, inget mot Neon. Hooken, .claude/, data/regler, docs/regler och data/byggr rors inte. Inga tester andras eller kors. Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Hanger eller misslyckas git push: STOPP direkt — las ALDRIG inloggningsuppgifter. Las aldrig hemligheter/varden ur .env. Push till main utan fraga, avsluta utan fragor.

Tillatna testandringar: inga

Beteckningar:
AIM — kontroll
AIN — merge
AIO — avslut

Nyckelord:
AIM: merge-base
AIN: ff-only
AIO: rapport.md

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/558/rapport.md.
Rapportrad: AIM, AIN, AIO
Sist i rapporten: HEAD lokalt (main), origin/main och origin/natt/2026-11-18 (VPS ej kontrollerad).
