Session 453 — Detaljrutan för branschstandard: mobilfotot ersätts av StartKlarts egen ritning (SVG) med samma innehåll, regelexpertens granskning, ingen deploy
Loggkrav: ja
Tillatna testandringar: tests/test_hojdreglage_449.py, tests/test_dockerbild_422.py
Tillåtna teständringar: tests/test_hojdreglage_449.py, tests/test_dockerbild_422.py
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/453_egen_ritning_skorstenshojd.md (3257 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. data/regler och docs/regler rörs inte. Befintliga tester ändras bara i filerna på raden ovan och bara bildens sökväg/filtyp (redovisa fil:rad gammal -> ny); inga tester tas bort eller skippas. HELA SVITEN KÖRS INTE (pytest tests/ och scripts/svit.sh förbjudna). Nekas ett verktyg eller spärras en åtgärd av en hook: gå aldrig runt det via bash eller python, STOPP. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer. Hänger eller misslyckas git push: STOPP direkt, skriv det i rapporten och avsluta — läs ALDRIG inloggningsuppgifter (git credential, security, keychain, .git-credentials, token i URL) och döda inga git- eller credential-processer. Max veckogräns är nästan slut: kort session. Commit och push utan fråga på main, avsluta utan frågor.

Beteckningar:
SI — baslinje och regelgranskning
SJ — byt bild
SK — tester, bilder, avslut

Nyckelord:
SI: BASLINJE
SJ: svg
SK: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/453/rapport.md.
Rapportrad: SI, SJ, SK
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
