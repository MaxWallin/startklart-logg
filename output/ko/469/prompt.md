Session 469 — Kundflödet: fastighetstyp från Lantmäteriet utan att kunden kan ändra, tilluft grannhus enligt befintliga 10-metersregeln, lika för invändig, utanpåliggande och befintlig. Max 2026-11-09 (B-467-1, B-467-2). Ingen deploy.
Loggkrav: ja
Tillatna testandringar: tests/test_tilluft_grannhus.py, tests/test_montor_tilluft.py, tests/test_kundflode_falt.py, tests/test_frontend_sektioner.py, tests/test_paket_a_466.py, tests/test_steg1_353.py, tests/test_byggval_272.py
Tillåtna teständringar: tests/test_tilluft_grannhus.py, tests/test_montor_tilluft.py, tests/test_kundflode_falt.py, tests/test_frontend_sektioner.py, tests/test_paket_a_466.py, tests/test_steg1_353.py, tests/test_byggval_272.py
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/469_fastighetstyp_lm_tilluft.md (4363 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Hooken, .claude/, data/regler och data/byggr rörs inte. Montörsflödet (KUNDFLODE=0) oförändrat. Payload och e-tjänstfält oförändrade. Befintliga tester ändras bara i filerna på raden ovan och bara där specens ändring kräver det (redovisa fil:rad gammal -> ny med beslutet); inga tester tas bort eller skippas. HELA SVITEN KÖRS INTE (pytest tests/ och scripts/svit.sh förbjudna). Nekas ett verktyg eller spärras en åtgärd av en hook: gå aldrig runt det via bash eller python, STOPP för den delen. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer. Hänger eller misslyckas git push: STOPP direkt, skriv det i rapporten och avsluta — läs ALDRIG inloggningsuppgifter (git credential, security, keychain, .git-credentials, token i URL) och döda inga git- eller credential-processer. Max veckogräns är nästan slut: effektivt. Commit och push utan fråga på main, avsluta utan frågor.

Beteckningar:
UP — baslinje
UQ — ändringar
UR — tester, bilder, avslut

Nyckelord:
UP: BASLINJE
UQ: tilluft
UR: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/469/rapport.md.
Rapportrad: UP, UQ, UR
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
