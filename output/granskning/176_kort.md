# Kort granskning session 176

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-10-17T13:04:15Z exit=1 lsof -ti:8000

## SVITEN
- 2026-10-17T12:26:04Z  2215 passed, 1 skipped, 54 warnings in 890.65s (0:14:50)
- 2026-10-17T12:44:43Z  2220 passed, 1 skipped, 54 warnings in 915.89s (0:15:15)

## TESTANDRINGAR
- Write tests/test_db_retry.py (ny)
- Write tests/test_eldgen_retry_176.py (ny)
- Edit tests/test_eldgen_retry_176.py (ny)
  + ny: assert res['status'] == 200 and res['ok'] is True
- Edit tests/test_eldgen_retry_176.py (ny)
  + ny: assert fel is not None

## BORTTAGNA ELLER SKIPPADE
- tests/test_db_retry.py: pytest.skip('psycopg inte installerat')

## STATUS PER BETECKNING
(inga)

## FORSLAG
1. Lagg till en sekundar `max_lifetime` pa pooltrad som varit idle > 30 min for att undvika regel-dubbletter mellan `max_idle` och Neon:s egen scale-to-zero.
2. Spegla retry/pool-kwargs till `startklart/routes/eldstad.py` (eller lat routern anvanda `db.query` utan explicit timeout) sa att `READ_TIMEOUT=3 s` inte tar bort retry-nyttan nar poolen sjalv ar snabb men Neon ar langsam.
3. Matning i produktion — rate per dygn pa `psycopg.pool - discarding closed connection`, sa att effekten av keepalives + max_idle=60 kan verifieras over natten.
---
HEAD lokalt: `83586f4a432b5a9e9d73c9e74ff889091927440e`
origin/main: `83586f4a432b5a9e9d73c9e74ff889091927440e`
VPS: `be9dbb7` (sedan session 171, ingen deploy denna session)
