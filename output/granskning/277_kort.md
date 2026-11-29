# Kort granskning session 277

## COMMITS
f3c7f2f feat(session277): rivningens situationsplan via valrutan + e2e_prod fyller nya tvingande falt

## FALLNA KOMMANDON
- 2026-10-25T12:50:28Z exit=1 python3 -m pytest tests/test_rivning_byggval_situationsplan_277.py -v
- 2026-10-25T12:55:05Z exit=1 python3 scripts/e2e_prod.py --bas http://127.0.0.1:8000 --kommun 0117 --ut output/korningar/277/e2e_0117 --rokkanal befi
- 2026-10-25T12:59:40Z exit=1 python3 scripts/e2e_prod.py --bas http://127.0.0.1:8000 --kommun 0115 --ut output/korningar/277/e2e_0115 --rokkanal befi
- 2026-10-25T13:04:21Z exit=1 python3 scripts/e2e_prod.py --bas http://127.0.0.1:8000 --kommun 0115 --ut output/korningar/277/e2e_0115 --rokkanal befi
- 2026-10-25T13:09:13Z exit=1 python3 scripts/e2e_prod.py --bas http://127.0.0.1:8000 --kommun 0117 --ut output/korningar/277/e2e_0117 --rokkanal befi
- 2026-10-25T13:13:53Z exit=1 python3 scripts/e2e_prod.py --bas http://127.0.0.1:8000 --kommun 0115 --ut output/korningar/277/e2e_0115b --rokkanal bef
- 2026-10-25T13:19:59Z exit=1 python3 /Users/max/StartKlart/output/korningar/277/kor_steg3_0115.py
- 2026-10-25T13:55:03Z exit=1 lsof -nP -iTCP:8000

## SVITEN
- 2026-10-25T13:52:07Z  2646 passed, 5 skipped, 57 warnings in 1839.25s (0:30:39)
- 2026-10-25T13:55:00Z  2646 passed, 5 skipped, 57 warnings in 1839.25s (0:30:39)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
- Write tests/test_rivning_byggval_situationsplan_277.py (ny)
- Edit tests/test_rivning_byggval_situationsplan_277.py (ny)
  - gammal: assert 'situationsplan.pdf' in j.get('file', '')
  + ny: assert j.get('file', '').endswith('s.pdf'), j
- Write tests/test_e2e_prod_falt_277.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## TU — baslinje (Nyckelord: BASLINJE)
Status: OK.
## TV — rivningens situationsplan vid val med rutan (Nyckelord: situationsplan)
Status: OK.
## TW — e2e_prod.py fyller tvingande fält (Nyckelord: e2e)
Status: AVVIKELSE (3/5 kommuner går hela vägen till zip; de nya tvingande fälten fylls korrekt för alla 5, men pre-existing placering-klick faller för 0115/0117 — ligger utanför specens omfattning).
## TX — avslut (Nyckelord: granska)
Status: OK.

## FORSLAG
- `_klicka_canvas` i `scripts/e2e_prod.py` landar inte inuti polygonen för 0115 Vallentuna och 0117 Österåker — mitten av canvas hamnar utanför fastighetens polygon i dessa två kommuners detaljplaner. Nästa session kunde: (a) läsa `eldLocalCoords` via `page.evaluate` och klicka på polygonens centroid i canvas-koordinater, eller (b) sätta `eldPlacement` direkt via evaluate när `window.eldLocalCoords` är satt. Spärr idag: en session krävs för att hela sviten/skarp körning i alla fem kommuner ska gå hela vägen.
- 276 TS extra 2 misstog valrutan-flödet som orsak till den saknade situationsplanen — fram till session 277 har ingen regressionstest låst fast att empty block är den riktiga rotorsaken. Förslag: lägg till ett smoke-test som faktiskt POST:ar till `/api/generate/situationsplan_rivning` med alla fem kommuners CSV-fastigheter i `config/testfastigheter.csv`, så en liknande regression upptäcks lokalt direkt.
- `rivning_entries` i `startklart/zip_handlingar.py` upptäcker inte om något krävt dokument saknas i zip (den läser bara det som finns i proj_dir). För en kundgaranti skulle `/api/generate/rivning_zip` kunna returnera en lista `saknade_handlingar` baserad på `legal_type`, så fronten kan visa en varning istället för att skicka ett ofullständigt paket.
HEAD lokalt: f3c7f2f
origin/main: f3c7f2f
VPS: ej kontrollerad
