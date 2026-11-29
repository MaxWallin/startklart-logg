# Kort granskning session 401

## COMMITS
55c1a5d docs: kontroll av produktion (session 401)

## FALLNA KOMMANDON
- 2026-11-05T06:38:05Z exit=1 python3 output/e2e_prod_401/kor_bilder.py dator
- 2026-11-05T06:40:07Z exit=1 python3 output/e2e_prod_401/kor_bilder.py iphone
- 2026-11-05T06:42:06Z exit=1 python3 output/e2e_prod_401/kor_plan.py
- 2026-11-05T06:46:13Z exit=1 python3 output/e2e_prod_401/kor_plan.py
- 2026-11-05T06:48:28Z exit=1 python3 output/e2e_prod_401/kor_plan.py
- 2026-11-05T06:50:40Z exit=1 python3 output/e2e_prod_401/kor_plan.py
- 2026-11-05T06:52:32Z exit=1 python3 output/e2e_prod_401/kor_plan.py
- 2026-11-05T07:12:09Z exit=1 lsof -ti:8000

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## KM — förkontroll
Status: OK
## KN — kontroll i produktion
Status: OK
## KO — avslut
Status: OK

## FORSLAG
- Lägg till `docs/ref/kundflode_utredning.md`-not eller `scripts/e2e_prod.py --antal-van 2`-flagga så övervåningsfallet kan köras utan hjälp-skript. I dag defaultar e2e_prod till 1 våning, vilket gjorde att 0160-zippen för deploy 399 saknade övervåningssidan tills `kor_plan.py` byggdes. Nytta: en entrypoint för alla kommande kontroll-sessioner som behöver övervåningsplan. Risk: liten (en flagga).
- `_vanta(page, '#eldp3')` med default `state='attached'` returnerar direkt eftersom panelen alltid finns i DOM. Byt till `state='visible'` eller `wait_for_function(... classList.contains('active'))` i både `scripts/e2e_prod.py` och i mall-skripten under `output/e2e_prod_<NNN>/`. Nytta: slipper falsk-positiv progress när validering tyst ratar step-bytet. Risk: ingen.
- `scripts/e2e_prod.py` genererar kundguide på en sida för alla fem kommuner i kundflödet (även Danderyd som historiskt varit 2 sidor). Specen tillåter "Danderyd hogst 2" — men när alla är 1 sida kan guiderna tryckas i 1-sida-format utan risk för överfyllnad. Nytta: ensar layouten. Risk: kan överfyllas när fler fält/handlingar läggs till.
