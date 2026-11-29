# Kort granskning session 464

## COMMITS
3c9cd0e docs: kartlaggning invandig rokkanal (session 464)

## FALLNA KOMMANDON
- 2026-11-09T11:21:56Z exit=1 ls /Users/max/StartKlart/data/byggr/
- 2026-11-09T11:22:09Z exit=2 grep -rn TABY\\\|Taby\\\|t\\u00e4by\\\|0160 /Users/max/StartKlart/config/ /Users/max/StartKlart/startklart/mejl/kommunkr
- 2026-11-09T11:23:56Z exit=1 ls /Users/max/StartKlart/startklart/produkter/
- 2026-11-09T11:42:10Z exit=127 python -m pytest tests/test_docs_storlek.py -q
- 2026-11-09T11:42:19Z exit=1 git add STATUS.md docs/status_arkiv.md output/spec/464_kartlaggning_resultat.md output/e2e_464/

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## TT — baslinje
Status: OK. Nyckelord: BASLINJE.
## TU — genomgang steg for steg
Status: OK. Nyckelord: tabell.
## TV — forslag, avslut
Status: OK. Nyckelord: granska.

## FORSLAG
- Lagg till `http://127.0.0.1:8000` samt `https://unpkg.com` (Leaflet CDN) i `config/playwright_mcp.json` `allowedOrigins` — kartflodet gar inte att e2e-testa via Playwright MCP utan dem. Sparfall pga kartklickens roll for placeringen av eldstad och fasadritning.
- Forslag 1 (dolj oanvanda skorstensfalt) har mycket lag risk och hog pedagogisk vinst; rimlig forsta reduktion for en kommande session.
