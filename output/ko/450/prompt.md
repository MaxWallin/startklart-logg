Session 450 — Kontrollplanen (eldstad + rivning) i kundguidens moderna design, innehållet oförändrat, plus bilder av höjdreglaget och detaljrutan, ingen deploy
Loggkrav: ja
Tillatna testandringar: tests/test_kontrollplan_facit_406.py, tests/test_steg4_rader_414.py, tests/test_rattning_425.py, tests/test_kundguide_154.py
Tillåtna teständringar: tests/test_kontrollplan_facit_406.py, tests/test_steg4_rader_414.py, tests/test_rattning_425.py, tests/test_kundguide_154.py
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/450_kontrollplan_modern_design.md (4364 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Befintliga tester ändras bara i filerna på raden ovan och bara layout (positioner/cellboxar/typsnitt), aldrig textinnehåll (redovisa fil:rad gammal -> ny); inga tester tas bort eller skippas. data/regler rörs inte. HELA SVITEN KÖRS INTE, inte heller seriellt (pytest tests/ är förbjudet), inte scripts/svit.sh. Nekas ett verktyg eller spärras en åtgärd av en hook: gå aldrig runt det via bash eller python, STOPP. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer. Hänger eller misslyckas git push: STOPP direkt, skriv det i rapporten och avsluta — läs ALDRIG inloggningsuppgifter (git credential, security, keychain, .git-credentials, token i URL) och döda inga git- eller credential-processer. Max veckogräns är nästan slut: effektivt, inga onödiga omkörningar. Commit och push utan fråga på main, avsluta utan frågor.

Beteckningar:
RW — baslinje och kartläggning
RX — ny layout
RY — tester och bilder
RZ — avslut

Nyckelord:
RW: BASLINJE
RX: layout
RY: facit
RZ: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/450/rapport.md.
Rapportrad: RW, RX, RY, RZ
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
