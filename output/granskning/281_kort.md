# Kort granskning session 281

## COMMITS
a9f5b4a docs(session281): contura invandigt rokrorsmatt, provlista (ej inlast)

## FALLNA KOMMANDON
- 2026-10-26T05:45:23Z exit=2 grep -rn rokrorsdiameter_mm\\\|rokrorsdiameter /Users/max/StartKlart/startklart/db/
- 2026-10-26T05:45:37Z exit=1 python3 scripts/session281_select.py
- 2026-10-26T06:10:57Z exit=1 lsof -iTCP:8000 -sTCP:LISTEN

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## UK — baslinje
Status: OK.
## UL — lasning och klassning
Status: OK.
## UM — avslut
Status: OK.

## FORSLAG
1. **Steg B som patch-skript** (`scripts/patch_rokror_281.py --torrkorning / --apply`): rensa `rokror_diameter_mm` + flagga pa de 48 Contura; dokumentera atgarden i `inbox/dop/rokror_281_cleared.csv`. Nytta: `kontrollera_integritet` ger 0 FEL utan att gissa invandigt matt. Risk: faltet blir tomt och kunden fragas direkt (session 273-beslutet galler). Kraver Max `--apply`.
2. **E-post till Contura**: `max@contura.eu` fragar om det finns en officiell lista over invandigt matt/rokror-ID per modell. Nytta: kalla fran tillverkaren, undvika gissning. Risk: svarstid okand. Lagg bevakning i `docs/ref/sources.md`.
3. **Fasadritning-fallet och rokror-fallet gar att forena** med ett generiskt "varde-saknas"-handtag i `kontrollera_integritet.py` (nyckel `kundfaltet=true` istallet for flagga `endast_ytterdiameter`). Nytta: en enhetlig modell for "falt kunden fyller sjalv". Risk: migration kravs for ca 50 produkter + anpassning i `kontroll_rokror_ej_ytterdiameter`.
