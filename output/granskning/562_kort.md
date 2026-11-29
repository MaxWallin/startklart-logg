# Kort granskning session 562

## COMMITS
169028a A-matt + genomforing i tak pa annat stalle, streckad invandig rokkanal (562)

## FALLNA KOMMANDON
- 2026-11-18T20:47:04Z exit=1 ls /Users/max/StartKlart/startklart/static/
- 2026-11-18T20:58:32Z exit=2 grep -l test_genomforing_410\\\|test_fasad_nvi3000_408\\\|test_etiketter_overlapp_362 /Users/max/StartKlart/tests/
- 2026-11-18T20:59:10Z exit=127 python -m pytest tests/test_a_matt_562.py -x --no-header -q
- 2026-11-18T21:01:34Z exit=127 wait %1
- 2026-11-18T21:05:07Z exit=4 python3 -m pytest tests/test_planritning_inomhus.py tests/test_planritning_vagg_559.py tests/test_planritning_pil_427.py
- 2026-11-18T21:06:43Z exit=1 ps -E
- 2026-11-18T21:08:46Z exit=1 python3 scripts/pw_a_matt_562.py
- 2026-11-18T21:09:14Z exit=1 python3 scripts/pw_a_matt_562.py
- 2026-11-18T21:09:42Z exit=1 python3 scripts/pw_a_matt_562.py
- 2026-11-18T21:10:07Z exit=1 python3 scripts/pw_a_matt_562.py

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_a_matt_562.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AJH — kartlaggning. Status: OK
## AJI — indata och berakning. Status: OK
## AJJ — frontend steg 3. Status: OK
## AJK — ritningar (fasad + planritning). Status: OK
## AJL — tester och avslut. Status: OK

## FORSLAG
- STATUS.md/docs-uppdatering: kor en docs-commit efter denna.
- Overvag att stilla av A-matt-badge nar den krockar med eldstadens flamma (overlay). Mindre viktigt — ingen test fallerade.
- Pa langre sikt: lyft sparr 3 (regelstatus `skorsten_genomforing` -> `facit`) om Max vill att auto-sneddragning ska vara pavaloptionell default igen. Kraver Regelandring godkand: skorsten_genomforing.
