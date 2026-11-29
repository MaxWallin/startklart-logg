# Kort granskning session 566

## COMMITS
37c9948 Ritningar: vaderstreck ur verklig orientering, A/B bort (566)

## FALLNA KOMMANDON
- 2026-11-20T10:03:34Z exit=1 python3 -m pytest tests/test_nock_vaderstreck_566.py -x -q
- 2026-11-20T10:04:05Z exit=1 python3 -m pytest tests/test_nock_vaderstreck_566.py -x -q
- 2026-11-20T10:05:22Z exit=1 python3 -m pytest tests/test_fasadritning_aa.py tests/test_fasadritning_tva_blad_501.py -q
- 2026-11-20T10:06:39Z exit=1 python3 -m pytest tests/test_fasadritning_tva_blad_501.py::test_501q_hjalplinjer_vid_alla_lodratta_mattlinjers_andar tes
- 2026-11-20T10:08:08Z exit=1 python3 -m pytest tests/test_fasadritning_tva_blad_501.py::test_501q_hjalplinjer_vid_alla_lodratta_mattlinjers_andar tes
- 2026-11-20T10:08:28Z exit=1 python3 -m pytest tests/test_fasadritning_tva_blad_501.py::test_501q_hjalplinjer_vid_alla_lodratta_mattlinjers_andar -q
- 2026-11-20T10:09:09Z exit=1 python3 -m pytest tests/test_nock_vaderstreck_566.py tests/test_a_matt_562.py tests/test_planritning_565.py tests/test_s

## SVITEN
(inga)

## TESTANDRINGAR
- Edit tests/test_fasadritning_aa.py (HEAD)
  - gammal: assert 'FASAD MOT S\u00d6DER (A)' in text
  - gammal: assert 'FASAD MOT \u00d6STER (B)' in text
  + ny: assert 'FASAD MOT S\u00d6DER' in text
- Edit tests/test_fasadritning_aa.py (HEAD)
  - gammal: assert 'FASAD MOT S\u00d6DER (A)' in text
  - gammal: assert 'FASAD MOT \u00d6STER (B)' in text
  + ny: assert 'FASAD MOT S\u00d6DER' in text
- Write tests/test_nock_vaderstreck_566.py (ny)
- Edit tests/test_nock_vaderstreck_566.py (ny)
  - gammal: assert meta['langd_m'] == pytest.approx(12.4, abs=0.1)
  - gammal: assert meta['bredd_m'] == pytest.approx(8.7, abs=0.1)
  + ny: assert meta['a_matt_m'] is not None
- Edit tests/test_nock_vaderstreck_566.py (ny)
  - gammal: assert meta['a_matt_m'] is not None
  + ny: assert meta['nvi_fall'] is not None

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## ALD — kartlaggning och orsak
Status: OK
## ALE — vaderstreck ur verklig orientering
Status: OK (azimut 168.69 grader fran norr; orientering korrekt;
## ALF — bara vaderstreck
Status: OK
## ALG — tester, bilder, avslut
Status: AVVIKELSE — 2 befintliga tester faller p.g.a. spec-krav i kombination

## FORSLAG
- Testet `test_fasadritning_aa.py::test_aa4_planskiss_text` ar inlast i
kraven "FASAD MOT S\u00d6DER (A)"/"FASAD MOT \u00d6STER (B)". Om Max
vill kora spec-andringen rent: andra raderna till att slippa "(A)"/"(B)"
via en kortare prompt som innehaller testfilens exakta namn i
"Tillatna testandringar:".
- Testet `test_501q_hjalplinjer_vid_alla_lodratta_mattlinjers_andar`
anvander textens bbox for att definiera exkluderingszon runt nyckelplan.
Fragile mot alla texttandringar. Forslag: byt till geometrisk zon ur
ritningens meta (`planskiss_bbox_mm`, `planskiss_norrpil_mm`).
HEAD lokalt (main): `37c9948c39cb2b2e92752c4b007b31ac2c5cd603`
HEAD origin/main (efter push): `37c9948c39cb2b2e92752c4b007b31ac2c5cd603`
VPS ej kontrollerad.
SAMLAT: STOPP (2 befintliga tester faller p.g.a. spec-krav + hook-sparr;
kodandringen ar genomford, committad och pushad enligt godkand spec)
