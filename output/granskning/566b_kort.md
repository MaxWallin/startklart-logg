# Kort granskning session 566b

## COMMITS
b1035c7 Tester: A/B bort i aa, hjalplinje 501q (566b)

## FALLNA KOMMANDON
- 2026-11-20T10:45:45Z exit=127 python -m pytest tests/test_fasadritning_aa.py -x --tb=short
- 2026-11-20T10:46:08Z exit=1 python3 -m pytest tests/test_fasadritning_tva_blad_501.py::test_501q_hjalplinjer_vid_alla_lodratta_mattlinjers_andar -x 
- 2026-11-20T10:46:56Z exit=1 python3 /Users/max/StartKlart/output/korningar/566b/debug_501q.py
- 2026-11-20T10:47:47Z exit=1 python3 -m pytest tests/test_fasadritning_aa.py tests/test_fasadritning_tva_blad_501.py tests/test_nock_vaderstreck_566.

## SVITEN
(inga)

## TESTANDRINGAR
- Edit tests/test_fasadritning_aa.py (HEAD)
  - gammal: assert 'FASAD MOT S\u00d6DER (A)' in text
  - gammal: assert 'FASAD MOT \u00d6STER (B)' in text
  + ny: assert 'FASAD MOT S\u00d6DER' in text

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## ANS — test aa rad 116-117: FASAD MOT
Status: OK
## ANT — hjalplinje 501q
Status: STOPP (Max beslutar om testet)
## ANU — tester, avslut: SAMLAT
Status: AVVIKELSE (test_501q faller, 1 fallande test enligt forvantat, resten gronna)

## FORSLAG
- 501q: utoka exkluderingszonen i `_plan_nyckel_zon_pt` sa pilens tip
ingar (t.ex. `bb[2] + 60` eller baserat pa Nyckelplan-rutans faktiska
bbox i stallet for texten). Alternativt lat testet exkludera lodratta
linjer med langd < ~15 pt (fasadernas verkliga vaggdims ar mycket
langre). Max beslutar.
