Session 436 — Rivning: varningen om avstand bort och rivningsvillkoren mot PBF 6 kap och PBL 9 kap, tester, ingen deploy
Loggkrav: ja
Tillatna testandringar: tests/test_lagrum_432.py
Tillåtna teständringar: tests/test_lagrum_432.py
Regeländring godkänd: pbf_6_1_anmalan_rivning, nya rivningsregler enligt PU, _kanda_forekomster
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/436_rivning_lagrum_villkor.md (5611 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Befintliga tester ändras bara i filen på raden ovan och bara de tester som låser rivningens avståndsvarning; inga andra assert-rader ändras, inga tester tas bort eller skippas. HELA SVITEN KÖRS INTE, inte heller seriellt (pytest tests/ är förbjudet), inte scripts/svit.sh. Nekas ett verktyg: gå aldrig runt det via bash eller python, STOPP. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer. Hänger eller misslyckas git push: STOPP direkt, skriv det i rapporten och avsluta — läs ALDRIG inloggningsuppgifter (git credential, security, keychain, .git-credentials, token i URL) och döda inga git- eller credential-processer. Commit och push utan fråga på main, avsluta utan frågor.

Beteckningar:
PU — baslinje, regelexpert och kartläggning
PV — register och kod
PW — tester och bilder
PX — avslut

Nyckelord:
PU: BASLINJE
PV: rivningslov
PW: facit
PX: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/436/rapport.md.
Rapportrad: PU, PV, PW, PX
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
