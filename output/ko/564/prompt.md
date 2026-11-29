Session 564 — Natt: DoP-format i skript + e2e_prod --befintlig-hojd + forslag Playwright-fas. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/564_natt_dop_format_e2e_hojd.md (4402 bytes). Las hela filen forst och kontrollera storleken med bash scripts/k.sh wc -c pa filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sokvagar), aldrig git stash. Sessionen kors utan fonster, ingen svarar pa fragor. All korning via bash scripts/k.sh. Gren natt/2026-11-19, INGET committas eller pushas pa main, ingen merge. Sist: git checkout main (arbetskopian pa main, ren). Ingen deploy, inga riktiga mejl, ingen server startas, e2e_prod.py kors aldrig mot nagon adress, inga kommandon mot servern, inget mot produktionen, mot Neon bara SELECT. Ingen produktionskod (startklart/) andras. Stang aldrig av TLS-verifiering. Hooken, .claude/, data/regler (inkl. _sparrar), docs/regler, data/byggr och scripts/svit.sh rors inte. Inga befintliga tester andras; nya testfiler bara tests/test_dop_format_564.py. HELA SVITEN KORS INTE (pytest tests/ och scripts/svit.sh forbjudna). Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det via bash eller python, STOPP for den delen. Fel: redovisa. Status OK bara nar det provats, skrivs exakt 'Status: OK'. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Doda aldrig processer. Hanger eller misslyckas git push: STOPP direkt — las ALDRIG inloggningsuppgifter. Las aldrig hemligheter/varden ur .env. Effektivt. Commit och push utan fraga pa natt/2026-11-19, avsluta utan fragor.

Tillatna testandringar: inga (ny fil tests/test_dop_format_564.py tillats)

Beteckningar:
AKD — gren
AKE — DoP-nummerformat i skripten
AKF — e2e_prod befintlig hojd
AKG — forslag Playwright-fas
AKH — avslut

Nyckelord:
AKD: natt/2026-11-19
AKE: DOPSE
AKF: --befintlig-hojd
AKG: svit_forslag.md
AKH: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Forslag sist. Skriv rapporten aven till output/korningar/564/rapport.md.
Rapportrad: AKD, AKE, AKF, AKG, AKH
Sist i rapporten: HEAD natt/2026-11-19, origin/natt/2026-11-19, origin/main och git branch --show-current (ska vara main). VPS ej kontrollerad.
