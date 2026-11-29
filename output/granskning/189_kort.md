# Kort granskning session 189

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-10-18T17:17:39Z exit=2 python3 scripts/baslinje.py
- 2026-10-18T17:18:02Z exit=1 python3 -c $'\nfrom startklart.db import db\nwith db.cursor() as cur:\n    cur.execute("""SELECT varumarke, modell, (spe
- 2026-10-18T17:48:02Z exit=1 grep -n testfastigheter config/testfastigheter.csv
- 2026-10-18T17:56:56Z exit=1 python3 scripts/e2e_prod.py --bas http://localhost:8000 --kommun 0160 --rokkanal befintlig --takform sadeltak --ut outpu
- 2026-10-18T17:59:10Z exit=1 cat output/e2e_189/0160/zip.txt output/e2e_189/0160/falt_steg4.txt output/e2e_189/0162/zip.txt output/e2e_189/0162/falt_
- 2026-10-18T18:18:24Z exit=127 wait 80370
- 2026-10-18T18:21:27Z exit=1 lsof -i :8000
- 2026-10-18T18:24:08Z exit=1 python3 scripts/baslinje.py --head de5e200
- 2026-10-18T18:24:08Z exit=1 python3 scripts/baslinje.py --head de5e200

## SVITEN
- 2026-10-18T17:36:37Z  2248 passed, 1 skipped, 54 warnings in 1094.68s (0:18:14)
- 2026-10-18T17:36:51Z  2248 passed, 1 skipped, 54 warnings in 1094.68s (0:18:14)
- 2026-10-18T17:50:46Z  2250 passed, 1 skipped, 54 warnings in 1137.74s (0:18:57)
- 2026-10-18T17:56:51Z  2250 passed, 1 skipped, 54 warnings in 1137.74s (0:18:57)

## TESTANDRINGAR
- Write tests/test_matt_ruta_189.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
(inga)

## FORSLAG
1. Lägg till en SELECT-driven test (`tests/test_matt_ruta_apifalt.py`) som verifierar att `_bygg_eldstad_post` returnerar `rokgas_temp_c_kalla` för alla varumärken utan browser — snabbare feedback om nyckeln tappas i framtida refactor.
2. `scripts/e2e_prod.py --bas http://localhost:8000` kräver att servern är startad med `KUNDFLODE=1` för att fasadsteget ska aktiveras; en kort rad i `--help` eller en förcheck i början av scriptet (`GET /api/mejl/status` → verifiera `kundflode:true`) skulle spara en förspilld körning.
3. Lägg till en kort rad i `docs/ref/frontend.md` om `matt-ruta`-klasserna så att nästa UI-ändring återanvänder samma mönster istället för att hitta på nya.
