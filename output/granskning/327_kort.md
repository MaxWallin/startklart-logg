# Kort granskning session 327

## COMMITS
a285c83 fix(session327): bokstavliga fd.append for vaggfalten

## FALLNA KOMMANDON
- 2026-10-30T09:08:54Z exit=1 python3 -m pytest tests/test_frontend_kontrakt.py -q -rs
- 2026-10-30T09:17:22Z exit=1 lsof -i :8000

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AZ — rattning
Status: OK
## BA — avslut
Status: OK

## FORSLAG
1. `scripts/granska.py` kunde markera `lsof -i :<port>` som "forvantad miss" (exit=1 nar porten ar fri) sa att listan Fallna kommandon bara innehaller riktiga problem.
2. `tests/test_frontend_kontrakt.py` kunde kora i pre-commit-hook mot `static/js/eldstad.js` sa att dynamisk `fd.append('x' + k, ...)` upptacks fore push.
HEAD lokalt: `a285c83e3f830299794a3d2f59478c28965dbc7a`
origin/main: `a285c83e3f830299794a3d2f59478c28965dbc7a`
VPS: ej kontrollerad.
