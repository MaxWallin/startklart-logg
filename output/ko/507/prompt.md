Session 507 — Deploy av data: de fyra NVI-skorstenarna ur 502 (NVI 2000 T450, T450 Combi, T600, Bastu 3000) in i registret som kandidat. Godkänd av Max i chatten 2026-11-12 (502 NVI 'Godkänns'). Ingen koddeploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/507_deploy_data_nvi_kandidat4.md (2660 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: ALDRIG cd i Bash (absoluta sökvägar). sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen koddeploy, inga mejl, inga kommandon mot servern. Skrivning mot Neon BARA med kommandot under AAH nedan, en gång, efter att AAG är grön. Ingen schemaändring. Stäng aldrig av TLS-verifiering. Hooken, .claude/, data/regler, docs/regler och data/byggr rörs inte. Inga befintliga tester ändras, tas bort eller skippas. HELA SVITEN KÖRS INTE (pytest tests/ och scripts/svit.sh förbjudna). Nekas ett verktyg eller spärras en åtgärd av en hook: gå aldrig runt det via bash eller python, STOPP för den delen. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer. Hänger eller misslyckas git push: STOPP direkt, skriv det i rapporten och avsluta — läs ALDRIG inloggningsuppgifter (git credential, security, keychain, .git-credentials, token i VGL) och döda inga git- eller credential-processer. Effektivt. Commit och push utan fråga på main, avsluta utan frågor.

Tillatna testandringar: inga befintliga; ny fil tests/test_nvi_kandidat_507.py

Kommando under AAH (ordagrant, en gång):
python3 scripts/nvi_kandidat_507.py --apply --bekrafta 4

Beteckningar:
AAG — baslinje, skript, torrkörning
AAH — skrivning och kontroll
AAI — avslut

Nyckelord:
AAG: BASLINJE
AAH: kandidat
AAI: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/507/rapport.md.
Rapportrad: AAG, AAH, AAI
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
