Session 442 — StartKlart OS steg 1: kunskapsindex per kategori i docs/os/, ingen produktkod, ingen deploy
Loggkrav: ja
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/442_os_kunskapsindex.md (4244 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Bara docs/os/, ett nytt test och STATUS.md; inga befintliga tester ändras. Inga personuppgifter eller hemligheter i docs/os/. Nekas ett verktyg: gå aldrig runt det via bash eller python, STOPP. HELA SVITEN KÖRS INTE, inte heller seriellt (pytest tests/ är förbjudet), inte scripts/svit.sh. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer. Hänger eller misslyckas git push: STOPP direkt, skriv det i rapporten och avsluta — läs ALDRIG inloggningsuppgifter (git credential, security, keychain, .git-credentials, token i URL) och döda inga git- eller credential-processer. Commit och push utan fråga på main, avsluta utan frågor.

Beteckningar:
QR — baslinje och källor
QS — index
QT — prov och avslut

Nyckelord:
QR: BASLINJE
QS: kategorier.json
QT: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/442/rapport.md.
Rapportrad: QR, QS, QT
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
