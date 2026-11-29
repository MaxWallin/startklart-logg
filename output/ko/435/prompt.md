Session 435 — Rivningens regler mot lagtexten, avståndsvarningen bort, tester, ingen deploy
Loggkrav: ja
Regeländring godkänd: pbf_6_1_anmalan_rivning, pbl_9_34_grans, rivningslov, _kanda_forekomster
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/435_rivning_mot_lagtext.md (4572 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Inga befintliga tester ändras, tas bort eller skippas. HELA SVITEN KÖRS INTE, inte heller seriellt (pytest tests/ är förbjudet), inte scripts/svit.sh. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer. Hänger eller misslyckas git push: STOPP direkt, skriv det i rapporten och avsluta — läs ALDRIG inloggningsuppgifter (git credential, security, keychain, .git-credentials, token i URL) och döda inga git- eller credential-processer. Commit och push utan fråga på main, avsluta utan frågor.

Beteckningar:
PU — baslinje och regelgranskning
PV — rättning
PW — tester, bilder och avslut

Nyckelord:
PU: BASLINJE
PV: rivning
PW: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/435/rapport.md.
Rapportrad: PU, PV, PW
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
