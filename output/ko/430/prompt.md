Session 430 — Regelgaranti: spärrar 1-4, sneddragning av tills måtten är facit, tester, ingen deploy
Loggkrav: ja
Tillatna testandringar: tests/test_genomforing_410.py, tests/test_rattning_411.py, tests/test_steg4_rader_414.py, tests/test_fasad_takbelaggning_326.py
Tillåtna teständringar: tests/test_genomforing_410.py, tests/test_rattning_411.py, tests/test_steg4_rader_414.py, tests/test_fasad_takbelaggning_326.py
Regeländring godkänd: kontrollplan_eldstad, skorstenshojd_nvi3000, skorsten_genomforing, _kanda_forekomster, _undantag
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/430_regelgaranti_sparrar.md (5287 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Befintliga tester ändras bara i filerna på raden ovan och bara genom en fixtur som sätter skorsten_genomforing till status facit; inga assert-rader ändras, inga tester tas bort eller skippas. HELA SVITEN KÖRS INTE, inte heller seriellt (pytest tests/ är förbjudet), inte scripts/svit.sh. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer. Hänger eller misslyckas git push: STOPP direkt, skriv det i rapporten och avsluta — läs ALDRIG inloggningsuppgifter (git credential, security, keychain, .git-credentials, token i URL) och döda inga git- eller credential-processer. Commit och push utan fråga på main, avsluta utan frågor.

Beteckningar:
PE — baslinje och berörda tester
PF — spärr 1 och 2
PG — spärr 3 och 4
PH — tester och fixturer
PI — bilder och avslut

Nyckelord:
PE: BASLINJE
PF: regelregister
PG: utkast
PH: facit
PI: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/430/rapport.md.
Rapportrad: PE, PF, PG, PH, PI
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
