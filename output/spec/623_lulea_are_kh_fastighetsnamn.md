# 623 - Luleå/Åre: konstruktionshandling i profilen + fastighetsnamn från Lantmäteriet

Max 2026-11-24: prio 1 i dag (Luleå/Åre-rättningar). Gren main. Ingen deploy (deploy fragas separat).

## AWL - konstruktionshandling i profilen
Fynd 2026-11-23: 2580 och 2321 mappar inte dokumentet 'konstruktionshandling' i bilagor.falt, sa en tung eldstad / utanpaliggande skorsten far ingen plats for konstruktionshandlingen (routes/eldstad.py ca 1195-1206, 1399).
1. startklart/data/kommuner/2580.json: lagg 'konstruktionshandling' i falt id 'ovriga' (dokument-listan, nu tom). Inget annat andras.
2. startklart/data/kommuner/2321.json: lagg ett nytt falt sist: dokument ['konstruktionshandling'], etikett 'Konstruktionshandling', id 'konstruktionshandling', lage 'valfri', skalor null. Inget annat andras.
3. Kontrollera Åre dop_skorsten: niva ska vara 'kravs' (ar det redan, andra inget; redovisa). Kontrollera att DoP for rokror verkligen kommer med i Åre-paketet och markeras obligatorisk i kundguiden/formularet; redovisa var. Gor den inte det: rätta i koden sa att niva 'kravs' styr, minsta andring.
4. Bevis: generera lokalt (KUNDFLODE=1 och montorflode) ett paket for 2580 ERSNÄS 18:22 och 2321 LIEN 3:18 med tung eldstad (vikt over gransen) och bifogad konstruktionshandling: konstruktionshandling.pdf ska finnas i zip/bilagor och under ratt rubrik. Utan bifogad: varningen 'Konstruktionshandling saknas' ska visas.

## AWM - fastighetsnamn ur Lantmateriet
Fynd 615d: routes/eldstad.py:895 och :1462 bygger beteckningen ur sokandens inmatning (trakt) - 'LAHALL' blir 'Lahall' i handlingarna i stallet for 'Lahäll'.
1. Las vad _hamta_fastighet_c / lm.find_fastighet_by_beteckning returnerar (nycklar for trakt/beteckning). Anvand Lantmateriets trakt (med å/ä/ö) for _fastighet (rad 895) och _fastighet_versaler (rad 1462); fall tillbaka pa inmatningen om nyckeln saknas.
2. Kontrollera ovriga stallen dar trakt ur inmatningen hamnar i PDF/mejl/kundguide (grep _full_beteckning(trakt) och rapportera; rätta samma satt om det ar handlingstext).
3. Bevis: generera LAHALL 12:9 (inmatat 'LAHALL', 'lahall') - PDF-texten i alla handlingar ska innehalla 'Lahäll 12:9'/'LAHÄLL 12:9', aldrig 'Lahall'.
4. Ny testfil tests/test_fastighetsnamn_lm_623.py (mockad LM, inget natverk).

## AWN - prova
pytest: tests/test_fastighetsnamn_lm_623.py, tests/test_grundprofil_620.py, alla testfiler som innehaller '2580' eller '2321' eller 'konstruktionshandling' eller '_full_beteckning' (grep -l i tests/), samt tests/test_frontend_kontrakt*.py. Playwright-tester som kraver KUNDFLODE kors i samma lage som svit.sh fas B. Redovisa X passed / Y failed per fil. HELA SVITEN KORS INTE.

## AWO - avslut
Commit per del (AWL, AWM) pa main, push. Rapport enligt CLAUDE.md till output/korningar/623/rapport.md med bilder: lista PNG-sokvagar for sidan 1 av Åre- och Luleå-paketets bilageforteckning och Lahäll-situationsplanens namnruta. Sist: HEAD main, origin/main, git branch --show-current, raden SAMLAT. VPS ej kontrollerad.
