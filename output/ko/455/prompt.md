Session 455 — Rättning efter 451: kolumnbredd i kontrollplanen (text rinner in i grannkolumnen), källradens punkt, text tryck för full storlek, ingen deploy
Loggkrav: ja
Tillatna testandringar: tests/test_kontrollplan_layout_450.py, tests/test_kontrollplan_facit_406.py, tests/test_rattning_425.py, tests/test_regelgaranti_434.py
Tillåtna teständringar: tests/test_kontrollplan_layout_450.py, tests/test_kontrollplan_facit_406.py, tests/test_rattning_425.py, tests/test_regelgaranti_434.py
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/455_kontrollplan_kolumnbredd.md (3265 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Befintliga tester ändras bara i filerna på raden ovan och bara för kolumnpositioner, radbrytning eller källradens skiljetecken (redovisa fil:rad gammal -> ny); inga tester tas bort eller skippas. data/regler (även _sparrar) rörs inte. HELA SVITEN KÖRS INTE (pytest tests/ och scripts/svit.sh förbjudna). Nekas ett verktyg eller spärras en åtgärd av en hook: gå aldrig runt det via bash eller python, STOPP. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer. Hänger eller misslyckas git push: STOPP direkt, skriv det i rapporten och avsluta — läs ALDRIG inloggningsuppgifter (git credential, security, keychain, .git-credentials, token i URL) och döda inga git- eller credential-processer. Max veckogräns är nästan slut: kort session. Commit och push utan fråga på main, avsluta utan frågor.

Beteckningar:
SQ — baslinje
SR — rättning
SS — tester, bilder, avslut

Nyckelord:
SQ: BASLINJE
SR: bredd
SS: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/455/rapport.md.
Rapportrad: SQ, SR, SS
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
