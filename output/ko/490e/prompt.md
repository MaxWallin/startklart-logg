Session 490e — Deploy av data: NVI 3000 T450 och Combi får innerdiameter 125 mm ur RISE-dokumentet och blir verifierade igen (2 rader). Godkänd av Max i chatten 2026-11-11 ('godta RISE-dokumentet'). Ingen koddeploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/490e_deploy_data_nvi_diameter.md (3253 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen koddeploy, inga mejl, inga kommandon mot servern. Skrivning mot Neon BARA med kommandot under YC nedan, en gång, efter att YB är grön. Ingen schemaändring. Stäng aldrig av TLS-verifiering. Hooken, .claude/, data/regler, docs/regler och data/byggr rörs inte. Inga befintliga tester ändras, tas bort eller skippas. HELA SVITEN KÖRS INTE (pytest tests/ och scripts/svit.sh förbjudna). Nekas ett verktyg eller spärras en åtgärd av en hook: gå aldrig runt det via bash eller python, STOPP för den delen. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer. Hänger eller misslyckas git push: STOPP direkt, skriv det i rapporten och avsluta — läs ALDRIG inloggningsuppgifter (git credential, security, keychain, .git-credentials, token i VGL) och döda inga git- eller credential-processer. Effektivt. Commit och push utan fråga på main, avsluta utan frågor.

Tillatna testandringar: inga befintliga; ny fil tests/test_nvi_diameter_490e.py

Kommando under YC (ordagrant, en gång):
python3 scripts/nvi_diameter_490e.py --apply --bekrafta 2

Beteckningar:
YB — baslinje, skript, torrkörning
YC — skrivning och kontroll
YD — avslut

Nyckelord:
YB: BASLINJE
YC: verifierad
YD: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/490e/rapport.md.
Rapportrad: YB, YC, YD
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
