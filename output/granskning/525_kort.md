# Kort granskning session 525

## COMMITS
(inga)

## FALLNA KOMMANDON
(inga)

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## ADI — exempel med innervägg
Status: AVVIKELSE
## ADJ — avslut
Status: OK

## FORSLAG
- Spec säger "0,8 m" men generatorn renderar alltid etiketten `< 1 m` för
innerväggar (`INNERVAGG_PIL_LABEL`). Om Max vill ha utsatt decimalvärde
behöver generatorn ändras så att den visar faktiskt avstånd (eller så
behöver specen anpassas till nuvarande beteende).
- Kundflödet kan inte representera en innervägg > 1 m från eldstaden. Om
det behövs krävs nytt fält (t.ex. `innervagg_utanfor_sidor`) eller
kundanpassad uppladdning av egen planritning.
HEAD lokalt: 424ee8f9efab3d1b19e175d1b8569f82cbab321b
origin/main: 424ee8f9efab3d1b19e175d1b8569f82cbab321b
(VPS ej kontrollerad)
