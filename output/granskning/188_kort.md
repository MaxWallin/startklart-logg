# Kort granskning session 188

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-10-18T16:39:39Z exit=2 python3 scripts/baslinje.py
- 2026-10-18T16:40:17Z exit=1 grep -nE specs\\\[\|specs\\.get\|dop_meta\|dop_nummer\|effekt_kw\|verkningsgrad\|vikt_kg\|rokror\|en_standard\|rokgas_te
- 2026-10-18T16:40:21Z exit=1 grep -rnE dop_meta\|effekt_kw\|verkningsgrad\|vikt_kg\|rokror_diameter\|rokgas_temp\|en_standard\|avstand_bak\|avstand_s
- 2026-10-18T16:40:28Z exit=1 grep -rnE specs\\.get\|specs\\\[ /Users/max/StartKlart/startklart/generators/
- 2026-10-18T16:40:36Z exit=1 grep -rnE specs\|dop_meta\|dop_nummer\|effekt_kw /Users/max/StartKlart/startklart/mejl/
- 2026-10-18T16:46:30Z exit=1 lsof -i :8000
- 2026-10-18T16:46:39Z exit=1 lsof -i :8000

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
(inga)

## FORSLAG
1. Lägg in de 4-5 måtten i steg 2 under modellvalet när vi är redo att röra UI — kort rad per mått med `enligt prestandadeklarationen` som liten gråtext under måttblocket, inte per rad.
2. Backfilla `avstand_bak_brannbart_cm` och `avstand_sida_brannbart_cm` ur DoP eller installationsanvisningen — fält som finns i koden men saknar data i registret.
3. Rensa koden i `startklart/routes/produkter.py:46-75` från spec-nycklar som aldrig får värden (`avstand_*`, `rokror_diameter_mm` kommer via `stos_ytterdiameter_mm`-vägen), så backend-posten speglar det registret faktiskt levererar.
