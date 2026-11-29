Session 434 — Regelgaranti: spärrar 1-4, sneddragning av tills måtten är facit, tester, ingen deploy
Loggkrav: ja
Tillatna testandringar: tests/test_genomforing_410.py, tests/test_rattning_411.py, tests/test_steg4_rader_414.py, tests/test_fasad_takbelaggning_326.py, tests/test_befintlig_skorsten_424.py
Tillåtna teständringar: tests/test_genomforing_410.py, tests/test_rattning_411.py, tests/test_steg4_rader_414.py, tests/test_fasad_takbelaggning_326.py, tests/test_befintlig_skorsten_424.py
Regeländring godkänd: kontrollplan_eldstad, skorstenshojd_nvi3000, skorsten_genomforing, _kanda_forekomster, _undantag
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/434_regelgaranti_sparrar.md (5593 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Befintliga tester ändras bara i filerna på raden ovan och bara genom en fixtur som sätter skorsten_genomforing till status facit; inga assert-rader ändras, inga tester tas bort eller skippas. HELA SVITEN KÖRS INTE, inte heller seriellt (pytest tests/ är förbjudet), inte scripts/svit.sh. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer. Hänger eller misslyckas git push: STOPP direkt, skriv det i rapporten och avsluta — läs ALDRIG inloggningsuppgifter (git credential, security, keychain, .git-credentials, token i URL) och döda inga git- eller credential-processer. Commit och push utan fråga på main, avsluta utan frågor.

Beteckningar:
PP — baslinje och berörda tester
PQ — spärr 1 och 2
PR — spärr 3 och 4
PS — tester och fixturer
PT — bilder och avslut

Nyckelord:
PP: BASLINJE
PQ: regelregister
PR: utkast
PS: facit
PT: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/434/rapport.md.
Rapportrad: PP, PQ, PR, PS, PT
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
