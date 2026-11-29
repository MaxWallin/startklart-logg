# Kort granskning session 463

## COMMITS
01c88e5 463: fasadstegets forhandsvisning klampar taklutning klientsidan + doljer brutet bildikon vid 400

## FALLNA KOMMANDON
- 2026-11-09T11:00:55Z exit=127 python -m pytest tests/test_fasad_forhandsvisning_463.py -x --tb=short
- 2026-11-09T11:06:04Z exit=1 python3 -m pytest tests/test_frontend_eldstad_behavior.py::test_c3_0160_invandig_ledtext_nock tests/test_frontend_eldsta
- 2026-11-09T11:07:13Z exit=1 python3 -m pytest tests/test_frontend_eldstad_behavior.py -k c3_ or a7_0115 --tb=line

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_fasad_forhandsvisning_463.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## TQ — baslinje
Status: OK.
## TO — rattning
Status: OK.
## TS — tester, bilder, avslut
Status: OK. Inga nya skipped. 9 pre-existerande fel (test_c3_0xxx * 8 + test_a7_0115_hacksta) faller aven pa orord HEAD `47d4623` — bekraftat med `git stash` -> `python3 -m pytest ... -k 'c3_ or a7_0115'` -> `9 failed, 1 passed, 22 deselected in 53.93s`.

## FORSLAG
- Rotorsaken till produktionens 400 `taklutning_grader: 0-60 grader` ar inte entydigt identifierad i lokal reproduktion (spec beskrev `forvalt 0 skickas` men servern tillater `0.0 <= value <= 60.0`). Klientklampningen i TO forhindrar att felaktiga varden skickas, men nasta produktionskontroll bor bekrafta att 400 forsvunnit och att placeholder-bilden inte dyker upp.
- Om Max vill ha hogre sakerhet att 400 inte uppstar: lagg till en tyst retry pa klienten med standardvarden vid 400, eller skarp serverns felmeddelande med mottagna varden fore clamp sa produktionsloggen pekar ut vilken parameter som brast.
- Pre-existerande failures (test_c3_0xxx + test_a7_0115_hacksta): egen fix-session efter piloten, inte med i 463 enligt specen.
- Deploy: ingen i denna session enligt spec.
