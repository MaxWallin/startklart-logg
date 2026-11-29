# Drift — LAGE (dagsläge, högst en sida)
Senast: 2026-11-09 19:10, Claude (Drift 2026-11-09). Fasta regler: output/ARBETSSATT.md.

## Produktion
- Kod 80311b8 (deploy 454, 2026-11-08: 444-455 — invändig skorsten på rätt sida + A/B-pilar mot polygon, höjdreglage ny/befintlig 1,0 m, fasadtext uppe till höger, 'enligt branschstandard' + detaljruta med egen SVG-ritning, rivningens byggnadsarea ur vald byggnad + 'PBL 9 kap. 43/44/45 §', kontrollplan eldstad/rivning i kundguidens design, källrad, kolumner, bevakaren caffeinate + NNN[b-z]). VPS bd66412.
- main 8c1199b (456: bara tester + STATUS) — produktkoden = produktion; ingen deploy behövs för 456.
- 454:s svit hade 15 failed men deployade (spec saknade failed-regeln) -> 456 klassade alla som tester som låste godkända ändringar, uppdaterade, 144 passed. Hel svit körs vid nästa deploy.
- Webbläsar-e2e i produktion efter 454 inte körd (preflight föll).

## Kön
- 473 (ren skorstenssektion) startade 19:05, ogranskad. 468 och 471 aldrig KOR (ersätts av 474). 458 AVVISAD.
- I morgon: granska 473, skriv deployspec 474 (459-473) utifrån 471, fråga Max B-474.
- Nästa nummer: 474. Nästa beteckning: VH.

## StartKlart OS
- App: https://claude.ai/artifact/1pokJqvwVgMqXzxGvHGZ7H. Beslut B-1108-1..3, B-449-1..4, B-452 (deploy 454), B-456 besvarade 2026-11-08.

## Kända lägen
- Max veckogräns ca 80 % förbrukad 2026-11-08: bara nödvändiga sessioner, inga credits.
- Säkerhetsspärr 413 + regelspärr 434 aktiva; _sparrar/kanda_forekomster.json 81 + alt-textraden (453).

## Pilotkommuner
Täby 0160 LAHÄLL 12:9, Norrtälje 0188 MARUM 8:32, Vallentuna 0115 HACKSTA 1:14, Österåker 0117 MARGRETELUND 13:4, Danderyd 0162 MENJA :6 (inget block). Uven 3 används aldrig.

## Öppna punkter (detalj i output/natt/backlog.md)
1. Webbläsar-e2e i produktion efter 454 (fasadsteg, reglage, detaljruta) — preflight-URL till startklart.ai/health.
2. Rivning: tom area ger 'Kontakta kommunen' — tydligare text 'Välj byggnad på kartan eller ange byggnadsarea'; underrubrikens indrag (kräver Regeländring godkänd för _sparrar).
3. Servern: /api/generate/eldstad blockerar (async) — prio 2.
4. Omställningsplan (Max fråga 'från scratch'): pilot tidigt, molnet i stället för Macen, gemensam geometrimodell, lättare process.
