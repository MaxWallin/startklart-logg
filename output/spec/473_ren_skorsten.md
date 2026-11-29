# Session 473 — Rattning efter 472: nar skorstensmodell valts ur registret i kundflodet visas ANDA manuella sektionen (Varumärke/Modell/Innerdiameter med etiketten 'UR REGISTRET', fyllda med andra varden an den valda modellen: 'Contura'/'150') och DoP-uppladdningen under las-raden — dubbelt och rorigt. Bilden togs dessutom inte via riktiga flodet. Dagtid pa main. Ingen deploy.

Granskning av Claude (output/e2e_472/steg2_invandig_dator.png, main a6cbde5): stegmataren visar steg 1 'Fastighet' aktiv fast steg 2-innehall syns; eldstadens modell tom; under 'Ur registret: innerdiameter 150 mm · T450/T600 · …' syns lanken 'Min modell finns inte i registret' OCH manuella falten (readonly-fyllda av skModChange, eldstad.js:3623-3634) OCH 'Prestandadeklaration skorsten (DoP)' med filval. Max princip: visa det vi har, kunden ska inte justera — och flodet ska inte vara rorigt (Max 11:00). Rattning inom godkand riktning.

Las om den har filen efter varje kontextsammanfattning. Rapportera under VE, VF, VG, exakt de och inga andra.

## Regler
- Som output/spec/472_visa_skorsten.md ## Regler (las den). Ingen fetch-mock av /api/eldstad/* eller /api/produkter/*; bara unpkg/OSM/kartbilder far mockas. Bilder via riktiga flodet fran steg 1 med Nasta-knapparna, aktivt steg kontrolleras innan bilden sparas, eldstad Contura i8 Cosi vald.
- Payload och e-tjanstfalt oforandrade (vardena som skModChange fyller i dag ska fortfarande skickas — bara inte visas).

## VE — baslinje
git switch main, git pull --ff-only, HEAD = origin/main (alla 40 tecken, a6cbde5 eller senare). Visa skModChange/skRensa/'Min modell finns inte'-logiken och vad som visas i kundflodet efter vald skorstensmodell for invandig. Varifran kom 'Contura'/'150' i 472:s bild (mock eller kod)? Har registret en DoP-PDF for skorstenen som bifogas automatiskt (som eldstadens)? Om ja: ar uppladdningen da onodig? Kommunkrav dop_skorsten per kommun (rules/kommunkrav.py). Skriv BASLINJE.
Nyckelord: BASLINJE.

## VF — rattning (KUNDFLODE=1)
1. Vald skorstensmodell ur registret: manuella sektionen doljs helt (falten fylls fortfarande dolt for payload, med den VALDA modellens varden). Synligt: Varumärke, Modell, las-raden 'Ur registret: …' och lanken 'Min modell finns inte i registret'. Lanken visar manuella sektionen (som i dag) och tommer las-raden.
2. DoP-uppladdningen for skorsten: doljs nar registret har DoP for vald modell som bifogas automatiskt; annars visas den som i dag. Andras inget i vilka bilagor som skickas: redovisa fore/efter for 0160 och 0188.
3. Ingen andring for befintlig skorsten eller i montorsflodet.
Nyckelord: rattning.

## VG — tester, bilder, avslut
Nytt tests/test_skorsten_ren_473.py (Playwright, riktiga API, mockat unpkg/OSM): efter vald registermodell syns inga manuella skorstensfalt och ingen 'UR REGISTRET'-etikett; de dolda falten har den valda modellens varden; 'Min modell finns inte' visar falten; DoP-falt enligt VF.2. Kor nya + test_visa_skorsten_472 + test_paket_a_466 + test_visa_hamtade_470 + test_frontend_sektioner + test_frontend_kontrakt + test_kundflode_falt + test_docs_storlek med lokal server (KUNDFLODE som i svit.sh): 0 failed, inga nya skipped. Inga befintliga tester andras.
Bilder via riktiga flodet -> output/e2e_473/: steg2_invandig_dator.png och _iphone.png (Contura i8 Cosi + Premodul eller annan registermodell, aktivt steg 'Uppgifter'). Oppna med Read och beskriv rokkanalsektionen ordagrant.
Commit med STATUS.md i SAMMA commit ('## Session 473 (2026-11-09) — Ren skorstenssektion efter registerval' overst, 'Senast uppdaterad: 2026-11-09 (session 473)', under 20000 byte). Push main. spegla_docs.py. Servern stoppad. granska.py --session 473 --bas <HEAD fran VE, alla 40 tecken> sist; rapporten aven till output/korningar/473/rapport.md. Skriv ordet granska.
Nyckelord: granska.
