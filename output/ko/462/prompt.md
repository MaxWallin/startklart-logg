Session 462 — Regelhooken känner igen Regeländring godkänd för _sparrar-filer, rivningens underrubrik i linje. Ingen deploy. Max Godkänns 2026-11-09 (B-1109-2 + hookrättning).
Loggkrav: ja
Tillatna testandringar: tests/test_hook_regler_434.py, tests/test_kontrollplan_layout_450.py, tests/test_firma_bock_459.py
Tillåtna teständringar: tests/test_hook_regler_434.py, tests/test_kontrollplan_layout_450.py, tests/test_firma_bock_459.py
Regeländring godkänd: _kanda_forekomster (Max B-1109-2, bara rivningens underrubrik)
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/462_hook_sparrar_indrag.md (3118 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Hooken ändras bara enligt specens TO.1; inga andra spärrar ändras eller lättas. Befintliga tester ändras bara i filerna på raden ovan och bara där specens ändring kräver det (redovisa fil:rad gammal -> ny med beslutet); inga tester tas bort eller skippas. HELA SVITEN KÖRS INTE (pytest tests/ och scripts/svit.sh förbjudna). Nekas ett verktyg eller spärras en åtgärd av en hook: gå aldrig runt det via bash eller python, STOPP. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer. Hänger eller misslyckas git push: STOPP direkt, skriv det i rapporten och avsluta — läs ALDRIG inloggningsuppgifter (git credential, security, keychain, .git-credentials, token i URL) och döda inga git- eller credential-processer. Max veckogräns är nästan slut: effektivt. Commit och push utan fråga på main, avsluta utan frågor.

Beteckningar:
TN — baslinje
TO — ändring
TP — tester, bilder, avslut

Nyckelord:
TN: BASLINJE
TO: sparrar
TP: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/462/rapport.md.
Rapportrad: TN, TO, TP
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
