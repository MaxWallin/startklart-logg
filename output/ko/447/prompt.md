Session 447 — Städa backloggen: klassa 144 punkter KLAR/INAKTUELL/KVAR med bevis, ingen kod, ingen deploy
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/447_backlog_stadning.md (2519 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Bara output/os_447/ och STATUS.md; ingen kod, inga tester ändras. Inga personuppgifter eller hemligheter i docs/os/. Nekas ett verktyg: gå aldrig runt det via bash eller python, STOPP. HELA SVITEN KÖRS INTE, inte heller seriellt (pytest tests/ är förbjudet), inte scripts/svit.sh. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer. Hänger eller misslyckas git push: STOPP direkt, skriv det i rapporten och avsluta — läs ALDRIG inloggningsuppgifter (git credential, security, keychain, .git-credentials, token i URL) och döda inga git- eller credential-processer. Commit och push utan fråga på main, avsluta utan frågor.

Beteckningar:
RK — baslinje
RL — klassning
RM — prov och avslut

Nyckelord:
RK: BASLINJE
RL: stadning.json
RM: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/447/rapport.md.
Rapportrad: RK, RL, RM
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
