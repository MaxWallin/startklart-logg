# Kort granskning session 706

## COMMITS
Gren: origin/natt/2026-11-30 (ur rapport.md)
082d0ff Skordare 706: andra pass for kommuner utan eldstadssida

## FALLNA KOMMANDON
- 2026-11-30T00:04:41Z exit=127 python -c import sys\; sys.path.insert\(0\, \"scripts/skordare_290\"\)\; import kor\; print\(hasattr\(kor\, \"las_eldsta

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BHX - grund
## BHY - andra_pass.py
## BHZ - korning, kalibrering och avslut

## FORSLAG
- 132 kommuner i 685 har eldstad_url=kalla_saknas. Pass2 i dag kraver
http-URL, sa dessa behandlas inte. En niva 3 kan prova startsida ->
bygglov -> "kaminer och eldstader" via sitemap_filter med ett bredare
ord-set (eldning, vedspis, kakelugn).
- 0 vinnare pa 4 kandidater antyder att den generiska sidans
underlankar for dessa kommuner inte innehaller eldstadsspecifik text
(rangordna hamtar hogst 6; hamtningstaket 15 kan slas i tid). Ett
prov-lage som skriver ut rangordnade kandidater per kod skulle hjalpa
felsokning.
- `andra_pass.py` skriver inget nar det inte finns vinnare; `kvar` kan
dar aldrig na 0 vid ominstart. Overvag en `andra/.gjort/<kod>` markor
som samla_706 ignorerar.
