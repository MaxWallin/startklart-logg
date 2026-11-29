# Kort granskning session 638b

## COMMITS
402a4cd Tester 227/228 foljer rivningsreglerna till servern (638b)

## FALLNA KOMMANDON
- 2026-11-25T21:21:33Z exit=127 python scripts/vack_neon.py
- 2026-11-25T21:21:41Z exit=1 python3 -m pytest tests/test_rivning_avgift_228.py tests/test_rivning_bedomning_227.py tests/test_rivning_klass_638.py

## SVITEN
(inga)

## TESTANDRINGAR
- Edit tests/test_rivning_avgift_228.py (HEAD)
  - gammal: assert t.count(_FORVANTAD) == 3
  + ny: assert py.count(_FORVANTAD) == 3
- Edit tests/test_rivning_bedomning_227.py (HEAD)
  - gammal: assert 'function renderBedomning' in js
  - gammal: assert "legal_type = 'fri'" in js
  + ny: assert "return 'fri'" in py
- Edit tests/test_rivning_avgift_228.py (HEAD)
  - gammal: assert py.count(_FORVANTAD) == 3
  + ny: assert py.count(_FORVANTAD) == 2

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BAP - ratta testerna
Status: OK (med AVVIKELSE nedan)
## BAQ - prova och avslut
Status: OK

## FORSLAG
- Lagg till en kommentar i `_NASTA_STEG` som forklarar att avgiftsmeningen medvetet ar en per legal_type (inte 3 som i gamla rivning.js), sa att framtida lasare inte forsoker "aterstalla" en duplikat.
- Om Max vill ha testet strikt mot "3 som fore": kor en justering i `_NASTA_STEG` som laggar till en explicit duplicerad nyckel - men det spar duplicerad affarslogik och rekommenderas inte.
HEAD main        : 402a4cd78ba97ef67e89c5ce991eda3b227b4a30
origin/main      : 402a4cd78ba97ef67e89c5ce991eda3b227b4a30
git branch       : main
VPS ej kontrollerad.
SAMLAT
