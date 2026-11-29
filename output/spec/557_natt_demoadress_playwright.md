# 557 — Natt 2026-11-18: example.com i mejl_demo_541 + kartläggning instabila Playwright-tester

Nattsession (nattchatten 2026-11-18). Gren natt/2026-11-18, ALDRIG main. Ingen deploy, inga mejl, ingen produktionskod som ändrar flöde eller text, inga ändrade testförväntningar, data/byggr och data/regler rörs inte.

## AII — Gren
1. bash scripts/k.sh git status (ska vara ren; annars STOPP och redovisa).
2. git checkout main && git pull --ff-only. Redovisa HEAD (väntat 3257f33 eller senare).
3. git checkout -b natt/2026-11-18 && git push -u origin natt/2026-11-18. Finns grenen redan: git checkout natt/2026-11-18. Hänger push: STOPP.
4. Kontrollera med git branch --show-current att du står på natt/2026-11-18 före varje commit.

## AIJ — Testadress i demoskriptet
Bakgrund: Max B-testadress 2026-11-16 Godkänns (testadresser bara på reserverade domäner; example.se är en riktig domän). 555 rättade tests; kvar: scripts/mejl_demo_541.py (kan skicka).
1. grep -rn 'example\.se' scripts/ startklart/ (inte tests/). Redovisa alla träffar.
2. I scripts/mejl_demo_541.py: byt varje 'example.se' till 'example.com'. Inget annat ändras i filen.
3. Övriga träffar utanför tests/ i produktionskod (startklart/): ändra INTE, redovisa bara (fil:rad).
4. tests/ ändras inte (test_mejl_d3/d4/d5/g4 tas dagtid). Lista bara deras träffar.
5. Kör ALDRIG mejl_demo_541.py. Kontrollera bara: bash scripts/k.sh python -m py_compile scripts/mejl_demo_541.py och grep -c 'example\.se' scripts/mejl_demo_541.py = 0.

## AIK — Kartläggning: instabila Playwright-tester (ingen kodändring)
Backlog prio 3: test_steg3_355 (drag_mot_vagg), test_etiketter_overlapp_362, test_fasad_forhandsvisning_463, test_skorsten_nock_475 faller ibland i sviten, gröna vid omkörning.
1. ls tests | grep -E '355|362|463|475' — välj testfilerna.
2. Starta lokal server bara via scripts/server.sh med KUNDFLODE=1 (server.sh sätter MEJL_TRANSPORT=mock; visa med ps -E att MEJL_TRANSPORT=mock gäller). Ingen server med KUNDFLODE=1 utan mock: STOPP.
3. Kör varje fil för sig 5 gånger i följd: bash scripts/k.sh python -m pytest tests/<fil> -q -p no:randomly (utelämna -p no:randomly om pluginen saknas). Notera per körning: passed/failed, tid, namn på fallet test och felraden.
4. Om något faller: kör samma fil 3 gånger till med -n 0 (om xdist finns) och redovisa skillnad seriellt/parallellt.
5. Högst 60 minuter totalt för AIK; tiden ute: avsluta med det som hunnits (AVVIKELSE).
6. Stoppa servern via scripts/server.sh stop.
7. Skriv output/kartlaggning_557/resultat.md: tabell fil x körning, fallna test med felrad, trolig orsak (timing, nätverk, port, parallellitet) och förslag (t.ex. seriell markering, längre timeout) — FÖRSLAG ENDAST, inga tester ändras.

## AIL — Avslut
granska.py sist. Commit på natt/2026-11-18: 'Natt: example.com i mejl_demo_541 (557)' + push origin natt/2026-11-18. Ingen merge till main.
Rapport output/korningar/557/rapport.md. Sist: HEAD natt-grenen lokalt och origin/natt/2026-11-18, samt origin/main (ska vara oförändrad).
