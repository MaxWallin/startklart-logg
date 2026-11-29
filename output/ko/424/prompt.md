Session 424 — Befintlig skorsten: verklig höjd över taket mot NVI 3000, ingen sneddragning, rad i kontrollplan och kundguide, tester, ingen deploy
Loggkrav: ja
Tillatna testandringar: tests/test_fasad_nvi3000_408.py, tests/test_steg4_rader_414.py, tests/test_fasad_forhandsvisning.py, tests/test_genomforing_410.py, tests/test_fasad_takbelaggning_326.py, tests/test_rattning_416.py, tests/test_eldstad_bristlista.py
Tillåtna teständringar: tests/test_fasad_nvi3000_408.py, tests/test_steg4_rader_414.py, tests/test_fasad_forhandsvisning.py, tests/test_genomforing_410.py, tests/test_fasad_takbelaggning_326.py, tests/test_rattning_416.py, tests/test_eldstad_bristlista.py
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/424_befintlig_skorsten_hojd.md (6870 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Befintliga tester ändras bara i filerna på raden ovan och bara genom att byta rokkanal_typ befintlig -> invandig där testet gäller ny skorsten; inga assert-rader ändras, inga tester tas bort eller skippas. HELA SVITEN KÖRS INTE, inte heller seriellt (pytest tests/ är förbjudet), inte scripts/svit.sh. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer. Hänger eller misslyckas git push: STOPP direkt, skriv det i rapporten och avsluta — läs ALDRIG inloggningsuppgifter (git credential, security, keychain, .git-credentials, token i URL) och döda inga git- eller credential-processer. Commit och push utan fråga på main, avsluta utan frågor.

Beteckningar:
NY — baslinje och kontroll av berörda tester
NZ — backend och ritning
OA — fasadsteget, kontrollplan, kundguide
OB — tester
OC — bilder och avslut

Nyckelord:
NY: BASLINJE
NZ: befintlig
OA: NVI
OB: uppfyllt
OC: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/424/rapport.md.
Rapportrad: NY, NZ, OA, OB, OC
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
