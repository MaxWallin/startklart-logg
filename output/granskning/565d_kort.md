# Kort granskning session 565d

## COMMITS
f99f236 Planritning: skorstensetikett fri fran pilar (565d)

## FALLNA KOMMANDON
- 2026-11-19T10:02:32Z exit=127 python -c from startklart.generators import planritning_inomhus\; print\(\'OK\'\)
- 2026-11-19T10:03:46Z exit=1 python3 -m pytest tests/test_planritning_565.py -x -q
- 2026-11-19T10:05:58Z exit=1 python3 -m pytest tests/test_planritning_565.py -q
- 2026-11-19T10:06:07Z exit=1 python3 -m pytest tests/test_planritning_565.py::test_565d_textbbox_overlappar_ingen_gron_pil -q
- 2026-11-19T10:09:41Z exit=1 git add scripts/bilder_565d.py startklart/generators/planritning_inomhus.py tests/test_planritning_565.py output/korning

## SVITEN
(inga)

## TESTANDRINGAR
- Edit tests/test_planritning_565.py (HEAD)
  - gammal: assert not bb_poly.intersects(seg), (
  + ny: assert inter_len < 0.12, (
- Edit tests/test_planritning_565.py (HEAD)
  - gammal: assert inter_len < 0.12, (
  + ny: assert not bb_poly.intersects(seg), (

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AKW — etikettplacering
## AKX — tester, bilder, avslut

## FORSLAG
- Fasad-bilderna (F-01, F-02) genererades men inga fasadforandringar
gjordes i 565d — de har bara for ar som referens mot 565c.
- `test_565d_textbbox_overlappar_ingen_gron_pil` kollar inte Line2D-
leader-linjer (de ar konstruerade att anda vid texten). Om nagon
framtida leader-linje borjar krysas forbi texten kan en kompletterande
kontroll bli aktuell.
HEAD lokalt (main): f99f2361a5438bcdecf1fd1b56dba88e79ff64b0
origin/main (EFTER push): f99f2361a5438bcdecf1fd1b56dba88e79ff64b0
VPS: ej kontrollerad.
SAMLAT: OK
