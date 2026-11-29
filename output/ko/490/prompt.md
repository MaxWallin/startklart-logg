Session 490 — Deploy av data: skorstenarnas DoP till Neon + PDF:er till R2 (dry-run 489b, 23 rader). Godkänd av Max i chatten 2026-11-11 06:45 (B-487). Ingen koddeploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/490_deploy_data_dop.md (3718 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen koddeploy, inga mejl, inga kommandon mot servern. Skrivning mot Neon och R2 BARA med kommandot under XL nedan, en gång, efter att XK är grön. Stäng aldrig av TLS-verifiering. Hooken, .claude/, data/regler, docs/regler och data/byggr rörs inte. Inga befintliga tester ändras, tas bort eller skippas. HELA SVITEN KÖRS INTE (pytest tests/ och scripts/svit.sh förbjudna). Nekas ett verktyg eller spärras en åtgärd av en hook: gå aldrig runt det via bash eller python, STOPP för den delen. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer. Hänger eller misslyckas git push: STOPP direkt, skriv det i rapporten och avsluta — läs ALDRIG inloggningsuppgifter (git credential, security, keychain, .git-credentials, token i VGL) och döda inga git- eller credential-processer. Effektivt. Commit och push utan fråga på main, avsluta utan frågor.

Tillatna testandringar: tests/test_skriv_dop_489.py (bara nya testfall)

Kommando under XL (ordagrant, en gång):
python3 scripts/skriv_dop_489.py --apply --bekrafta 23 --utkast-modell 'PERMETER 25 DN (80-700) Bet.5'

Beteckningar:
XK — baslinje, rättning, torrkörning
XL — skrivning och kontroll
XM — avslut

Nyckelord:
XK: BASLINJE
XL: verifierad
XM: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/490/rapport.md.
Rapportrad: XK, XL, XM
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
