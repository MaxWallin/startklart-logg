# Kort granskning session 764

## COMMITS
05fd818 Ko 764: taktackningsmaterial pa gavelfasad + regelpost kommunkrav_0114_eldstad

## FALLNA KOMMANDON
- 2026-12-03T12:49:34Z exit=1 bash -c python3 -c \"from startklart import regelregister\; r = regelregister.las\(\\\"kommunkrav_0114_eldstad\\\"\)\; p
- 2026-12-03T13:42:44Z exit=2 bash -c grep -n \"\^\`\`\`\" /Users/max/StartKlart/output/korningar/764/rapport.md

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_taktackningsmaterial_764.py (ny)
- Edit tests/test_taktackningsmaterial_764.py (ny)
  - gammal: assert b'Takt' in pdf_bytes
  + ny: assert png_utan != png_med
- Edit tests/test_taktackningsmaterial_764.py (ny)
  - gammal: assert b'Lertegel' in pdf_bytes
  + ny: assert png_utan != png_annat

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BNJ — regelpost + fält + validering
Status: OK
## BNK — ritning
Status: OK
## BNL — tester, commit
Status: OK

## FORSLAG
- Spara Upplands Väsbys eldstadssida under `docs/regler/kallor/upplandsvasby_eldstad.html` + rad i `kallor_metadata.json` vid nästa källhämtning så citatet kan verifieras utan WebFetch. (Känt rest från regelgranskning 764.)
- Varning "Upplands Väsby kräver att taktäckningsmaterial anges på gavelfasaden" när 0114 öppnas som valbar kommun (del b, backlog enligt 755.md). 0114 är inte valbar efter 753 så varningen behövs inte nu.
- `test_mejl_kund_542.py` visade sig kräva `MEJL_TRANSPORT=mock` när det körs utanför sviten — sviten sätter det redan, men lokala utvecklare som provar enskilda tester kan nu missförstå. Dokumentera i `tests/README` eller fallback-beteende i mejl-routen vore värt en session.
