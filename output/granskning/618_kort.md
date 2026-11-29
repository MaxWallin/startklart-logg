# Kort granskning session 618

## COMMITS
c4ae37e Not 1 neutral + varning under nock (618)

## FALLNA KOMMANDON
- 2026-11-23T18:50:02Z exit=127 python scripts/vack_neon.py
- 2026-11-23T18:50:35Z exit=1 python3 -m pytest tests/test_not_layout_496b.py tests/test_fasadvarning_varfor_589.py tests/test_visa_skorsten_472.py te
- 2026-11-23T18:51:25Z exit=1 python3 -m pytest tests/test_not_layout_496b.py tests/test_not_under_nock_496.py tests/test_not_under_nock_618.py -xvs
- 2026-11-23T18:52:34Z exit=1 python3 -m pytest tests/test_not_under_nock_496.py tests/test_not_layout_496b.py tests/test_fasadvarning_varfor_589.py t
- 2026-11-23T18:53:26Z exit=1 python3 -m pytest tests/test_regelgaranti_434.py::test_sparr1_inga_okanda_regelforekomster -xvs
- 2026-11-23T18:56:49Z exit=2 grep -l LIEN /Users/max/StartKlart/output/korningar/615/bilder /Users/max/StartKlart/output/korningar/615/claude.jsonl /

## SVITEN
(inga)

## TESTANDRINGAR
- Edit tests/test_not_under_nock_496.py (HEAD)
  + ny: assert 'tillverkarnas anvisningar (fall' not in norm, norm
- Edit tests/test_kommunprofil_2380_595.py (HEAD)
  - gammal: assert any('n\u00e5r skorstenen inte upp till nock' in w for w in warnings)
  + ny: assert any('Kommunen kan beg\u00e4ra komplettering' in w
- Write tests/test_not_under_nock_618.py (ny)
- Edit tests/test_entreprenor_bara_namn_591.py (HEAD)
  - gammal: assert '?v=20261123b' in HTML
  + ny: assert '?v=20261123c' in HTML
- Edit tests/test_entreprenor_bara_namn_591.py (HEAD)
  - gammal: assert '?v=20261123b' in HTML
  + ny: assert '?v=20261123c' in HTML

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AVI — Ritningen
Status: OK
## AVJ — Varningen i formularet
Status: OK
## AVK — Prova och avslut
Status: OK

## FORSLAG
- Pilot-kundguiden placerar for nuvarande `_kundguide_noter` i en samlad not-sektion, inte strikt under skorstensavsnittet. Om Max vill att monteringsanvisning-raden syns direkt under skorstensradden i guiden behovs en egen anchor i kundguide_layout.py (rors inte av mig per CLAUDE.md).
- Ren upp overflodiga poster i `kanda_forekomster.json` for eldstad.py-rader som inte langre finns i koden, nar nasta sesion andrar text dar.
