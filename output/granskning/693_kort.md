# Kort granskning session 693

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
## BGS - nulage
Status: OK
## BGT - forslag
Status: OK

## FORSLAG
1. Nasta session: bygg `scripts/bygg_niva_279.py` som skriver 279 minimala kommunprofiler (data, inte kod). Start i las-bar lage; verifiera mot `tests/test_pilotkommuner_180.py`-forvantningar.
2. Bestam text for VARNING_NIVA_0 / VARNING_NIVA_1 innan frontend-session, sa text och funktion kan goras i samma deploy.
3. Overvag separat flaggsyntetisering i 685-kriteriet: 4 pilotkommuner missar 685-kriteriet (0160 har bara 2 ord i skord). Kan vara 685-rapportens ordmatchning som inte fangar formuleringarna "Produktblad/specifikation" (Taby) eller att Ostersund saknar eldstadsspecifik sida. Flagga som "verifierad genom pilotgranskning i stallet for skord".
4. Lat `tests/test_pilotkontroll_657.py:17` (`>= 11`) bli `>= 290` nar profilerna finns - testet triggar inte idag men behovs som regress-rail.
