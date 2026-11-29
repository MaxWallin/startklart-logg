# Kort granskning session 366

## COMMITS
21db387 docs(session366): kartlaggning pilar och steg 3

## FALLNA KOMMANDON
- 2026-11-03T07:16:41Z exit=141 git log --oneline natt/2026-10-27..main
- 2026-11-03T07:23:37Z exit=2 grep -l -E _rumslabel_pos\|_bokstav_a_pos\|_rita_innervagg\|_rita_pil_vagg\|_rita_omrade_runt_eldstad\|_bygg_innervaggra
- 2026-11-03T07:26:19Z exit=1 python3 output/kartlaggning_366/berakning_punkt2.py
- 2026-11-03T07:26:22Z exit=1 python3 output/kartlaggning_366/berakning_punkt2.py
- 2026-11-03T07:32:18Z exit=1 git add STATUS.md docs/status_arkiv.md output/spec/366_kartlaggning_resultat.md
- 2026-11-03T07:32:35Z exit=1 lsof -ti :8000

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## FW — kartläggning
Status: OK.
## FX — avslut
Status: OK.

## FORSLAG
1. Sessionerna 367-370 (byggsessioner) som föreslås i resultatfilen har en strikt ordning: 367 (pil=rad) måste komma först för att andras tester ska stå på en gemensam mätmetod. Lägg specifikationerna i kön i den ordningen med 367 → 368 → 370 (369 helt oberoende, kan köras parallellt). Nytta: minimerar risken för test-churn; risk: ingen om ordningen hålls.
2. `_eldOverlayAdd` + `_eldOverlayAddFlamma` kan rättas i JS *utan* CSS-ändring genom att läsa `cv.getBoundingClientRect()` + `ov.getBoundingClientRect()` och sätta `left` i pixlar i stället för procent av overlayn. Nytta: en-radare som fungerar oberoende av `.floorplan-wrap`-bredd; risk: måste räkna om vid resize/zoom, lite mer boilerplate.
3. `pil_text_m` + `_eldPilText` använder `floor(d*10+1e-9)/10` som gör att 0,66 m visas som 0,6 m. Specen 366 skriver att 0,66 ska bli 0,7 — det kräver att både JS- och Python-funktionen byter till `round(d*10)/10`. Fånga övergången i test_steg3_355.py:272 (`test_avrunding_nedat_till_decimeter`) + test_planritning_pilar_355.py:67 (`test_pil_text_avrundar_nedat`) så båda uppdateras samtidigt. Nytta: enda plats där avrundningen fryses; risk: ingen om bada byts.
