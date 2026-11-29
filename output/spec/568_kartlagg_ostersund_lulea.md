# 568 — Kartlaggning: vad kravs i koden for att lagga till Ostersund (2380) och Lulea (2580). Bara lasning, inga andringar, ingen deploy.

Max 2026-11-19 ca 18:45: efter deploy 565h ska StartKlart utokas med Ostersund och Lulea (eldstadsflodet). Max kartlagger kommunernas e-tjanster i inloggat lage (BankID) med Claude i kvall. Den har sessionen kartlagger KODSIDAN sa att implementationen (569) kan skrivas exakt. Inga kodandringar.

## AMU — kommunlistor och kommunkrav
- Hitta (fil:rad) alla stallen som listar eller beror pa pilotkommunerna: PILOTKOMMUNER (Python och JS), KOMMUNER/KOMMUN_KOD i static/js/kommuner.js, 422-texten 'StartKlart finns i piloten bara for ...', kommunkrav (startklart/rules/kommunkrav.py eller motsvarande), guidetexter per kommun (e-tjanstens steg, URL, falt), namnruta 'Kommun', mejltexter per kommun, kontrollplan per kommun, avgift/taxa per kommun, sammanstallning/zip-filnamn med kommunnamn. Redovisa i en tabell: fil:rad | vad | per-kommun-data som behovs for 2380/2580.
- Kontrollera att kommunkoderna 2380 Ostersund och 2580 Lulea finns i KOMMUNER/KOMMUN_KOD.

## AMV — kartdata och byggnadsdata
- Hur hamtas byggnadsdata och fastighetsindelning for en kommun (data/byggnad_<kod>, data/fi_<kod>, data/topo50_<kod>)? Vilket skript, vilken Lantmateri-tjanst/fil, kravs Max inloggning/bestallning (Geotorget) eller API-nyckel? Hur stor ar datan for 0160? Fungerar flodet for en kommun utan lokala filer (live-API-fallback)? Redovisa exakt vilka steg Max maste gora (klick, inte terminal) och vilka koen kan gora.
- Ortofoto/karta: fungerar Lantmateriets karta for Jamtland/Norrbotten i samma tjanst (SWEREF99 TM), eller kravs annat?

## AMW — tester och fixtures
- Vilka tester forutsatter exakt fem pilotkommuner (t.ex. test fran session 180: 'exakt fem alternativ')? Fil:rad. Dessa maste andras i 569 (Max beslut).
- Finns en riktig fastighet per pilotkommun i fixtures/e2e (t.ex. LAHALL 12:9 for Tabby)? Vad kravs for en testfastighet i 2380/2580?

## AMX — avslut
- Rapport output/korningar/568/rapport.md med tabellerna ovan + en lista 'Implementationssteg 569' (ordning, uppskattad storlek) + 'Max maste' (klick/BankID/bestallning). Ingen commit av kod. Sista raden 'SAMLAT: OK' eller 'SAMLAT: STOPP'.
