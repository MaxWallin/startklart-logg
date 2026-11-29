# Kort granskning session 550

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-11-16T07:25:54Z exit=2 bash /Users/max/StartKlart/scripts/svit.sh 550
- 2026-11-16T07:25:54Z exit=2 bash /Users/max/StartKlart/scripts/svit.sh 550
- 2026-11-16T07:28:11Z exit=2 bash /Users/max/StartKlart/scripts/svit.sh 550

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AHJ — forkontroll
Status: STOPP (lokal svit kunde inte starta uvicorn mot Neon; PoolTimeout bade i forsta och andra korningen — "Samma igen: STOPP" enligt spec).
## AHK — deploy
Status: EJ KORD (AHJ STOPP, inget mer mot servern per spec).
## AHL — kontroll efter deploy
Status: EJ KORD (AHK ej kord).
## AHM — dokumenten
Status: EJ KORD (AHK ej kord, ingen deploy att dokumentera).
## AHN — avslut
Status: OK.

## FORSLAG
1. **Neon-pool-timeout kvarstar som blockerare.** Lokalt svit mot Neon har nu stoppat tva sessioner i rad (549 DNS-fall, 550 PoolTimeout vid kall-start). Max bor overvaga:
- Hoja pool-timeout fran 8 → 30 s i `startklart/db.py` (eller lagga til env `DB_POOL_TIMEOUT`), sa Neon's kall-start pa ~38 s inte stoppar sviten vid forsta anslutningen.
- Alternativt: warm-up-steg i `scripts/svit.sh` som gor en bred direkt psycopg-anslutning fore uvicorn-start (30 s timeout), sa poolen inte behover vacka Neon fran sitt lifespan.
2. **549 Forslag 2 kvarstar oatgardat:** utoka "Natverk"-undantaget i spec-mallen med PoolTimeout (ar nu med i 550 men inte i mall). Rakna med att 551 gor det explicit.
3. **549 Forslag 3 kvarstar oatgardat:** pre-flight i `scripts/svit.sh` som detekterar DB-pool-timeout snabbt och avbryter med tydligt besked (sparar 8 s snarare an 27 min i detta fall, men fortfarande tydligare felmeddelande).
4. **Pre-existing bug fran 548 kvarstar oatgardat:** `startklart/config/__init__.py:26` `OUTPUT_DIR` pekar pa `startklart/output/` i stallet for repo-rotens `output/`. Skrivningar sprids pa tva mappar (`mejl/utskick.py` skriver i repo-rotens output, `_run_dir_for` letar i startklart/output). Ratta OUTPUT_DIR.
5. **549 forslag 1 kvarstar:** ny deploy nar Neon-latensen ar stabil (eller pool-timeout ar hojd); samma spec (eventuellt 551).
