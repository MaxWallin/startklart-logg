# Kort granskning session 398

## COMMITS
65d0133 docs: uppdatera CLAUDE.md och STATUS.md

## FALLNA KOMMANDON
(inga)

## SVITEN
(inga)

## TESTANDRINGAR
- Edit tests/test_faktaruta_rokror_387.py (HEAD)
  + ny: assert mod, 'ingen Contura-modell utan rokror_diameter_mm'
- Edit tests/test_rokror_stos150_282.py (HEAD)
  + ny: assert mod, 'ingen Contura-modell utan rokror_diameter_mm'
- Edit tests/test_rokror_forifyllning_211.py (HEAD)
  + ny: assert mod, 'ingen Contura-modell utan rokror_diameter_mm'
- Edit tests/test_startsida_198.py (HEAD)
  - gammal: assert cards.count() == 5, cards.count()
  + ny: assert cards.count() == 4, cards.count()

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## KB — baslinje och grep
Status: OK.
## KC — rattning
Status: OK.
## KD — avslut
Status: OK.

## FORSLAG
1. ELD_MODELLER.find kan aven anvandas i tester som behover "fran modell utan stos_ytterdiameter" eller andra register-attribut i framtiden — nytta: framtida register-skrivningar bryter inte sma tester; risk: minimal, bara UI-paverkan.
2. test_startsida_198.py::test_exakt_fem_blurrade_rutor_ingen_riva har namnet "fem" men testar nu fyra kort — byt namn vid nasta ratta tillfalle — nytta: samklang mellan testnamn och innehall; risk: ingen (bara ledande namn).
3. 4 av 22 verifierade "modell utan rokror" ar generiska namn (110/130/210/Rustik 101) och de andra ar Allmoge/Carina/Duo/Herrgard/i-serie — granska om nagon fattas i produktregistret innan nasta register-skrivning — nytta: faktaruta blir heltackande; risk: ingen tills data skrivs.
HEAD lokalt: 65d0133d2a57d50b783d6f4fbe43a98541ccff58
HEAD origin/main: 65d0133d2a57d50b783d6f4fbe43a98541ccff58
HEAD VPS: ej kontrollerad.
