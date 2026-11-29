# 635b - Skillnadsprofiler pa riktigt: falt-arrayer som avvikelser per id

Bakgrund: 635 (output/korningar/635/rapport.md) slimmade bara 2-5 rader per kommun; falt-arrayerna ligger kvar hela (115-174 'avvikelser' per kommun), sa malet i plan 290 steg 2 (kommunfil = bara avvikelser mot _grund) ar INTE natt. Gren main, HEAD 1e23d79. Ingen deploy. Kundens utdata far inte andras: baslinje 571 och test_skillnadsprofiler_635 (merge == fore.json) ska vara grona.

## AZE - falt-merge per id
1. profil.py: kommunens 'falt' i varje sektion (t.ex. eldstad.bilagor.falt) tolkas som andringar mot _grund:s falt, matchade pa 'id': {id, ...andrade nycklar} = ersatt bara de nycklarna; {id, 'bort': true} = ta bort; nytt id = lagg till; '_ordning': [id, ...] valfritt om kommunens ordning skiljer sig. Ordningen i den sammanslagna listan ska bli exakt som i fore.json.
2. Skriv om de 11 kommunfilerna med detta format. Varje andrat eller tillagt falt far 'kalla' (url eller session) om det finns i dag; annars 'kalla': 'saknas' - hitta inte pa.
3. Flytta output/korningar/635/fore.json till tests/fixtures/skillnadsprofiler_fore_635.json och peka testet dit.

## AZF - prova
pytest: tests/test_skillnadsprofiler_635.py (merge == fixturen for alla 11) tests/test_grundprofil_620.py tests/test_kommunprofil_571.py tests/test_kommunprofil_2321_615.py tests/test_kommunprofil_2380_595.py tests/test_kommunprofil_2580_596.py tests/test_kommunprofil_2186.py (om den finns) tests/test_kundguide_j2.py tests/test_skydd_632.py tests/test_kh_kundflode_522.py tests/test_pilotklart.py. Alla som laser startklart/data/kommuner (grep -l 'data/kommuner\|las_profil' tests/) ska koras och redovisas. HELA SVITEN KORS INTE.

## AZG - avslut
Commits: profil.py + data, sedan test/fixture. Push. Rapport till output/korningar/635b/rapport.md: tabell kommun / rader fore 635 / efter / antal falt-andringar / antal 'saknas'-kallor. Mal: varje kommunfil under 40 rader eller redovisa varfor inte. Sist: HEAD main, origin/main, git branch --show-current, raden SAMLAT. VPS ej kontrollerad.
