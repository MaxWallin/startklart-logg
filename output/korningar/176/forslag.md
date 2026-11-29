Lagg till en sekundar `max_lifetime` pa pooltrad som varit idle > 30 min for att undvika regel-dubbletter mellan `max_idle` och Neon:s egen scale-to-zero.
Spegla retry/pool-kwargs till `startklart/routes/eldstad.py` (eller lat routern anvanda `db.query` utan explicit timeout) sa att `READ_TIMEOUT=3 s` inte tar bort retry-nyttan nar poolen sjalv ar snabb men Neon ar langsam.
Matning i produktion — rate per dygn pa `psycopg.pool - discarding closed connection`, sa att effekten av keepalives + max_idle=60 kan verifieras over natten.
--
HEAD lokalt: `83586f4a432b5a9e9d73c9e74ff889091927440e`
origin/main: `83586f4a432b5a9e9d73c9e74ff889091927440e`
VPS: `be9dbb7` (sedan session 171, ingen deploy denna session)
