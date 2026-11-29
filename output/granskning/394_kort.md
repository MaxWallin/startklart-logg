# Kort granskning session 394

## COMMITS
95cd173 docs: kontroll av produktion (session 394)

## FALLNA KOMMANDON
- 2026-11-04T16:12:09Z exit=1 cat output/e2e_prod_374/0160/forhandsvisning.json
- 2026-11-04T16:12:27Z exit=1 cat output/e2e_prod_374/presentation/kor_presentation.py
- 2026-11-04T16:12:55Z exit=1 python3 output/e2e_prod_394/kor.py --bas https://startklart.ai --kommun 0160 --ut output/e2e_prod_394/0160 --rokkanal be
- 2026-11-04T16:14:09Z exit=1 python3 output/e2e_prod_394/kor.py --bas https://startklart.ai --kommun 0160 --ut output/e2e_prod_394/0160 --rokkanal be
- 2026-11-04T16:26:31Z exit=1 python3 output/e2e_prod_394/kor_bilder.py horn

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## JM
## JN
## JO

## FORSLAG
- Patch av `wait_until` i `scripts/e2e_prod.py` själv (eller via ett opt-in `--wait-until domcontentloaded`-argument). Nu måste varje omslag (`output/e2e_prod_*/kor.py`) upprepa monkey-patchen för att undvika 30 s `load`-timeout mot startklart.ai (startsidan triggar polling som aldrig blir `load`-klar snabbt).
- `_dra_till_horn` kan vänta med `wait_for_function` på `window.eldPlacement != null` innan den återlämnar kontroll; så slipper nästa `_eldZoomVid`-anrop den observerade race-conditionen vid iPhone-viewporten.
- Specen för kontrollsessioner bör uttryckligen nämna att i51 nu har `rokror_diameter_mm=150` efter session 392 — annars kommer fram­tida sessioner att rapportera samma AVVIKELSE av spec-text som är föråldrad.
