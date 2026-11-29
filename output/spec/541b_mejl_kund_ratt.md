# Session 541b — Kundmejlet (541): rattning av text och riktig flodesbild. Pa main. Ingen deploy, inga riktiga mejl.

Underlag: output/korningar/541/rapport.md, output/e2e_541/mejl.txt, output/e2e_541/*.png. Rapportera under AFT, AFU, AFV, exakt de och inga andra. Las om den har filen efter varje kontextsammanfattning.

Granskning 541 (Claude 2026-11-15 08:40): koden godkand, men
(1) mejltexten har 'StartKlart, StartKlart' under FRAGOR? och 'Skickat av StartKlart pa uppdrag av StartKlart.' — dubblering, ser ut som ett fel for kunden;
(2) rapporten citerade inte mejlet ordagrant (raderna 'Fasadritning: saknas ...' och 'Ovriga filtyper: saknas ...' saknades);
(3) bilderna ar ihopklippta: steg 1 (Fastighet) aktivt samtidigt som kortet Genererade handlingar visas — inte via riktigt flode.

## Regler
- Standardreglerna i output/ARBETSSATT.md. ALDRIG 'cd' i Bash, aldrig git stash.
- INGA RIKTIGA MEJL: MEJL_TRANSPORT=mock.
- Tillatna andringar: startklart/routes/mejl.py (bara kundvagen /api/mejl/kund/*), startklart/mejl/byggare.py (bara om det kravs, och da utan att montorflodets mejl andras — befintliga mejltester ska vara grona utan andring), tests/test_mejl_kund_541.py, tests/test_mejl_kund_541_playwright.py. Inget annat. Faller ett annat befintligt test: STOPP.
- HELA SVITEN KORS INTE.

## AFT — mejltext
Krav output/ko/541/KLAR. git switch main, git pull --ff-only, HEAD = origin/main (40 tecken).
Kundvagens mejl (bara /api/mejl/kund/skicka): under FRAGOR? star 'StartKlart' en gang + info@startklart.ai. Sista raden 'Skickat via StartKlart.' (ingen 'pa uppdrag av'). Raden om integritet kvar. Raderna for saknade handlingar ('... saknas, kontakta din montor') ersatts i kundvagen med '... saknas — kontakta den som skickade handlingarna' (kundflodet har ingen montor-uppgift). Allt annat i texten oforandrat. Test i test_mejl_kund_541.py: ingen rad innehaller 'StartKlart, StartKlart' eller 'pa uppdrag av StartKlart'; montorflodets mejl (bygg_mejl med montor) oforandrat (jamfor mot befintliga tester).
Kor test_mejl_kund_541.py + alla befintliga mejltester fran 541-rapporten + test_cacheversion_519. 0 failed, inga nya skipped.
Skriv nya output/e2e_541b/mejl.txt (mock, med fasadritning saknad) och citera HELA texten ordagrant i rapporten.
Nyckelord: Skickat via StartKlart.

## AFU — riktig flodesbild
Lokal server med KUNDFLODE=1, MEJL_TRANSPORT=mock. Playwright iPhone (390x844): ga igenom flodet steg 1-5 pa riktigt (Lahall 12:9, Taby, en eldstad ur listan) tills steg 5 Handlingar ar aktivt och handlingarna ar genererade. Ingen DOM-manipulation, ingen injicering av resultat. Bilder output/e2e_541b/iphone_steg5.png (stegraden synlig med 5 aktivt + bada knapparna), iphone_formular.png, iphone_kvitto.png, dator_steg5.png. Lagg flodet som test i test_mejl_kund_541_playwright.py. Oppna bilderna och beskriv: vilket steg ar aktivt, knapparnas text, kvittot.
Commit + push main. STATUS.md: en rad under Session 541 '541b: kundmejlets text + riktig flodesbild', Senast uppdaterad oforandrad datum, under 20000 byte; test_docs_storlek.
Nyckelord: steg 5.

## AFV — avslut
spegla_docs.py. Servern stoppad. granska.py --session 541b --bas <HEAD fran AFT, 40 tecken> sist; rapporten aven till output/korningar/541b/rapport.md. Skriv ordet granska.
Nyckelord: granska.
