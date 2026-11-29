# Kort granskning session 182

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-10-17T17:26:42Z exit=1 ps -p 26710 -o %cpu\,%mem\,etime\,cmd
- 2026-10-17T17:30:08Z exit=1 pgrep -P 26710
- 2026-10-17T17:31:00Z exit=1 python3 -m pytest tests/test_etjanst.py -v
- 2026-10-17T17:49:28Z exit=1 wc -l /private/tmp/claude-501/-Users-max-StartKlart/04120deb-212f-48b9-93fd-89a8d683e7e8/tasks/bp8iej8yt.output
- 2026-10-17T17:49:39Z exit=1 python3 -m pytest tests/test_e2e_prod_kommun.py::test_alla_fem_koderna_gar_att_valja -v
- 2026-10-17T17:51:04Z exit=1 lsof -i :8000
- 2026-10-17T18:50:07Z exit=1 grep -n Tillatna\\\|Till\\u00e5tna\\\|undantag\\\|Undantag scripts/hooks/sparra_kommando.py
- 2026-10-17T19:06:00Z exit=1 python3 -m pytest tests/ -q --tb=line
- 2026-10-17T19:45:13Z exit=1 ls -la output/e2e_180
- 2026-10-17T19:51:34Z exit=1 grep -n PILOTKOMMUNER\\\|pilotkommun CLAUDE.md
- 2026-10-17T19:52:20Z exit=1 lsof -i :8000

## SVITEN
- 2026-10-17T17:30:05Z  2237 passed, 1 skipped, 54 warnings in 1029.68s (0:17:09)
- 2026-10-17T17:49:28Z  1 skipped (hel svit)
- 2026-10-17T19:06:00Z  1 skipped (hel svit)
- 2026-10-17T19:26:56Z  2243 passed, 1 skipped, 54 warnings in 1061.38s (0:17:41)

## TESTANDRINGAR
- Edit tests/test_etjanst.py (ny)
  - gammal: assert resp.status_code == 200
  - gammal: assert 'falt_id' not in f, 'Okand kommun ska sakna falt_id, fick: %s' % f
  + ny: assert resp.status_code == 422
- Edit tests/test_etjanst.py (ny)
  - gammal: assert resp.status_code == 200
  - gammal: assert 'falt_id' not in f, 'Okand kommun ska sakna falt_id, fick: %s' % f
  + ny: assert resp.status_code == 422

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
(inga)

## FORSLAG
(1) Uppdatera `scripts/hooks/sparra_kommando.py:_tillatna_tester` sa den ocksa accepterar `Tillatna testandringar: tests/<fil>::<test>, ...`-syntax (plockar ut filnamnet fran `::`), sa Max kan skriva de godkanda testerna med sitt vanliga namn-format utan att behova hitta pa en bar fil-rad.
(2) Lagg till ett nytt `tests/test_hook_rapport.py`-fall for `rel in tillatna` nar prompten anvander `och` i stallet for `,` — den nuvarande hookens testlista fangar inte den vanliga manskliga listsyntaxen.
(3) Nar bolaget bildas och OMBUDSMODELL=startklart aktiveras: lagg PILOTKOMMUNER-kontrollen aven i `/api/mejl/skicka` sa att 422-fallet syns tidigt i hela kedjan (idag kollas den bara i generate och fasad_forhandsvisning).
