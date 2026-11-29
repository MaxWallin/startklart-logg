# Kort granskning session 210

## COMMITS
68c8b4d data(session210): 48 rokrorsdiametrar inlasta i registret

## FALLNA KOMMANDON
- 2026-10-19T18:56:13Z exit=1 lsof -ti :8000

## SVITEN
- 2026-10-19T18:30:46Z  2306 passed, 1 skipped, 54 warnings in 1359.41s (0:22:39)

## TESTANDRINGAR
- Write tests/test_skriv_rokror_210.py (ny)
- Edit tests/test_skriv_rokror_210.py (ny)
  + ny: assert len(forslag) == 1
- Edit tests/test_skriv_rokror_210.py (ny)
  + ny: assert len(forslag) == 48
- Edit tests/test_skriv_rokror_210.py (ny)
  + ny: assert raised

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## IZ — baslinje och kontroll fore
Status: OK.
## JA — skript med torrkorning
Status: OK.
## JB — skrivning och kontroll
AVVIKELSE: forvantat `totalt antal produkter med rokror_diameter_mm = 48`, fick 62. De 14 extra ar skorsten/stos-produkter (3 Contura 130/150/200 + 11 Schiedel PERMETER SMOOTH och SMOOTH AIR), alla med `kalla=katalog`, satta i tidigare sessioner. Skriptets `WHERE ... AND (specs->>'rokror_diameter_mm') IS NULL` sakerstallde att inget av dem rordes. De 48 anvisning-raderna skrivna exakt enligt plan; stos_ytterdiameter_mm orord.
## JC — avslut
Status: OK.

## FORSLAG
1. De 14 skorsten/stos-produkter (Contura 130/150/200 + Schiedel PERMETER SMOOTH) som har `rokror_diameter_mm` i specs skiljer sig fran eldstadsregistret logiskt — en flagga `produkttyp=skorsten` eller egen schema-separering skulle gora framtida eldstad-SELECT (och spec-ratter som denna) enklare att formulera.
2. Nasta rokror-session bor hamta Jotul (72) och Schiedel-eldstader (5) via produktsidorna (Jotul JSON) + anvisningar (Schiedel PDF); `scripts/skriv_rokror_210.py` ar ett generellt monster for en csv-driven `--apply --bekrafta N` som kan ateranvandas.
3. `inbox/dop/rokror_204.csv` kan nu flyttas till `inbox/dop/arkiv_rokror_204.csv` for att framtida sessioner inte tror att det ar en ny osparad korning.
