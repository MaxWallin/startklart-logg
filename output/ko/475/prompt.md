Session 475 — Rättning: skorstenens höjd över nock blir -0,3 m (dolt fält utanför reglagets intervall), bild via riktiga flödet. Ingen deploy.
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/475_skorsten_over_nock.md (3626 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Hooken, .claude/, data/regler, docs/regler och data/byggr rörs inte. Montörsflödet (KUNDFLODE=0) oförändrat. Payload och e-tjänstfält oförändrade. Inga befintliga tester ändras, tas bort eller skippas. HELA SVITEN KÖRS INTE (pytest tests/ och scripts/svit.sh förbjudna). Nekas ett verktyg eller spärras en åtgärd av en hook: gå aldrig runt det via bash eller python, STOPP för den delen. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer. Hänger eller misslyckas git push: STOPP direkt, skriv det i rapporten och avsluta — läs ALDRIG inloggningsuppgifter (git credential, security, keychain, .git-credentials, token i VGL) och döda inga git- eller credential-processer. Max veckogräns är nästan slut: effektivt. Commit och push utan fråga på main, avsluta utan frågor.

Beteckningar:
VM — baslinje
VN — rättning
VO — tester, bilder, avslut

Nyckelord:
VM: BASLINJE
VN: skorsten
VO: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/475/rapport.md.
Rapportrad: VM, VN, VO
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
