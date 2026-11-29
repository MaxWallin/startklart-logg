`scripts/granska.py` kunde markera `lsof -i :<port>` som "forvantad miss" (exit=1 nar porten ar fri) sa att listan Fallna kommandon bara innehaller riktiga problem.
`tests/test_frontend_kontrakt.py` kunde kora i pre-commit-hook mot `static/js/eldstad.js` sa att dynamisk `fd.append('x' + k, ...)` upptacks fore push.
HEAD lokalt: `a285c83e3f830299794a3d2f59478c28965dbc7a`
origin/main: `a285c83e3f830299794a3d2f59478c28965dbc7a`
VPS: ej kontrollerad.
