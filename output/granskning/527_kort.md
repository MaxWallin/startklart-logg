# Kort granskning session 527

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-11-14T07:46:27Z exit=1 ls /Users/max/StartKlart/output/kartlaggning_527/
- 2026-11-14T07:46:42Z exit=1 ls /Users/max/StartKlart/data/produkter/

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## ADN - kartlaggning
Status: OK
## ADO - avslut
Status: OK

## FORSLAG
- Innan skrivning till Neon for NVI 3000/NVI 2000 Combi bor en spec skapas som beskriver 434-krav (kalla_falt + kontrollerad_av + status; detta ar dock produktdata, inte regler).
- Om Max vill borja fylla pa fler modeller, skicka installationsanvisning-PDF:er for Premodul 130/150/200 och Schiedel PERMETER SMOOTH till `output/dop/` sa kan en forlangd kartlaggning genomforas.
- Byt den direkta anvandningen av `_SKORSTEN_BREDD_M` pa rad 253-304, 1089-1248, 1365-1409 till hjalpfunktionen `_skorsten_bredd_matt_m(d)` for att konturen och mattsattningen alltid foljs at.
