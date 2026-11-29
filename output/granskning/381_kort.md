# Kort granskning session 381

## COMMITS
5d78f10 docs: uppdatera CLAUDE.md och STATUS.md

## FALLNA KOMMANDON
- 2026-11-03T20:24:29Z exit=2 python3 scripts/baslinje.py 259b753 --deploy-fran 27c7322 --kand-diff migrations/ requirements.txt .dockerignore docker-
- 2026-11-03T20:50:35Z exit=1 python3 -m scripts.chrome_preflight

## SVITEN
- 2026-11-03T20:47:01Z  3090 passed, 9 skipped, 51 warnings in 1286.45s (0:21:26)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## HT — forkontroll
Status: OK
## HU — deploy
Status: OK
## HV — kontroll efter deploy
Status: AVVIKELSE (punkt 4); punkt 1-3 OK.
## HW — dokumenten
Status: OK
## HX — avslut
Status: OK

## FORSLAG
- `scripts/baslinje.py` saknar positionellt HEAD-argument i tidigare specer och accepterar bara `--head` — flera fallna kommandon i granskningen beror på detta. Antingen lägg till ett positionsargument (back-compat) eller uppdatera speclistan som fortfarande använder `python3 scripts/baslinje.py <sha>`.
- Chrome preflight (`scripts/chrome_preflight`) föll mot `https://example.com/` med TimeoutError på alla tre varianter — e2e-delen av HV blev därför AVVIKELSE. Kan `chrome_preflight` fallback till en annan URL (eller lokal statisk sida) så e2e-kontrollen inte blockeras av sporadiska nätverksproblem mot example.com?
- `logs/server.pid` är untracked och visas i `git status`; fundera på om filen ska ligga i `.gitignore` (logs/*.log finns redan där).
