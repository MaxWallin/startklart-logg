Session 427 — test_handlingar_spinner_kundflode_186 fyller i befintlig-höjden, bara testet, ingen deploy
Loggkrav: ja
Tillatna testandringar: tests/test_handlingar_spinner_kundflode_186.py
Tillåtna teständringar: tests/test_handlingar_spinner_kundflode_186.py
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/427b_test_186_befintlig_hojd.md (2689 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Inga befintliga tester ändras, tas bort eller skippas, utom uppsättningen i filen nedan (inga assert-rader). Macen startas inte om. HELA SVITEN KÖRS INTE, inte heller seriellt (pytest tests/ är förbjudet), inte scripts/svit.sh. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer. Hänger eller misslyckas git push: STOPP direkt, skriv det i rapporten och avsluta — läs ALDRIG inloggningsuppgifter (git credential, security, keychain, .git-credentials, token i URL) och döda inga git- eller credential-processer. Commit och push utan fråga på main, avsluta utan frågor.

Beteckningar:
OL — baslinje och orsak
OM — rättning
ON — avslut

Nyckelord:
OL: BASLINJE
OM: Handlingar
ON: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/427/rapport.md.
Rapportrad: OL, OM, ON
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
