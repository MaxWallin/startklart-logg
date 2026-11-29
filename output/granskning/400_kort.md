# Kort granskning session 400

## COMMITS
7c9ca53 docs: uppdatera CLAUDE.md och STATUS.md

## FALLNA KOMMANDON
- 2026-11-04T20:01:30Z exit=1 ls -la tests/test_svit_sh\*.py
- 2026-11-04T20:06:34Z exit=1 lsof -i :8000

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_svit_sh_400.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## KJ — baslinje och gren
Status: OK
## KK — svit.sh
Status: OK
## KL — avslut
Status: OK

## FORSLAG
- `scripts/granska.py` kan losa upp `errors`-raden sarskilt (i dag loggas den bara om pytest skriver `N errors` i tail), sa fallna svitkorningar med collection error noteras tydligt i granskningen.
- `test_health_kontrolleras_med_200` matchar exakt curl-raden — flytta stranggen till en konstant i svit.sh om raden ska kunna formateras om utan att testet gar sonder.
- Lagg till ett pytest-prov i `tests/test_svit_sh_400.py` som verifierar att SVIT STOPP inte skrivs vid 10 skipped + 0 failed + 0 errors (grans fran 342-regeln).
