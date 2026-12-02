# Session 733 - Pilotkontroll efter deploy 730 + Lidingo: bygglov for ny skorsten som paverkar yttre utseende. Las-bar, inga andringar.

Las om den har filen efter varje kontextsammanfattning. Rapportera under BKY, BKZ, exakt de och inga andra.

## BKY - pilotkontroll
Kor pilotkontrollen (scripts/pilotklart.py, som 695/657; las tests/test_pilotklart.py och output/korningar/695/rapport.md for hur) for alla 11 pilotkommuner (0160, 0115, 0188, 0117, 0162, 0123, 0163, 0186, 2380, 2580, 2321) pa main 3d271af. Redovisa PASS/FAIL per kommun med orsak. 695 gav 7/11 (FAIL 0123/0163/0186/2380: etjanst_falt-block saknas i data/byggr/<kod>.json). Bedom for varje FAIL: verklig brist i det kunden far (kundguide/paket) eller bara att kontrollverktyget laser en annan kalla an 717 inforde (startklart/data/kommuner/<kod>.json etjanst_svar). Belagg med en lokal generering for kommunen (som output/korningar/729c/kor_lokalt.py) dar det behovs.
Nyckelord: PASS.

## BKZ - Lidingo 0186
Lidingo stad skriver pa lidingo.se/bygga-bo/bygglov/vad-vill-du-gora/ (Eldstad, installation eller andring) att en ny skorsten som paverkar byggnadens yttre utseende kraver BYGGLOV (inte bara anmalan). Las beslutsloggen 2026-11-30 21:10 (Claudes genomgang av Lidingo-sidorna) och output/spec/kartlaggning_0186_2026-11-30.md. Kartlagg vad StartKlart gor for 0186 nar skorstenen ar utanpaliggande (ny) respektive invandig ny med skorstensdel ovan tak: kommunprofil (startklart/data/kommuner/0186.json, data/byggr/0186.json), regler (startklart/rules/, data/regler/), vilket arendeslag/rubrik handlingspaketet och kundguiden anger, och vad formularet visar (static/js - bara las). Generera lokalt kundguide + paket for 0186 med utanpaliggande ny skorsten och med invandig ny skorsten och citera de rader som sager anmalan/bygglov. Jamfor med Lidingos text: stammer, avviker eller oklart. Foresla (inte genomfor) vad som behover andras om det avviker, och vilka fragor som maste till kommunen. Ingen webbatkomst kravs; finns kommunens text bara i beslutsloggen/kartlaggningen, citera darifran.
Nyckelord: Lidingo.

Inga andringar i koden, inga commits, ingen push. Egna hjalpskript och utdata under output/korningar/733/.
