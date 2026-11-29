# Kort granskning session 687

## COMMITS
f75f165 Ko 687: A-matt hogst 6,0 m valideras pa servern

## FALLNA KOMMANDON
- 2026-11-29T06:47:11Z exit=127 python -m pytest tests/test_amatt_grans_687.py -x --no-header -q

## SVITEN
- 2026-11-29T07:18:10Z  4508 passed, 10 skipped, 51 warnings in 1558.15s (0:25:58)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
- Write tests/test_amatt_grans_687.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BGC - kod
Status: OK
## BGD - tester
Status: OK
## BGE - svit och commit
Status: OK

## FORSLAG
- Klienten (`static/js/eldstad.js` ELD_AMATT_MAX_M och radnummer 1897-1909) tar UX-ansvaret fortfarande; serverkontrollen ar nu belt och hangslen mot manipulerade klienter. Overvag en liten regression-test som skickar en formad request utan klient-klampning direkt mot `/api/generate/eldstad` (ej med i spec; kan vanta).
- Felmeddelandet ar generiskt. Om fler platsregler for genomforing tillkommer kan en gemensam prefix ('A-m\u00e5ttet: ...') underlatta logg-filtrering.
