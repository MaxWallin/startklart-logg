# Kort granskning session 204

## COMMITS
732aa25 docs(session204): rokrorsdiameter ur DoP, provlista (ej inlast)

## FALLNA KOMMANDON
- 2026-10-19T15:06:40Z exit=2 grep -rn produktregister\\\|get_pool\\\|verifierad\\\|rokror_diameter_mm startklart/data/produktregister.py
- 2026-10-19T15:38:19Z exit=1 lsof -i :8000

## SVITEN
- 2026-10-19T15:29:58Z  2300 passed, 1 skipped, 54 warnings in 1227.08s (0:20:27)
- 2026-10-19T15:37:38Z  2300 passed, 1 skipped, 54 warnings in 1227.08s (0:20:27)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## IO — baslinje
Status: AVVIKELSE (baslinje föll pga session 203-artefakter; läs-only arbete kunde ändå köras).
## IP — läsning och provlista
Status: OK.
## IQ — avslut
Status: OK.

## FORSLAG
1. `inbox/dop/rokror_204.csv` kan konverteras till `scripts/skriv_rokror_204.py --apply --bekrafta 48` som skriver `specs.rokror_diameter_mm=150` + `kalla_falt.rokror_diameter_mm='anvisning'` för de 48 Contura-produkter där anvisningens källtext finns (varje rad kräver mänsklig verifiering innan `--apply`).
2. För Jøtul (72) + Schiedel (5) krävs en separat skördstrategi: Jøtul publicerar produktdatablad som JSON i produktsidorna (samma väg som `vikt_kg` hämtades i session 202) och Schiedel har installationsanvisning som PDF — ett `scripts/skorda_rokror_jotul_204b.py` kan skriva `inbox/dop/rokror_jotul_204b.csv`.
3. Stosens yttermått (150 mm) kan också föreslås som rokror-förval med lägre konfidens, så att 82 ytterligare Contura-rader kan markeras i Granska-admin innan `--apply`.
