# Session 153 — Regression i hela sviten efter session 151: test_a7_0115_hacksta_wizard_http200_och_nedladdninglankar faller i hela sviten men passerar ensamt. Rättning inom Claudes gräns. Körs via kön. Ingen deploy.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna AS1–AS5, exakt de och inga andra.

## Bakgrund (granskning av 151 i chatten)
Session 150: hela sviten 2128 passed, 1 skipped (inget fel). Session 151: tre körningar av hela sviten i rad gav 'FAILED tests/test_frontend_eldstad_behavior.py::test_a7_0115_hacksta_wizard_http200_och_nedladdninglankar' (08:50Z, 09:04Z, 09:14Z), testet passerar ensamt och filen passerar ensam. Ett fel som kommer varje gång i hela sviten är ingen slump: troligen läcker något tillstånd (miljövariabel som KUNDFLODE, monkeypatch, serverns läge, en fil eller cookie) från en ny eller ändrad testfil i 151 (t.ex. tests/test_kundflode_installator.py) till testet. 'Flakigt' är ingen orsak. pytest-rerunfailures eller omkörning får inte användas.

## Regler
- Läs CLAUDE.md, STATUS.md och docs/ref/tester.md först. All körning via bash scripts/k.sh.
- Rätta orsaken i den kod eller testfil som läcker tillståndet (t.ex. återställ miljön i en fixture). test_a7 och övriga befintliga tester ändras inte. Ingen ändring av produktbeteende i KUNDFLODE=0 eller KUNDFLODE=1.
- Python: ren ASCII, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write eller Edit.
- Inga riktiga mejl, ingen deploy, ingenting mot produktion, mot Neon bara SELECT. Delvis gjort = AVVIKELSE. Status OK bara när det prövats, exakt 'Status: OK'. Commit och push utan fråga, avsluta utan frågor.

## AS1 — baslinje
Baslinje enligt CLAUDE.md. git status, git log --oneline -3.

## AS2 — återskapa
Servern i standardmiljö. Kör hela sviten och visa felet med hela felmeddelandet (pytest -x --tb=long för det fallande testet, sista 60 raderna). Visa vad testet väntade sig och vad det fick.

## AS3 — hitta orsaken
Halvera: kör test_a7 tillsammans med en delmängd av testfilerna som körs före den (pytest -p no:randomly om tillgängligt, annars filordning) tills den minsta kombination som ger felet är hittad. Visa kommandona och resultaten. Förklara mekanismen (vilket tillstånd, var det sätts, varför det inte återställs) med fil:rad.

## AS4 — rätta
Rätta orsaken enligt Regler. Visa diff. Kör den minsta kombinationen från AS3 (ska passera) och därefter hela sviten två gånger i rad (båda: inget fel, högst 1 skipped, tiden syns).

## AS5 — dokument och avslut
grep -c efter 'ANVAND INTE PRODUKTIONS-DB UNDER TESTER' i logs/k.log. Stoppa servern. STATUS.md (session 153 överst) och docs/ref/tester.md (orsaken i en mening). Commit 1 'fix(session153): tillstand som lackte till test_a7 i hela sviten', commit 2 'docs: uppdatera CLAUDE.md och STATUS.md', push. python3 scripts/spegla_docs.py, bash scripts/server.sh status (stoppad). Sist: python3 scripts/granska.py --session 153 --bas <HEAD före sessionen>. Skriv därefter rapporten, med ett avsnitt Förslag.
