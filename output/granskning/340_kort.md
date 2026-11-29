# Kort granskning session 340

## COMMITS
09ff45e docs: uppdatera CLAUDE.md och STATUS.md

## FALLNA KOMMANDON
- 2026-10-30T20:22:10Z exit=141 git log origin/main --oneline
- 2026-10-30T20:34:00Z exit=2 grep -n pilot/kod\\\|e2e-cookie\\\|set_cookie\\\|e2e_cookie\\\|cookies.set\\\|lokal_hemligt scripts/e2e_prod.py startkla
- 2026-10-30T20:35:36Z exit=1 python3
- 2026-10-30T20:39:33Z exit=1 python3
- 2026-10-30T20:40:15Z exit=1 python3
- 2026-10-30T20:41:29Z exit=1 ls scripts/e2e_prod_288/
- 2026-10-30T20:45:29Z exit=1 python3 output/e2e_prod_340/kor.py --bas https://startklart.ai --kommun 0188 --ut output/e2e_prod_340/0188 --rokkanal be
- 2026-10-30T20:46:15Z exit=1 python3 output/e2e_prod_340/kor.py --bas https://startklart.ai --kommun 0188 --ut output/e2e_prod_340/0188 --rokkanal be
- 2026-10-30T20:54:30Z exit=1 lsof -i :8000
- 2026-10-30T20:57:05Z exit=1 lsof -i :8000

## SVITEN
- 2026-10-30T20:31:04Z  2710 passed, 200 skipped, 51 warnings in 188.77s (0:03:08)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## CK — förkontroll
Status: OK. Nyckelord: passed.
## CL — deploy
Status: OK. Nyckelord: migrations.
## CM — kontroll efter deploy
Status: OK. Nyckelord: e2e_prod_340.
## CN — dokumenten
Status: OK. Nyckelord: COMMITS.
## CO — avslut
Status: OK. Nyckelord: granska.

## FORSLAG
1. Lägg till en kort `--files-list`-flagga på `/api/generate/eldstad`-svaret som pekar ut färdig zip-URL med `/files/`-prefix så att externa klienter inte behöver gissa prefixet. Nytta: färre fallkommandon vid skarpa anrop. Risk: mindre ändring i API-kontraktet.
2. Lägg till en `/api/produkter/eldstad/sok?q=<text>`-route (eller dokumentera `/api/produkter/eldstad/modeller`-anropet i `docs/ref/produktregister_dop.md`) så framtida direkt-anrop slipper 404-dansen i början av CM. Nytta: enklare verifiering i rapporter. Risk: ingen; läsanrop.
3. Byggnaden för Uven 3 visade `shapely.distance(outer.exterior, inner.exterior)=0.3 m` med 0 cm avvikelse — lägg till ett e2e-fast-test (mot cachad fastighet) som låser detta efter deploy. Nytta: fångar framtida regressioner i inre_poly utan skarp körning. Risk: ingen; cachad data.
