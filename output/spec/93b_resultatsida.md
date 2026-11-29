# Session 93b — Ny sista sida enligt skiss, riktig webbläsarkörning

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna S1–S7, exakt de och inga andra. Skiss: output/mockups/sista_sidan.png (läs den med Read före S3).

## Regler
- Läs CLAUDE.md och STATUS.md först. Hitta filer med grep.
- HTML: UTF-8. Python: ren ASCII, enkla citattecken, inga kommentarer i try/except.
- All körning via bash scripts/k.sh. Rå utdata under varje beteckning.
- Högst 60 rader per Write eller Edit.
- Använd designsystemet i static/css/main.css. Inget nytt CSS-ramverk, inga externa resurser.
- Testadress är exakt info@startklart.ai. Inga riktiga mejl utom S5.
- Ingen deploy, inga kommandon på VPS.
- Kan en punkt inte göras: skriv EJ KÖRD med orsak. Hitta inte på utdata och byt inte ut punkten mot något annat.

## Läget efter session 92
- Meddelanderutan, mallen från servern och valideringen är byggda (routes/mejl.py, eldstad.js).
- Sidans struktur är inte ändrad: blocken 'Alternativ 1/2', 'Underlag för e-tjänsten' och den separata kundguide-sektionen finns kvar, och handlingarna listas en rad per fil med PNG och PDF var för sig.
- Den riktiga webbläsarkörningen blev inte gjord, eftersom Playwright MCP är spärrad för localhost.

## S1 — baslinje
bash scripts/k.sh --ny git status, git log --oneline -3, pytest-slutrad.

## S2 — kartläggning (ingen kodändring)
Redovisa fil:rad för var resultatsidans block byggs: varningar, banner, eld-doc-list, eld-etjanst-sec, eld-kundguide-sec, eld-mejl-sec, och var texten 'genereras ej av StartKlart' och 'Ej verifierat för privatperson' skapas.

## S3 — sidans struktur, i denna ordning
1. Banner 'Anmälan krävs' eller 'Bygglov krävs', med märket 'N handlingar klara'.
2. Varningar ('Observera') direkt under bannern i .warn-box, endast när det finns några. Hit flyttas även 'Ej verifierat för privatperson: ...'. Den upplysningen får inte försvinna.
3. Två kolumner från 1000 px bredd: till vänster kortet 'Skicka till kunden' (primärt, blå ram), till höger 'Genererade handlingar'. Under 1000 px staplas de, Skicka först.
4. Genererade handlingar: en rad per handling, aldrig en rad per fil. Grön bock, namn, undertext, PDF-knapp. PNG som liten sekundär länk där PNG finns. Handlingspaket och kundguide ingår i listan. Namnen kommer ur samma mappning som zip-filens filnamn. 'Ladda ner allt (zip)' som sekundär knapp längst ner, alltid synlig.
5. Längst ner: hopfälld sektion 'Sammanfattning av uppgifterna' (.extra) med fältvärdena som i dag ligger under 'Underlag för e-tjänsten', samt länk till underlaget som PDF. Därefter 'Tillbaka' och 'Ny ansökan'.

Ta bort helt ur sidan: blocken 'Alternativ 1' och 'Alternativ 2', rubriken 'Underlag för e-tjänsten' och den separata kundguide-sektionen.
När /api/mejl/status ger aktiv=false döljs Skicka-kortet och handlingarna tar hela bredden.
Fält med lage valfri och belagg_typ internt ger ingen varning och visas inte på sidan. Texten 'Marksektionsritning (fält 4) genereras ej av StartKlart' får inte visas för eldstad.
Uppdatera berörda tester, ta inte bara bort dem.

## S4 — kortet 'Skicka till kunden'
Uppifrån och ner: rubrik och en rad förklaring, fälten Kundens namn och Kundens e-post bredvid varandra, 'Meddelande till kunden' (förifylld, redigerbar), hjälptexten 'Du kan ändra texten. Stegen för e-tjänsten och listan över handlingar läggs till automatiskt.', en rad med Avsändare, Kopia till dig och Bilagor (antal och MB), knappen 'Skicka underlaget till kunden' och villkorstexten.
Bekräftelsepanelen visar mottagare, avsändare, meddelandet, fillistan och eventuella varningar (till exempel en saknad handling som kommunen kräver).

## S5 — riktig webbläsarkörning lokalt
- Använd ett Playwright-skript i Python (sync_playwright) eller pytest-playwright, som i session 91. Använd inte Playwright MCP.
- Lokal server startad med MEJL_AKTIV=1. Hela wizarden för LAHÄLL 12:9 med modell Contura i8, kund 'Test Kund' info@startklart.ai, montörens e-post info@startklart.ai, firma 'Testfirma'.
- Lägg till raden 'Testrad 93' sist i meddelandet. Skicka EN gång.
- Spara i output/e2e_93b/: resultatsida.png (hela sidan, bredd 1600 px), resultatsida_smal.png (bredd 390 px), bekraftelse.png, kvitto.png, mejl.txt (text/plain-delen som skickades) och mejl.html.
- Redovisa ls -la output/e2e_93b/ och kvittotexten. Saknas någon fil: STOPP.

## S6 — hela sviten
Var och en med egen utdata: pytest-slutrad, hela Playwright-sviten, python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py.

## S7 — commits
Kod + push. Därefter CLAUDE.md och STATUS.md med commit 'docs: uppdatera CLAUDE.md och STATUS.md' + push. Ingen deploy.
