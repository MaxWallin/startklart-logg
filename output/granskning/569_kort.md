# Kort granskning session 569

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
## ANK — Gren
Status: OK
## ANL — Kommunlistor och kommunkrav
Status: OK
## ANM — Kartdata och byggnadsdata
Status: OK
## ANN — Tester och fixtures
Status: OK
## ANO — Avslut

## FORSLAG
- Flytta expansion till en profilmodell (data/kommuner/<kod>.json) i stallet for att bygga fem nya hardkodade dicts i `startklart/rules/kommunkrav.py`. Steg 1 enligt 'Implementationssteg' ovan — ingen beteendeandring, bara refaktorering med spartester. Detta gor steg 2-4 (en kommun per commit) trivialt.
- Byt `PILOTKOMMUNER_TEXT` till dynamiskt genererad strang ur `PILOTKOMMUNER` + `KOMMUNNAMN` sa att testen `test_pilotkommuner_180.py:15-16` inte laggar sanning. Da behover testerna inte uppdatera text, bara listan.
- 2580 Lulea har annan e-tjanstplattform (Open ePlatform, 8 steg) och annan inloggning (Norrbottens e-namnd via login.grandid.com). Playwright-origins ar redan patchat for login.grandid.com (session 47, memory). Dispatcher-grenen i `startklart/etjanst/byggr.py` kan generaliseras genom profilmodellen, sa att varje plattformstyp blir en profil, inte en Python-funktion.
- Lagg till Lulea-testfastighet till `config/testfastigheter.csv` sa snart Max valt — annars kommer e2e-test for 2580 blockera 570.
- Byggnadstyp 2380 saknar 'tvabostadshus' i e-tjansten men har 'Enbostadshus/Flerbostadshus/Fritidshus/Rad/kedjehus/Annan byggnad'. 0123 saknar bade 'tvabostadshus' och 'fritidshus'. Mappningen vart-dessa-ska-landa i e-tjansten maste ske per profil; `_BYGGNADSTYP_WL` i `startklart/routes/eldstad.py:423-426` tacker inkommande varden men inte utgaende text.
SAMLAT: OK
