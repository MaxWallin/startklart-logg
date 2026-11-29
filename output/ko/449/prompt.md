Session 449 — Skorsten på rätt sida och pilar (Lahäll 12:9), höjdreglage 100 cm, fasadtext till vänster, branschstandard + detaljruta, rivningens byggnadsarea + PBL-lagrum, bevakaren, tester, ingen deploy
Loggkrav: ja
Tillatna testandringar: tests/test_steg4_rader_414.py, tests/test_befintlig_skorsten_424.py, tests/test_fasad_nvi3000_408.py, tests/test_rattning_425.py, tests/test_rivning_ui_439.py, tests/test_rivning_bedomning_227.py, tests/test_pdf_layout_370.py, tests/test_ad_fasad_136.py, tests/test_fasadritning_vy138.py, tests/test_fasadritning_y4.py, tests/test_fasad_steg2.py, tests/test_handlingar_spinner_kundflode_186.py, tests/test_fasad_siffror_178.py, tests/test_kundguide_154.py
Tillåtna teständringar: tests/test_steg4_rader_414.py, tests/test_befintlig_skorsten_424.py, tests/test_fasad_nvi3000_408.py, tests/test_rattning_425.py, tests/test_rivning_ui_439.py, tests/test_rivning_bedomning_227.py, tests/test_pdf_layout_370.py, tests/test_ad_fasad_136.py, tests/test_fasadritning_vy138.py, tests/test_fasadritning_y4.py, tests/test_fasad_steg2.py, tests/test_handlingar_spinner_kundflode_186.py, tests/test_fasad_siffror_178.py, tests/test_kundguide_154.py
Regeländring godkänd: rivningsregler, _kanda_forekomster
Nyckelordskrav: ja
Granskningskrav: ja

Specifikation: /Users/max/StartKlart/output/spec/449_skorsten_fasad_bransch_rivning_ko.md (7716 bytes). Läs hela filen först och kontrollera storleken med bash scripts/k.sh wc -c på filen. Fel storlek: STOPP.

Regler i korthet: sessionen körs utan fönster, ingen svarar på frågor. All körning via bash scripts/k.sh. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Stäng aldrig av TLS-verifiering. Befintliga tester ändras bara i filerna på raden ovan och bara där ändringen i specen kräver det (redovisa fil:rad gammal -> ny); inga tester tas bort eller skippas. HELA SVITEN KÖRS INTE, inte heller seriellt (pytest tests/ är förbjudet), inte scripts/svit.sh. Nekas ett verktyg: gå aldrig runt det via bash eller python, STOPP. Fel: redovisa. Status OK bara när det prövats, skrivs exakt 'Status: OK'. Använd aldrig ScheduleWakeup, Monitor eller run_in_background. Döda aldrig processer. Hänger eller misslyckas git push: STOPP direkt, skriv det i rapporten och avsluta — läs ALDRIG inloggningsuppgifter (git credential, security, keychain, .git-credentials, token i URL) och döda inga git- eller credential-processer. Max veckogräns är nästan slut: effektivt, inga onödiga omkörningar. Commit och push utan fråga på main, avsluta utan frågor.

Beteckningar:
RR — baslinje
RS — Lahäll 12:9, höjdreglage och fasadlayout
RT — branschstandard och rivning
RU — kön, tester och bilder
RV — avslut

Nyckelord:
RR: BASLINJE
RS: vagg
RT: branschstandard
RU: facit
RV: granska

AVSLUTSRAPPORT enligt ## Avslutsrapport i CLAUDE.md, med ett avsnitt Förslag sist. Skriv rapporten även till output/korningar/449/rapport.md.
Rapportrad: RR, RS, RT, RU, RV
Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad).
