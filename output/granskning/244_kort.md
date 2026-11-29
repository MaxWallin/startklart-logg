# Kort granskning session 244

## COMMITS
65195fc feat(session244): kundguide for rivningsflodet + startsidekortet

## FALLNA KOMMANDON
- 2026-10-22T05:53:13Z exit=2 python3 scripts/baslinje.py
- 2026-10-22T06:03:22Z exit=1 python3 -m pytest tests/test_kundguide_rivning_244.py -q
- 2026-10-22T06:10:20Z exit=1 which sips pdftoppm gs

## SVITEN
- 2026-10-22T06:45:37Z  2531 passed, 1 skipped, 59 warnings in 1930.50s (0:32:10)
- 2026-10-22T06:52:03Z  2531 passed, 1 skipped, 59 warnings in 1930.50s (0:32:10)

## TESTANDRINGAR
- Write tests/test_kundguide_rivning_244.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## OQ — baslinje och kartlaggning
## OR — kundguide och startsidekort
## OS — avslut

## FORSLAG
1. **Dumpa `ovriga_typeOfBuilding` + `attachments_page` for 0115, 0117 och 0162** med Max BankID — later guiden citera formularets exakta alternativtexter och gor det mojligt att lista byggnadstyper per kommun i steg 3. Nytta: fullstandig guide for alla fem pilotkommuner; mojlig ombudsmodell efter piloten. Risk: engangsarbete + inlogg per kommun.
2. **Lagg till pilotrutan (`#rv-pilot-info`) i rivningsflodet** (forslag 1 i 224) — syns pa alla sidor i eldstadsflodet men saknas i rivningens wizard. Nytta: samma kundkontrakt genom hela resan. Risk: ingen.
3. **Spinner pa `Generera handlingar` i rivning** (forslag 3 i 224) — `btn-gen` saknar `wiz-spinner`-bytet som eldstadens har sedan session 187. Nytta: ingen stillestandskansla nar generering tar >5 s. Risk: minimal.
HEAD lokalt: `65195fcc1c94bcab9f083bdd216d190a08c7ebca`
origin/main: `65195fcc1c94bcab9f083bdd216d190a08c7ebca`
VPS: ej kontrollerad.
