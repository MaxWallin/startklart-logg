# Kort granskning session 293

## COMMITS
2949194 feat(session293): sista sidans lista byggs ur zip + saknade; filter tar bort Materialinventering nar den saknas

## FALLNA KOMMANDON
- 2026-10-27T11:34:21Z exit=1 wc -l /Users/max/StartKlart/static/js/rivning.js /Users/max/StartKlart/static/rivning.html
- 2026-10-27T11:41:47Z exit=2 python3 scripts/pilotkod.py
- 2026-10-27T12:29:44Z exit=1 lsof -ti:8000

## SVITEN
- 2026-10-27T12:27:33Z  2751 passed, 5 skipped, 57 warnings in 2283.77s (0:38:03)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
- Write tests/test_rivning_lista_293.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## WK — baslinje
## WL — listan ur samma kalla
## WM — tester och avslut

## FORSLAG
- Overvag en delad knapp "ersatt saknade handlingar" / "hoppa over material" direkt pa sista sidan — i dag maste anvandaren navigera tillbaka via "wizStep". Nytta: snabbare felratting. Risk: fler flodesvagar i wizarden.
- Overvag att `/api/generate/materialinventering` returnerar 400 i stallet for 422 nar `inventering` ar None, sa `r.ok`-vagen loggar tydligt att anvandaren hoppade. Nytta: enklare telemetri. Risk: tester som fangar 422 maste uppdateras.
- Overvag att losta ut arcname-tokens i gemensam modul (zip_handlingar.py), sa JS inte riskerar driva isar fran serverns `_RIVNING_PLAN`. Nytta: en kalla, en lista. Risk: byggsteg som genererar JS fran Python.
