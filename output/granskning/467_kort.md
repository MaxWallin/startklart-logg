# Kort granskning session 467

## COMMITS
8b44ba5 docs: utredning LM och tilluft (session 467)

## FALLNA KOMMANDON
- 2026-11-09T13:27:58Z exit=1 python3 -c $'\nimport geopandas as gpd\nimport fiona\n\nkommuner = {\'0115\': \'Vallentuna\', \'0117\': \'Osterakersdrup
- 2026-11-09T13:37:40Z exit=127 python -m pytest tests/test_docs_storlek.py -q

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## UH — (B) Lantmateriet (BASLINJE)
Status: OK.
## UI — (C) tilluft grannhus (tilluft)
Status: OK.
## UJ — resultat, avslut (granska)
Status: OK.

## FORSLAG
- Nar Max bestammer sig for C1: lagg `data/regler/tilluft_grannhus.json` med `kalla.{dokument,citat,utgivare}` (t.ex. BBR 6:741 nar den gar att hamta), `kontrollerad_av=Max`, `status=facit`. Tills kallan finns kan den ligga som `status=utkast` + post i `_sparrar/undantag.json`.
- For B1 (byggnadstyp): valj byggnaden med `huvudbyggnad='Ja'` (eller storst area om flera) som skar fastigheten. Mappa `andamal1`-vardena till kundflodets befintliga vardelista (`Bostad;Smahus friliggande` -> enbostadshus, `Komplementbyggnad` -> komplement, ovrig -> annan).
- BBR + BFS 2024:7/8 blockerade av Blazor SPA. Forslag: manuell nedladdning av PDF-versionerna fran Boverket och laggning i `docs/regler/kallor/` med metadata-raden kompletterad.
