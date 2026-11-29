Session 456 — De 15 tester som föll i deploysviten 454: utred, rätta verkliga fel i koden, uppdatera bara tester som låser av Max godkända ändringar, ingen deploy
Loggkrav: ja
Tillatna testandringar: tests/test_kontrollplan_facit_406.py, tests/test_rattning_411.py, tests/test_ag3_pulpettak_gavel.py, tests/test_rivning_default_223.py, tests/test_rivning_heltal_snurra_227.py, tests/test_rivning_fotosteg_230.py
Tillåtna teständringar: tests/test_kontrollplan_facit_406.py, tests/test_rattning_411.py, tests/test_ag3_pulpettak_gavel.py, tests/test_rivning_default_223.py, tests/test_rivning_heltal_snurra_227.py, tests/test_rivning_fotosteg_230.py
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/456_femton_fallna_tester.md (3888 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. data/regler rörs inte. Befintliga tester ändras bara i filerna på raden ovan och bara enligt specens Regler (redovisa fil:rad gammal -> ny med beslutet); inga tester tas bort eller skippas. HELA SVITEN KÖRS INTE (pytest tests/ och scripts/svit.sh förbjudna). Arbetskatalogen byts aldrig till en äldre commit (äldre versioner bara i /tmp). Nekas ett verktyg eller spärras en åtgärd av en hook: gå aldrig runt det via bash eller python, STOPP. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer. Hänger eller misslyckas git push: STOPP direkt, skriv det i rapporten och avsluta — läs ALDRIG inloggningsuppgifter (git credential, security, keychain, .git-credentials, token i URL) och döda inga git- eller credential-processer. Max veckogräns är nästan slut: effektivt. Commit och push utan fråga på main, avsluta utan frågor.

Beteckningar:
ST — baslinje och klassning
SU — rättning
SV — tester, bilder, avslut

Nyckelord:
ST: BASLINJE
SU: rattning
SV: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/456/rapport.md.
Rapportrad: ST, SU, SV
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
