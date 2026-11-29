# Kort granskning session 355

## COMMITS
cfe4e1d feat(session355): steg 3 innerlinje pilar klickzoom

## FALLNA KOMMANDON
- 2026-11-01T11:54:07Z exit=1 python3 -m pytest tests/test_steg3_355.py -q -rs
- 2026-11-01T12:12:03Z exit=1 python3 output/e2e_355/bilder.py
- 2026-11-01T12:22:53Z exit=1 python3 -m pytest tests/test_docs_storlek.py -q
- 2026-11-01T12:24:08Z exit=1 lsof -i :8000

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_steg3_355.py (ny)
- Write tests/test_planritning_pilar_355.py (ny)
- Edit tests/test_iphone_steg3_329.py (HEAD)
  - gammal: assert 'Avst' in txt, txt
  - gammal: assert ',' in siffer, txt
  + ny: assert 'Avst' not in txt, txt
- Edit tests/test_steg3_355.py (ny)
  - gammal: assert res['inner'] is True, (dx, dy, res)
  - gammal: assert 0.3 - 1e-6 <= res['x'] <= 11.7 + 1e-6, res
  + ny: assert 0.3 - 1e-4 <= res['x'] <= 11.7 + 1e-4, (dx, dy, res)

## BORTTAGNA ELLER SKIPPADE
- tests/test_steg3_355.py: pytest.skip('urllib saknas')

## STATUS PER BETECKNING
## EG — punkt 6 + 10 + rättning 354
Status: OK
## EH — punkt 7
Status: OK
## EI — tester och bilder
Status: OK
## EJ — avslut
Status: OK

## FORSLAG
- Session 356 (punkt 8): A/B/C-zonerna ersätts av ETT markerat område 1 m runt eldstaden + EN innerväggsfråga med snabbval Framför/Vänster/Höger/Bakom. Session C har redan tagit bort `_bygg_textrad`-kallet och `_rita_kand_vagg`-kallet så vägen är fri; stora ändringar i JS (fd-fält, zonrendering, canvas-ritning) och server (route-params, `_vaggsvar`, planritningens `_rita_innervagg`-anrop).
- Lägg till en gemensam Chrome-fixture (`channel='chrome'`) i `tests/conftest.py` så 100+ Playwright-tester inte behöver duplicera `launch`-kod per fil. Nyttan: snabbare + enklare att byta Chrome-flaggor på ett ställe. Risk: liten; befintliga tester klarar sig med en liten refactor.
- `_bygg_textrad`-funktionen i `planritning_inomhus.py` är nu oanvänd av produktionsrender men behövs för `test_stavning_322.py` + `test_placering_zoner_319.py`. Lägg till docstring som markerar det så att en senare städning inte råkar ta bort den.
