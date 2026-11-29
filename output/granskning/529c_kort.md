# Kort granskning session 529c

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-11-14T10:38:39Z exit=1 python3 /Users/max/StartKlart/scripts/yttermatt_529.py --apply --bekrafta 2

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## ADZ — data
STOPP på steg 2 (apply blockerad av skriptet självt).
## AEA — avslut
Status: OK.

## FORSLAG
- Gör `scripts/yttermatt_529.py` session-oberoende: ta session-id (`529b`, `529c`, …) via argparse eller läs den session som har aktuell `DEPLOY_GODKAND`. Alternativt uppdatera `KO_DIR`/`OUT_DIR` till `529c` i en liten kod-commit (kräver nytt Max-godkännande — Max 2026-11-14).
- Efter en sådan kod-commit räcker det att köra om `--apply --bekrafta 2` i en ny deploy-data-session. Dry-run har redan visat att de 2 raderna är exakt desamma som i 529b — ingen risk för avdrift.
- `output/ko/529b/DEPLOY_GODKAND.anvand` är rätt: den ska inte återanvändas. Lösningen ligger i skriptet, inte i att återställa filen.
