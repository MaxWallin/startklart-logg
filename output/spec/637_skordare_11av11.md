# 637 - Skordaren: 11 av 11 pilotkommuner + bilagerubriker per profil

Bakgrund: Max prio 1 i StartKlart OS (backlog, overst). 627b: kalibrering 9/11 (output/kartlaggning_621/rapport.md): 2580 Lulea valjer ett pressmeddelande (pressrum), 0163 Sollentuna blockerar via robots.txt pa hela domanen. Rubrik-/bilagetraff mot profilerna svag (0-3 av 4-7). Gren main, HEAD efter 636 docs (las git log -1). Ingen deploy, produktkoden rors inte. Kommunprofilerna laddas via startklart.kommuner.profil.las_profil (635b).

## BAF - 11 av 11
1. scripts/skordare_290: lagg 'press', 'pressrum', 'nyheter', 'pressmeddelande' i sokvagsfiltret (samma stalle som 'kungorelse'); krav att sidan innehaller bade eldstad/eldstader och anmalan inom samma stycke (narhet) for att vinna.
2. 0163: om robots.txt forbjuder hela domanen, prova kandidater pa andra vardar som kommunen anvander (t.ex. e-tjanst- eller blankettdoman ur WebSearch-kandidaterna); respektera robots for varje vard; hittas inget tillatet: rapportera 'robots' (inte fel URL).
3. Kalibrera alla 11 med citat (som 627b). Mal: 11/11 ratt eldstad_url eller korrekt 'robots'-markering. Redovisa per kommun: url, citat, ratt/fel.

## BAG - bilagerubriker
For varje pilotkommun: extrahera listan over handlingar kommunen kraver ur den hittade sidan (bilaga_rader) och jamfor mot las_profil(kod)['eldstad']['bilagor']['falt'] etiketter med HANDLING_ORD (situationsplan, planritning, fasadritning, prestandadeklaration, kontrollplan, konstruktionshandling, sektionsritning). Redovisa traff X av Y per kommun. Mal: minst 70 % totalt; under malet: redovisa varfor per kommun (t.ex. sidan listar inte handlingar).

## BAH - prova och avslut
pytest tests/test_skordare_621.py (utoka med tester for pressfiltret och robots-fallet i samma fil). HELA SVITEN KORS INTE. Commit 'Skordare 637: 11/11 + bilagerubriker', push. Rapport till output/korningar/637/rapport.md. Status OK bara om malen i BAF och BAG nas; annars Status AVVIKELSE med siffrorna. Sist: HEAD main, origin/main, git branch --show-current, raden SAMLAT. VPS ej kontrollerad.
