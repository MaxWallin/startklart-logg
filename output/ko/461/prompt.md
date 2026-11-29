Session 461 — Rättning efter 459: rivningsbannerns rubrik när area saknas, fastighetsbeteckningen med å/ä/ö i rivningens kontrollplan. Ingen deploy.
Loggkrav: ja
Tillatna testandringar: tests/test_rivning_ui_439.py, tests/test_firma_bock_459.py, tests/test_kontrollplan_layout_450.py
Tillåtna teständringar: tests/test_rivning_ui_439.py, tests/test_firma_bock_459.py, tests/test_kontrollplan_layout_450.py
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/461_rattning_459.md (3030 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Regelregistrets data ändras inte. Hooken, .claude/ och data/regler rörs inte. Befintliga tester ändras bara i filerna på raden ovan och bara där specens ändring kräver det (redovisa fil:rad gammal -> ny med beslutet); inga tester tas bort eller skippas. HELA SVITEN KÖRS INTE (pytest tests/ och scripts/svit.sh förbjudna). Nekas ett verktyg eller spärras en åtgärd av en hook: gå aldrig runt det via bash eller python, STOPP för den delen. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer. Hänger eller misslyckas git push: STOPP direkt, skriv det i rapporten och avsluta — läs ALDRIG inloggningsuppgifter (git credential, security, keychain, .git-credentials, token i URL) och döda inga git- eller credential-processer. Max veckogräns är nästan slut: effektivt. Commit och push utan fråga på main, avsluta utan frågor.

Beteckningar:
TK — baslinje
TL — rättning
TM — tester, bilder, avslut

Nyckelord:
TK: BASLINJE
TL: rubrik
TM: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/461/rapport.md.
Rapportrad: TK, TL, TM
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
