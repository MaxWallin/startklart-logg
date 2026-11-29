Session 459 — Kundens handlingar utan referens till Åkersberga Vedspisar (internt kvar i regelregistret), modern bock i kontrollplanens rutor, rivning: ny text när byggnadsarea saknas, rivningens underrubrik i linje. Ingen deploy.
Loggkrav: ja
Tillatna testandringar: tests/test_kontrollplan_facit_406.py, tests/test_kalltext_451.py, tests/test_kolumnbredd_455.py, tests/test_kontrollplan_layout_450.py, tests/test_rivning_lagrum_436.py, tests/test_rivning_ui_439.py
Tillåtna teständringar: tests/test_kontrollplan_facit_406.py, tests/test_kalltext_451.py, tests/test_kolumnbredd_455.py, tests/test_kontrollplan_layout_450.py, tests/test_rivning_lagrum_436.py, tests/test_rivning_ui_439.py
Regeländring godkänd: _kanda_forekomster (Max B-1109-2, bara rivningens underrubrik), rivningsregler (Max B-1109-1, bara texten för saknad byggnadsarea)
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/459_kontrollplan_firma_bock_rivningstext.md (6606 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Regelregistrets data (källa, utgivare, kontrollerad_av) ändras inte. data/regler bara enligt raden Regeländring godkänd. Befintliga tester ändras bara i filerna på raden ovan och bara där specens ändring kräver det (redovisa fil:rad gammal -> ny med beslutet); inga tester tas bort eller skippas. HELA SVITEN KÖRS INTE (pytest tests/ och scripts/svit.sh förbjudna). Arbetskatalogen byts aldrig till en äldre commit (äldre versioner bara i /tmp). Nekas ett verktyg eller spärras en åtgärd av en hook: gå aldrig runt det via bash eller python, STOPP för den delen. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer. Hänger eller misslyckas git push: STOPP direkt, skriv det i rapporten och avsluta — läs ALDRIG inloggningsuppgifter (git credential, security, keychain, .git-credentials, token i URL) och döda inga git- eller credential-processer. Max veckogräns är nästan slut: effektivt. Commit och push utan fråga på main, avsluta utan frågor.

Beteckningar:
TE — baslinje och kartläggning
TF — ändringar
TG — tester, bilder, avslut

Nyckelord:
TE: BASLINJE
TF: kalltext
TG: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/459/rapport.md.
Rapportrad: TE, TF, TG
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
