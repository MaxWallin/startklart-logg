Session 439 — Rivningens steg Bedömning följer lagtexten (50,0 kvm, PBL 9 kap 45 §, Vet ej, texter ur registret), tester, ingen deploy
Loggkrav: ja
Tillatna testandringar: tests/test_rivning_bedomning_227.py
Tillåtna teständringar: tests/test_rivning_bedomning_227.py
Regeländring godkänd: rivningsregler, pbf_6_1_anmalan_rivning, _kanda_forekomster
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/439_rivning_bedomning_ui.md (4959 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Befintliga tester ändras bara i filen på raden ovan och bara genom att lägga till area i parametreringen; inga andra assert-rader ändras, inga tester tas bort eller skippas. HELA SVITEN KÖRS INTE, inte heller seriellt (pytest tests/ är förbjudet), inte scripts/svit.sh. Nekas ett verktyg: gå aldrig runt det via bash eller python, STOPP. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer. Hänger eller misslyckas git push: STOPP direkt, skriv det i rapporten och avsluta — läs ALDRIG inloggningsuppgifter (git credential, security, keychain, .git-credentials, token i URL) och döda inga git- eller credential-processer. Commit och push utan fråga på main, avsluta utan frågor.

Beteckningar:
QG — baslinje och kartläggning
QH — kod och register
QI — tester och bilder
QJ — avslut

Nyckelord:
QG: BASLINJE
QH: bedomning
QI: facit
QJ: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/439/rapport.md.
Rapportrad: QG, QH, QI, QJ
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
