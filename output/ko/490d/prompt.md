Session 490d — Deploy av data: NVI 3000 T450 och Combi till status kandidat i Neon (2 rader). Godkänd av Max i chatten 2026-11-11 (B-490d). Ingen koddeploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/490d_deploy_data_nvi_kandidat.md (2368 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen koddeploy, inga mejl, inga kommandon mot servern. Skrivning mot Neon BARA med kommandot under XZ nedan, en gång, efter att XY är grön. Ingen schemaändring. Stäng aldrig av TLS-verifiering. Hooken, .claude/, data/regler, docs/regler och data/byggr rörs inte. Inga befintliga tester ändras, tas bort eller skippas, utom enligt raden Tillatna testandringar. HELA SVITEN KÖRS INTE (pytest tests/ och scripts/svit.sh förbjudna). Nekas ett verktyg eller spärras en åtgärd av en hook: gå aldrig runt det via bash eller python, STOPP för den delen. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer. Hänger eller misslyckas git push: STOPP direkt, skriv det i rapporten och avsluta — läs ALDRIG inloggningsuppgifter (git credential, security, keychain, .git-credentials, token i VGL) och döda inga git- eller credential-processer. Effektivt. Commit och push utan fråga på main, avsluta utan frågor.

Tillatna testandringar: tests/test_satt_kandidat_490c.py (bara nya testfall)

Kommando under XZ (ordagrant, en gång):
python3 scripts/satt_kandidat_490c.py --urval nvi --apply --bekrafta 2

Beteckningar:
XY — baslinje, skript, torrkörning
XZ — skrivning och kontroll
YA — avslut

Nyckelord:
XY: BASLINJE
XZ: kandidat
YA: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/490d/rapport.md.
Rapportrad: XY, XZ, YA
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
