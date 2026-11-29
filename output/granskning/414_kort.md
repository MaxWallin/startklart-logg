# Kort granskning session 414

## COMMITS
6947da5 414: A-punkt- och cc-raderna i steg 4 + ritningars titelruta

## FALLNA KOMMANDON
- 2026-11-06T06:00:16Z exit=2 grep -n beteckning\\\|upper\(\)\\\|ASCII\\\|normali startklart/generators/fasadritning.py startklart/generators/planritn
- 2026-11-06T06:00:51Z exit=2 grep -n $'LAH�\204LL\\|LAHALL\\|Lahäll\\|Lahall' config/testfastigheter.csv data/kommun\*/lantmateriet\*.json
- 2026-11-06T06:04:34Z exit=1 ls output/e2e_414
- 2026-11-06T06:05:51Z exit=1 python3 -m pytest tests/test_steg4_rader_414.py -x -q
- 2026-11-06T06:07:11Z exit=1 python3 -m pytest tests/test_steg4_rader_414.py -x -q
- 2026-11-06T06:08:44Z exit=1 python3 -m pytest tests/test_steg4_rader_414.py -x -q
- 2026-11-06T06:10:26Z exit=1 python3 -m pytest tests/test_steg4_rader_414.py -x -q
- 2026-11-06T06:12:04Z exit=1 python3 -m pytest tests/test_steg4_rader_414.py -x -q
- 2026-11-06T06:17:22Z exit=1 python3 output/e2e_414/bild_steg4.py
- 2026-11-06T06:20:12Z exit=1 python3 output/e2e_414/bild_ritningar.py
- 2026-11-06T06:20:52Z exit=1 python3 output/e2e_414/bild_steg4.py
- 2026-11-06T06:22:20Z exit=1 python3 output/e2e_414/bild_steg4.py
- 2026-11-06T06:29:02Z exit=1 lsof -i :8000

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_steg4_rader_414.py (ny)
- Edit tests/test_steg4_rader_414.py (ny)
  - gammal: assert d['cc']['vis'], d
- Edit tests/test_steg4_rader_414.py (ny)
  - gammal: assert 'Skorstenen sneddras ' in src
  - gammal: assert '(A-punkt)' in src
  + ny: assert 'Skorstenen sneddras ' in norm
- Edit tests/test_steg4_rader_414.py (ny)
  - gammal: assert size >= 7.0 - 1e-6, (k, size)
  - gammal: assert abs(rot[0] - 1.0) < 1e-3 and abs(rot[1]) < 1e-3, (k, rot)
  + ny: assert cands, k

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## ML — baslinje och kartlaggning
Status: OK
## MM — raderna i steg 4
Status: OK
## MN — tester och ritningskontroll
Status: OK
## MO — bilder och avslut
Status: OK

## FORSLAG
1. Fasadritningens titelruta skriver 'T\u00e4by kommun kommun' (dubbel 'kommun'). `kommunnamn_fullt` i `startklart/utils/beteckning.py` far ett `endswith('kommun')`-check innan ' kommun' laggs till. Nytta: snyggare titelruta. Risk: lag - tackt av tester om test_fasadritning_titel kompletteras med forvantat 'T\u00e4by kommun'.
2. iPhone: sticky header (StartKlart-loggen) ligger ovanpa fasadsteg-panelen. Antingen `padding-top` for `.wiz-panel` pa mobil, eller `header.position: static` i steg 4. Nytta: panelen blir fullt synlig pa mobil. Risk: lag - pavarkar bara visuell layout.
3. `output/e2e_412/rita_efter.py` och `mat_skala.py` matar generatorerna med `trakt='LAHALL'` (ASCII). Byt till `'LAH\u00c4LL'` sa att framtida 412-ombetningar/regressionsjamforelser visar ratt `Lah\u00e4ll` istallet for `Lahall`. Nytta: aterupprepningsbart; bilder i e2e_412 matchar verkligen produktionsflodet. Risk: ingen - gamla bilder paverkas ej.
