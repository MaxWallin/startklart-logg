# Kort granskning session 490c

## COMMITS
150a86c 490c: Permeter 25 Bet.1-4/6/7 till kandidat (6 rader)

## FALLNA KOMMANDON
- 2026-11-11T09:24:21Z exit=1 ls scripts/skriv_rokror_392.py scripts/satt_kandidat_490c.py
- 2026-11-11T09:29:09Z exit=1 python3 scripts/kontrollera_integritet.py
- 2026-11-11T09:34:05Z exit=1 ls scripts/spegla_docs.py scripts/granska.py

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_satt_kandidat_490c.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## XV — baslinje, skript, torrkorning
Status: OK.
## XW — skrivning och kontroll
Status: OK.
## XX — avslut
Status: OK.

## FORSLAG
- `kontrollera_integritet.py` saknar en explicit regel som lyfter `NVI 3000 T450` + `Combi` ur FEL-kategorin om NVI:s DoP uttryckligen inte anger innerdiameter (samma logik som Permeter 25). I dag loses detta genom att satta `kandidat`; overvag en jsonb-flagga `dop_saknar_innerdiameter: true` som `kontrollera_integritet.py` respekterar medan statusen fortfarande ar `verifierad`. Skulle minska antalet medvetna `kandidat`-rader i produktregistret.
- `omvardera_status.py` tycker fortfarande att 6 SMOOTH AIR borde vara verifierad; samma underliggande problem som 490b beskrev (heuristiken respekterar inte `kandidat` nar ingen DoP-rad finns i dokument-tabellen).
