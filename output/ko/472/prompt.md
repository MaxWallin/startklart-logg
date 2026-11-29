Session 472 — Kundflödet: visa informationen vi har om skorstenen (registret och automatiska beräkningar) som läs-rader, utan justering, lika för invändig, utanpåliggande och befintlig. Max 2026-11-09 16:0x. Ingen deploy.
Loggkrav: ja
Tillatna testandringar: tests/test_paket_a_466.py, tests/test_frontend_sektioner.py, tests/test_stegmatare_rokkanal.py, tests/test_befintlig_skorsten_424.py
Tillåtna teständringar: tests/test_paket_a_466.py, tests/test_frontend_sektioner.py, tests/test_stegmatare_rokkanal.py, tests/test_befintlig_skorsten_424.py
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/472_visa_skorsten.md (4188 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Hooken, .claude/, data/regler och data/byggr rörs inte. Montörsflödet (KUNDFLODE=0) oförändrat. Payload och e-tjänstfält oförändrade. Befintliga tester ändras bara i filerna på raden ovan och bara där specens ändring kräver det (redovisa fil:rad gammal -> ny med beslutet); inga tester tas bort eller skippas. HELA SVITEN KÖRS INTE (pytest tests/ och scripts/svit.sh förbjudna). Nekas ett verktyg eller spärras en åtgärd av en hook: gå aldrig runt det via bash eller python, STOPP för den delen. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer. Hänger eller misslyckas git push: STOPP direkt, skriv det i rapporten och avsluta — läs ALDRIG inloggningsuppgifter (git credential, security, keychain, .git-credentials, token i VDL) och döda inga git- eller credential-processer. Max veckogräns är nästan slut: effektivt. Commit och push utan fråga på main, avsluta utan frågor.

Beteckningar:
VB — baslinje
VC — ändringar
VD — tester, bilder, avslut

Nyckelord:
VB: BASLINJE
VC: skorsten
VD: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/472/rapport.md.
Rapportrad: VB, VC, VD
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
