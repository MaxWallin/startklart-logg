# Session 93g — Mejlets bilagelista och länk ur samma källa som guiden

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna X1–X8, exakt de och inga andra, med just det innehåll som står under varje beteckning här.

## Regler
- Läs CLAUDE.md och STATUS.md först. Hitta filer med grep.
- Python: ren ASCII i källkoden, med unicode-escapes för å, ä, ö. Enkla citattecken, inga kommentarer i try/except. HTML-filer: UTF-8.
- All körning via bash scripts/k.sh. Rå utdata under varje beteckning.
- Högst 60 rader per Write eller Edit.
- Allt kommunspecifikt kommer ur data/byggr/{kod}.json. Inga literala kommunnamn i kod.
- Inga riktiga mejl. Ingen deploy, inga kommandon på VPS. Mot Neon endast SELECT.
- Kan en punkt inte göras: skriv EJ KÖRD med orsak. Hitta inte på utdata och byt inte ut punkten mot något annat.

## Läget efter session 93f (kontrollerat i output/e2e_93f/)
Bra: rätt utgåva av prestandadeklarationen (sha256 bfacc2c5...), flygbilden finns, etiketten ELDSTAD syns, alla åtta steg i mejlet, montörens namn och telefon, ingen kod som text i HTML, Playwright kördes.
Kvar:
1. Mejlets bilagelista kommer inte ur samma tabell som guiden.
   Guiden: Situationsplan -> 1_Situationsplan.pdf, Planritning -> 2_Planritning.pdf, Fasadritning -> Saknas, Övriga filtyper -> 3_Prestandadeklaration_eldstad.pdf och 4_Kontrollplan.pdf.
   Mejlet: 'Planritning i skala 1:100', 'Fasadritning i skala 1:100', 'Övriga bilagor', och dessutom 'Marksektionsritning: saknas, kontakta din montör'. Marksektionsritning krävs inte för eldstad och ska inte nämnas för kunden.
2. Mejlets länk går till https://service.taby.se/TAB-BYGG-PBL (e-tjänsten). Guidens QR-kod går till https://www.taby.se/bygga-bo-och-miljo/bygga-riva-och-forandra/behover-jag-bygglov/eldstad-kamin-och-skorsten. Guidens knapp 'Öppna e-tjänsten' går inte att klicka på: PDF-filen saknar länk.
3. Resultatsidan visar 'i8 · EN 16510'. Den ska visa 'Contura i8 · EN 16510 · 2025-10-15'.
4. Testerna i 93f gick igenom trots punkt 1 och 2. De jämförde alltså inte mejlet med guiden.

## X1 — baslinje
bash scripts/k.sh --ny git status, git log --oneline -3, pytest-slutrad.

## X2 — en funktion för uppladdningstabellen
- Visa med grep var guiden bygger tabellen 'Fält i e-tjänsten / Fil från mejlet' och var mejlet bygger sin bilagelista.
- Redovisa för 0160 de två källorna i data som ger 'Planritning' respektive 'Planritning i skala 1:100' och 'Övriga filtyper' respektive 'Övriga bilagor': nyckel, värde och belägg. Den etikett som har belägg som citat ur e-tjänsten gäller. Finns inget sådant belägg för någon av dem: behåll guidens och redovisa det.
- En enda funktion returnerar raderna (fältets etikett, filnamn eller markering att filen saknas) för en körning. Guiden, mejlets text och mejlets HTML anropar den och inget annat. _bygg_arcname_map i routes/mejl.py tas bort: filnamnen kommer från _plan_zip_entries.
- Samma regler som guiden har i dag: fält som är valfri+internt eller ej_tillamplig visas inte. 'saknas, kontakta din montör' skrivs bara för fält med läget kravs.
- Mejlets rader står i samma ordning som guidens tabell. Därefter handlingspaket.pdf och kundguide.pdf.
- Tester för 0160, 0188, 0115, 0162, 0117, byggda så att de faller om mejlet och guiden går isär: mängden fältetiketter i mejlet är lika med mängden i guidens tabell, varje numrerad fil står på samma fält i båda, och ett fält som guiden inte visar finns inte i mejlet.

## X3 — en adress till e-tjänsten
- Mejlets länk, guidens knapp och guidens QR-kod får adressen från en och samma funktion. Regel: e-tjänstens direkta adress när data har en, annars kommunens sida. Ändra inga adresser i data.
- Guidens knapp ska gå att klicka på (länk i PDF-filen). Knappens text visar adressens domän.
- Redovisa en tabell för de fem kommunerna: kod, adress som används, vilken nyckel i data den kommer från.
- Tester för de fem kommunerna: adressen i mejlet är lika med adressen i guidens PDF (läs länken ur PDF-filen med pypdf) och med texten som QR-koden byggs av.

## X4 — resultatsidans undertext
Raden 'Prestandadeklaration eldstad' visar 'Contura i8 · EN 16510 · 2025-10-15': varumärke, modell, standard, utgåvans datum. Saknas datum utelämnas det. Playwright-test.

## X5 — småsaker
- Situationsplanens rubrik skriver 'Täby Lahäll 12:9', inte 'TÄBY Lahäll 12:9'. Endast rubriken ändras, inte kartlogiken.
- Guidens bockar och punkterna under 'Vad händer sen?' ritas som former, inte som tecken ur typsnittet ZapfDingbats (det är inte inbäddat och visas som en ruta i vissa PDF-läsare). Test: guidens PDF refererar inte till ZapfDingbats.

## X6 — riktig körning i webbläsare, utan utskick
- Samma körning som scripts/e2e_93f.py (LAHÄLL 12:9, Contura i8 vald i gränssnittet, kund 'Anna Andersson' info@startklart.ai, montör 'Test Montör', 070-000 00 00, info@startklart.ai, firma 'Testfirma', meddelandet som det förifylls). Tryck inte på Skicka.
- Spara i output/e2e_93g/: resultatsida.png, mejl_text.txt, mejl_html.html, mejl_bilagor.txt, kundguide.pdf, prestandadeklaration_eldstad.pdf, situationsplan.png, zip.txt och guide_lank.txt (länken läst ur kundguide.pdf med pypdf).
- Kontroller, visa utdata:
  - cat output/e2e_93g/mejl_text.txt
  - cat output/e2e_93g/guide_lank.txt, och raden 'Öppna e-tjänsten:' ur mejl_text.txt. Adresserna ska vara lika.
  - guidens tabell (fält, fil) utskriven ur kundguide.pdf bredvid mejlets rader
  - sha256 för prestandadeklaration_eldstad.pdf är lika med sha256 för output/e2e_93c/dop_i8.pdf
  - 1_Situationsplan.pdf i zip är över 200000 bytes
- Redovisa ls -la output/e2e_93g/. Saknas någon fil: STOPP.

## X7 — hela sviten
Var och en med egen utdata: pytest-slutrad med lokal server igång (inga tester får hoppas över för att servern saknas), python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py.

## X8 — commits
Kod + push. Därefter CLAUDE.md och STATUS.md med commit 'docs: uppdatera CLAUDE.md och STATUS.md' + push. Ingen deploy.
