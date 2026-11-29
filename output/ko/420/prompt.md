Session 420 — Test 416 grönt även efter hela sviten, bara testuppsättning, ingen deploy
Loggkrav: ja
Tillatna testandringar: tests/test_rattning_416.py
Tillåtna teständringar: tests/test_rattning_416.py
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/420_test_416_stabil_efter_svit.md (3093 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Inga befintliga tester ändras, tas bort eller skippas, utom uppsättningen i filen nedan (inga assert-rader). Macen startas inte om. HELA SVITEN KÖRS INTE, inte heller seriellt (pytest tests/ är förbjudet), inte scripts/svit.sh. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer. Hänger eller misslyckas git push: STOPP direkt, skriv det i rapporten och avsluta — läs ALDRIG inloggningsuppgifter (git credential, security, keychain, .git-credentials, token i URL) och döda inga git- eller credential-processer. Commit och push utan fråga på main, avsluta utan frågor.

Beteckningar:
NI — baslinje och orsak
NJ — rättning
NK — avslut

Nyckelord:
NI: BASLINJE
NJ: stabil
NK: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/420/rapport.md.
Rapportrad: NI, NJ, NK
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
