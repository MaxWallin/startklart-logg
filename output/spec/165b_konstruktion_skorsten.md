# Session 165 — Konstruktionshandling och skorsten i fasadritningen (del B)

Beslut av Max 2026-10-16 20:49 (klickfrågor Godkänns). Körs efter 164 på main. Ingen deploy.

Läs först: CLAUDE.md, STATUS.md, output/korningar/164/rapport.md. Filer hittas med grep, inte hårdkodade sökvägar.

## CI — Baslinje och kartläggning
- Kör hela sviten med bash scripts/k.sh och notera antal passed/skipped. Skriv ordet BASLINJE i rapporten.
- Kartlägg ALLA ställen som avgör om konstruktionshandling krävs eller nämns: grep -rn -i 'konstruktionshandling\|tung_eldstad\|TUNG_ELDSTAD\|400' i startklart/, src/, static/, tests/, scripts/. Gäller frontend (eldUpdateKonstruktionshandling, #eld-banner-konstruktion, #eld-kh-hint), backend (saknade_handlingar, upload.py, validering), resultatsida, mejl, kundguide och produktregistret (hur tung_eldstad räknas när vikt saknas). Skriv listan i rapporten.

## CJ — Ny regel för konstruktionshandling (Justering 4)
Ny regel, överallt (frontend, backend, resultatsida, mejl, guide):
- Konstruktionshandling krävs när rökkanalen är utanpåliggande skorsten.
- Konstruktionshandling krävs när eldstadens vikt är KÄND och över 400 kg.
- Saknas vikten (okänd i registret och inte ifylld) krävs den INTE. Skäl från Max: extremt få eldstäder väger mer än 400 kg.
Följdändringar:
- Banner #eld-banner-konstruktion: 'Konstruktionshandling tillkommer — eldstadens vikt är över 400 kg.' när vikten är känd och över 400 kg, och 'Konstruktionshandling tillkommer — utanpåliggande skorsten.' vid utanpåliggande. Texten 'eller okänd' tas bort.
- Hint #eld-kh-hint: 'Krävs vid utanpåliggande skorsten eller när eldstaden väger mer än 400 kg.' (oförändrad mening, ändra bara om den säger något om okänd vikt).
- _viktBlurrad (tomt viktfält efter blur) ska inte längre ge krav.
- Om tung_eldstad i registret/API sätts sant när vikt saknas: rätta beräkningen så att den bara är sann vid känd vikt > 400. Ingen data i Neon ändras (bara SELECT); ändras en vy eller funktion i koden, beskriv det.
- Resultatsida, mejl och guide visar samma filer ur samma funktioner (saknade_handlingar, upload.py) som förut.
- Undantag från regeln om tester, beslutat av Max 2026-10-16 21:00: befintliga tester som förväntar krav på konstruktionshandling vid OKÄND vikt får ändras till den nya regeln, men bara den förväntan och inget annat i testet. Lista varje sådant test (fil, testnamn, gammal och ny förväntan) i rapporten under rubriken Ändrade tester. Alla andra tester får inte ändras. Nya tester läggs till för de tre fallen ovan.
Nyckelord: konstruktionshandling.

## CK — Skorstenen går igenom taket (Justering 7)
Fel: i vyerna där taket lutar (gavelvyn vid sadeltak och valmat, pulpettakets lutande vy) ritas skorstenen som en rektangel vars nederkant ligger på takytans höjd i skorstenens mittpunkt. Ena hörnet hamnar då under taklinjen och rektangeln ser ut att gå igenom taket.
Rätt: skorstenen ska se ut att stå PÅ taket, som på en riktig fasadritning:
- Skorstenens två sidolinjer slutar exakt där de möter taklinjen, var och en på takytans höjd vid sin egen x-position (vänster kant och höger kant var för sig, med takyta_hojd eller motsvarande).
- Ingen skorstenslinje ritas under taklinjen. Ingen vågrät bottenlinje.
- Taklinjen ritas inte genom skorstenen (skorstenen ligger framför taket: fyll skorstenen vitt med högre zorder än taklinjen, eller klipp taklinjen).
- Står skorstenen precis vid nocken ska båda sidorna möta respektive takfall rätt (knäck i nocken).
- Vyer med vågrät takyta i skorstenens läge (långsidevyn, platt tak) får samma resultat som i dag.
- Utanpåliggande skorsten (från marken) ritas som i dag.
- Måttsättningen (skorstenens höjd över nock) ändras inte.
Ändringen görs i startklart/generators/fasadritning.py (och fasad_geometri.py vid behov). kundguide_layout.py ändras inte.

## CL — Bevis
Rita fasadritningen för Täby LAHÄLL 12:9 med samma kod som produktionen använder (genom API-anropet för förhandsvisning eller generering mot lokal server, KUNDFLODE=1), inga påhittade mått utöver standardvärdena i fasadsteget. Spara som PNG i output/e2e_165/:
- sadeltak_mitt.png (skorsten mitt på takfallet), sadeltak_nock.png (skorsten vid nocken, flytta placeringen på planritningen nära nocklinjen), valmat.png, pulpettak.png, platt.png, utanpa.png.
- Spara dessutom en 4x förstorad utsnittsbild runt skorstenen i gavelvyn för sadeltak_mitt och sadeltak_nock (sadeltak_mitt_zoom.png, sadeltak_nock_zoom.png).
- Konstruktionshandling: kör flödet tre gånger (produkt med vikt under 400 kg, produkt utan vikt, utanpåliggande skorsten) och spara om bannern syns och vilken text den har till kh_fall.txt, samt zip-medlemmarna/saknade handlingar per fall.
Nyckelord: KUNDFLODE.

## CM — Svit och avslut
- Hela sviten igen. Inga nya fel.
- Commit 1 (kod) och push, sedan commit 2 'docs: uppdatera CLAUDE.md och STATUS.md' och push. STATUS.md: 165 inte deployad, ny regel för konstruktionshandling.
- Kopiera STATUS.md och CLAUDE.md till output/docs/.
- Kör granska.py sist av alla kommandon, skriv rapporten efter. Skriv ordet granska i avsnittet.
