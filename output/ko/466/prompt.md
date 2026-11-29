Session 466 — Enklare eldstadsflöde i kundflödet (paket A ur kartläggning 464), lika för ny invändig rökkanal och befintlig skorsten. Max Godkänns 2026-11-09 (B-464-A). Ingen deploy.
Loggkrav: ja
Tillatna testandringar: tests/test_frontend_kontrakt.py, tests/test_frontend_sektioner.py, tests/test_kundflode_falt.py, tests/test_faktaruta_rokror_387.py, tests/test_matt_ruta_189.py, tests/test_rokror_forifyllning_211.py, tests/test_rokror_stos150_282.py, tests/test_rokror_alternativ_297.py, tests/test_stosledtext_219.py, tests/test_ordning_steg3_284.py, tests/test_frontend_eldstad_behavior.py, tests/test_rattning_425.py
Tillåtna teständringar: tests/test_frontend_kontrakt.py, tests/test_frontend_sektioner.py, tests/test_kundflode_falt.py, tests/test_faktaruta_rokror_387.py, tests/test_matt_ruta_189.py, tests/test_rokror_forifyllning_211.py, tests/test_rokror_stos150_282.py, tests/test_rokror_alternativ_297.py, tests/test_stosledtext_219.py, tests/test_ordning_steg3_284.py, tests/test_frontend_eldstad_behavior.py, tests/test_rattning_425.py
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/466_paket_a_rokkanal.md (4613 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Hooken, .claude/, data/regler och data/byggr rörs inte. Montörsflödet (KUNDFLODE=0) oförändrat. Payload och e-tjänstfält oförändrade. Befintliga tester ändras bara i filerna på raden ovan och bara där specens ändring kräver det (redovisa fil:rad gammal -> ny med beslutet); inga tester tas bort eller skippas. HELA SVITEN KÖRS INTE (pytest tests/ och scripts/svit.sh förbjudna). Nekas ett verktyg eller spärras en åtgärd av en hook: gå aldrig runt det via bash eller python, STOPP för den delen. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer. Hänger eller misslyckas git push: STOPP direkt, skriv det i rapporten och avsluta — läs ALDRIG inloggningsuppgifter (git credential, security, keychain, .git-credentials, token i URL) och döda inga git- eller credential-processer. Max veckogräns är nästan slut: effektivt. Commit och push utan fråga på main, avsluta utan frågor.

Beteckningar:
UE — baslinje
UF — ändringar
UG — tester, bilder, avslut

Nyckelord:
UE: BASLINJE
UF: befintlig
UG: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/466/rapport.md.
Rapportrad: UE, UF, UG
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
