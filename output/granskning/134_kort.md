# Kort granskning session 134

## COMMITS
(KLAR saknar head_fore/head_efter)

## FALLNA KOMMANDON
- 2026-10-13T08:35:11Z exit=4 python3 -m pytest tests/test_eldstad_generate.py tests/test_fasad_bild_pdf.py tests/test_resultat_fasad_m4.py -x --tb=sh
- 2026-10-13T08:36:57Z exit=1 grep -n produkt_id\\\|verifierad\\\|SELECT /Users/max/StartKlart/scripts/e2e_prod.py
- 2026-10-13T08:40:27Z exit=1 python3 -m pytest tests/ -q
- 2026-10-13T08:48:30Z exit=1 python3 -m pytest tests/test_frontend_kontrakt.py -x --tb=long
- 2026-10-13T08:59:58Z exit=1 grep -c ANVAND INTE PRODUKTIONS-DB UNDER TESTER /Users/max/StartKlart/logs/k.log
- 2026-10-13T09:08:30Z exit=1 lsof -i :8000

## SVITEN
- 2026-10-13T08:40:27Z  1 skipped (hel svit)
- 2026-10-13T08:51:50Z  2060 passed, 1 skipped, 38 warnings in 479.77s (0:07:59)

## TESTANDRINGAR
- Write tests/test_fasadritning_ab134.py (ny)
- Write tests/test_fasad_api134.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
(inga)

## FORSLAG
- Frontend-wiring i session 135: bildkort för takform (sadeltak/pulpettak/valmat/platt) + inputs för vägghöjd, taklutning/nockhöjd och skorstenens höjd över nock. Nyttan: kunden ritar fasadritning själv utan upload. Risken: att JS skickar fält som 400:ar om target_poly saknas — API:t ignorerar nya fält om byggnad saknas, så det är inte något stopp.
- Lägg till `scripts/e2e_134_fasad.py --prod` som pekar `BASE` mot `https://startklart.ai` när pilotstart kräver en riktig verifiering med fält. Nyttan: en vanlig e2e-väg för kundflödet. Risken: inget skarpt utskick, men kräver att nya fälten är deployade till VPS först.
- Komplettera `test_fasadritning_ab134.py` med en PNG-pixelgranskning (räkna svarta pixlar inuti planskissens bbox vs utanför) för att fånga om A/B-pilarna råkar hamna över skissen. Nyttan: tidigare upptäckt av layoutfel. Risken: pixel-tester är känsliga för matplotlib-versioner.
