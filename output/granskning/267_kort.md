# Kort granskning session 267

## COMMITS
f3f3444 feat(session267): val av byggnad som rutor med symbol och byggnadsarea i rivning + eldstad (punkt 9)

## FALLNA KOMMANDON
- 2026-10-24T19:58:49Z exit=120 python3 -c $'\nimport requests\nr=requests.post(\'http://localhost:8000/fastighet/search\',json={\'kommun_kod\':\'0162\'
- 2026-10-24T19:59:16Z exit=1 python3 -c $'\nimport geopandas as gpd\nimport os\n# Try to find 0162 fastighet file\nfor d in os.listdir(\'data\'):\n  
- 2026-10-24T20:42:49Z exit=1 python3 -m pytest tests/test_frontend_sektioner.py::test_cache_busting_js_har_version -q
- 2026-10-24T21:20:01Z exit=1 lsof -nP -iTCP:8000 -sTCP:LISTEN

## SVITEN
- 2026-10-24T20:42:44Z  5 skipped (hel svit)
- 2026-10-24T21:17:18Z  2624 passed, 5 skipped, 59 warnings in 1809.59s (0:30:09)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
- bash: rm -f /tmp/svit_267.log && nohup bash scripts/k.sh bash -c "python3 -m pytest tests/ -q > /tmp/svit_267.log 2>&1" > /dev

## STATUS PER BETECKNING
## SC — baslinje
## SD — val av byggnad
## SE — avslut

## FORSLAG
1. **Mobilfokus på byggval-rutorna när karta/canvas inte är synlig över fold.** Att scrolla direkt till `#rv-byggval` / `#eld-byggval` vid steg-ingång kan hjälpa iPhone-användare att inse att de ska välja byggnad innan de scrollar. Nytta: färre ”var ska jag klicka?”-stopp. Risk: liten; kräver bara en `scrollIntoView({block:'start'})` i resp. render-helper.
2. **Spara byggvalet på `eldData` + `rvData` (tex `_valdByggnadIdx`)** så statestate överlever ett tillbaka-fram-steg utan att rendern tappar aktiv markering. Nytta: färre regressions när nya steg läggs till i wizarden. Risk: liten; isolerad till `byggval.js` + två rader i respektive onSelect-callback.
3. **Automatiserat Playwright-test för byggval med mockad `fastighet/search`** (likt `tests/test_karta_byggnader_255.py`). Nytta: fångar framtida regressions där byggval-rutor slutar matcha karta eller där rubrikmappningen bryts. Risk: liten; följer existerande mönster.
