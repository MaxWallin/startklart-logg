# Kort granskning session 427

## COMMITS
12d20b3 427: test 186 fyller i befintlig-hojden 1,5 fore Handlingar-klicket (ingen produktkodandring)

## FALLNA KOMMANDON
- 2026-11-06T17:22:28Z exit=1 python3 -m pytest tests/test_handlingar_spinner_kundflode_186.py -v
- 2026-11-06T17:32:53Z exit=1 lsof -ti :8000

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## OL — baslinje och orsak
Status: OK
## OM — rättning
Status: OK
## ON — avslut
Status: OK

## FORSLAG
- Lägg en gemensam helper `_fyll_befintlig_hojd(p, varde='1,5')` i tests/_hjalp om fler kundflödestester mockar `#eldp4f.active`-genvägen — undviker att samma rad kopieras in i varje test (nytta: färre missade uppdateringar när spärren ändras; risk: liten överbyggnad, en rad räcker i dag).
- Granskningen skulle må bra av att även markera `.fulfill(=1` på rader utan annan trigger — `tests/test_handlingar_spinner_kundflode_186.py` dyker nu upp under "TESTER SOM ERSATTER NAGOT" trots att den bara mockar bakomliggande API:er i ett väldefinierat Playwright-test (nytta: färre falska varningar i granskningen; risk: regeln kan behöva finslipas).
- Spec 427b lämnade kvar en formell "Max Godkänns"-rad som förutsättning — överväg en liten mall-kontroll i `scripts/ko/bevakare.py` som avvisar prompter som väntar på ord i chatten snarare än på `KOR`-filen (nytta: slipper manuell översättning; risk: ny spec-regel som alla behöver känna till).
