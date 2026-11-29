# Kort granskning session 333

## COMMITS
bc7665d fix(session333): stavning yttervagg i steg 3

## FALLNA KOMMANDON
- 2026-10-30T14:51:40Z exit=1 lsof -i :8000
- 2026-10-30T14:51:45Z exit=1 lsof -nP -iTCP:8000 -sTCP:LISTEN

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_stavning_steg3_333.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BO — rättning
Status: OK
## BP — avslut
Status: OK

## FORSLAG
- Lägg till en pytest-kontroll som grep-ar `static/js/*.js` och `static/index.html` efter ett smalt mönster `(?<![\w\u00c0-\u017f])(yttervagg|yttervagg(en|ar|arna))(?![\w\u00c0-\u017f])` i stränglitteraler och faller om träff finns utanför variabel-/datanamn (nytta: fångar ASCII-stavfel vid granskning utan Playwright-start; risk: regex kan behöva finjusteras för att inte träffa `data-attributnamn`).
- `scripts/server.sh status` ger `stoppad`/`igang`; byt sista port-kontrollen i avslutet från `lsof -i :8000` (som ger exit 1 när porten är fri och räknas som "fallet kommando" i granska) till `bash scripts/server.sh status` som alltid exit 0 (nytta: färre falska "fallna" rader i granskningen; risk: minimal).
- `_ELD_SYNLIGA_KUNDTEXTER`-array i JS för att samla kundtexter som har både visningsform (med `\u00e4`) och ascii-form för tester, så framtida säkert kan grep-as (nytta: standardiserad sökyta; risk: dubbellagring kräver synk).
