# Kort granskning session 175

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-10-17T12:09:45Z exit=1 python3 scripts/e2e_prod.py --bas https://startklart.ai --kommun 0160 --enhet max --ut output/e2e_prod_175
- 2026-10-17T12:11:16Z exit=1 lsof -i :8000

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
(inga)

## FORSLAG
1. Lat /api/generate/eldstad retra pa `DatabaseUnavailable` en gang med nyoppnad anslutning (motsvarande produkter-routerns monster), eller hoj `timeout` for READ_TIMEOUT fran 3 s till 8 s. Nytta: eliminerar 503 nar en killad conn tas ur poolen. Risk: 8 s innan 503 blir langre vantan vid akut Neon-haveri.
2. Satt `max_lifetime` och `max_idle` pa `ConnectionPool` (t.ex. 300 s respektive 60 s) sa att pausade Neon-anslutningar inte lamnas i poolen. Nytta: `discarding closed connection` upphor. Risk: fler anslutningar oppnas, men min_size=0 → ingen baseline-last.
3. TCP keepalive i psycopg kwargs (`'keepalives': 1, 'keepalives_idle': 30, 'keepalives_interval': 10, 'keepalives_count': 3`). Nytta: killade anslutningar upptacks tidigt. Risk: liten.
