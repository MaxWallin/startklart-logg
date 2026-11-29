# Session 93a — Kundguiden klar enligt skiss, filnamn efter innehåll

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna R1–R8, exakt de och inga andra. Skiss: output/mockups/kundguide.png (läs den med Read före R5).

## Regler
- Läs CLAUDE.md och STATUS.md först. Hitta filer med grep.
- Python: ren ASCII (unicode-escapes), enkla citattecken, inga kommentarer i try/except.
- All körning via bash scripts/k.sh. Rå utdata under varje beteckning.
- Högst 60 rader per Write eller Edit.
- Allt kommunspecifikt kommer ur data/byggr/{kod}.json. Inga literala kommunnamn i kod.
- Inga riktiga mejl. Ingen deploy, inga kommandon på VPS. Mot Neon endast SELECT.
- Kan en punkt inte göras: skriv EJ KÖRD med orsak. Hitta inte på utdata och byt inte ut punkten mot något annat.

## Läget efter session 92 (kontrollerat i output/e2e_92/kundguide_0160.pdf och kundguide_0162.pdf)
- Nytt stavfel: 'monterören' (ska vara 'montören').
- Tabellerna är bredare än kortet och klipps i högerkanten.
- Gamla filnamn finns kvar: 3_Ovriga_bilagor.pdf, 4_Ovriga_bilagor_2.pdf, 2_Fasadritning_i_skala_1_100.pdf.
- Danderyd: raden 'Övrigt — situationsplan.pdf' har internt filnamn, och noten ovanför säger att situationsplan inte krävs.
- Noten börjar med två svarta rutor: tecken som typsnittet saknar.
- Skissens delar saknas: rubriken, faktaraden, rutan 'Det här har du fått i mejlet', kontaktkortet, länkknappen, tidslinjen och sidnumren. Den långa webbadressen skrivs fortfarande ut som text.
- Guiderna i e2e_92 är byggda på testdata ('Contura 510 Style', 'Testfirma AB', 'Lahall' utan ä, 'Menja 6:0'), inte på riktiga körningar.
- QR-koden görs med biblioteket qrcode, ett nytt beroende.

## R1 — baslinje
bash scripts/k.sh --ny git status, git log --oneline -3, pytest-slutrad.

## R2 — Contura i8 får prestandadeklarationen för i1 (endast läsning)
- SELECT ur produktregistret för Contura i8 och i1: id, modell, soknamn, en_standard, dop_nummer, status, dokumentnyckel.
- Visa med grep hur eldstadsrouten väljer prestandadeklaration för vald modell.
- Läs ut texten ur just den DoP-PDF som i8 pekar på (pypdf) och visa raderna som nämner modellnamn.
- Slutsats: täcker dokumentet i8, visa beläggstället. Gör det inte: STOPP på punkten med förslag. Ändra ingenting i databasen.

## R3 — filnamn efter innehåll
- Ny namnregel där zip-filens medlemmar namnges (_plan_zip_entries): löpnummer i uppladdningsordning, understreck, handlingens namn i ASCII. Exempel: 1_Situationsplan.pdf, 2_Planritning.pdf, 3_Prestandadeklaration_eldstad.pdf, 4_Kontrollplan.pdf.
- Handlingsnamnen kommer ur en gemensam mappning (logisk nyckel till namn), samma som resultatsidans lista använder.
- Fältets etikett används inte i filnamnet. Den står i guidens tabell och i mejlets bilagelista, där varje fil kopplas till sitt fält.
- Regeln 'mejlets bilagor = zip-filens medlemmar' gäller oförändrad. handlingspaket.pdf och kundguide.pdf behåller sina namn.
- Test per kommun (0160, 0188, 0115, 0162, 0117): inget filnamn innehåller 'Ovrig' eller 'skala', och varje numrerad fil har ett handlingsnamn ur mappningen.

## R4 — innehållet i guiden
a) 'montören' överallt. Test som söker efter 'monter', 'montor' och 'namnd' i guidens text.
b) Uppladdningstabellen visar exakt zip-medlemmarnas namn. Aldrig interna filnamn.
c) Fält med lage ej_tillamplig, och fält med valfri och internt, utelämnas. Guiden får inte motsäga sina egna noter.
d) 'Saknas, kontakta din montör' visas endast när ett krävs-fält verkligen saknar fil. '(saknas)' får inte förekomma.
e) Inga tecken som typsnittet saknar (inga emoji). Noter märks med ordet 'Obs' eller en ritad symbol.
f) Tabellernas bredd ryms inom kortet. Alla celler radbryts. Test som kontrollerar att kolumnbredderna summerar till högst kortets innerbredd.
g) Fastighetsbeteckningen visas med rätt tecken ('Lahäll 12:9') och utan ':0' för fastighet utan block ('Menja 6').

## R5 — utformning enligt skissen (reportlab, inga nya beroenden)
Var och en av dessa delar ska finnas:
1. Sidhuvud i mörkblått: 'StartKlart', rubriken 'Så lämnar du in din anmälan', och raden ärendetyp · kommun · fastighet.
2. Faktarad med tre korta uppgifter: tidsåtgång, BankID, antal filer att ladda upp.
3. Rutan 'Det här har du fått i mejlet' med gröna bockar och de verkliga filnamnen.
4. Kontaktkortet 'Frågor? Kontakta din montör' med namn, firma, telefon och e-post ur wizardens fält.
5. Numrerade steg med runda cirklar och en lodrät linje mellan dem. Stegen är fortsatt datadrivna.
6. I inloggningssteget: klickbar knapp 'Öppna e-tjänsten · {domän}' som länkar till hela adressen, och QR-kod till samma adress med texten 'Skanna med mobilen'. Den långa adressen skrivs inte ut som text.
7. Tabellerna 'Fråga i e-tjänsten / Skriv så här' och 'Fält i e-tjänsten / Fil från mejlet'. Flera filer i samma fält står på var sin rad i samma cell.
8. 'Vad händer sen?' som tidslinje med fem lägen, med dagens punkter som underlag.
9. Sidfot med friskrivningen och 'Sida X av Y'.
QR-koden görs med reportlab.graphics.barcode.qr. Ta bort beroendet qrcode ur kod och requirements.
Typsnitt: Inter (OFL, med licensfil i repot) om det går att hämta, annars Helvetica. Ingen nätverksåtkomst vid körning.

## R6 — riktiga paket och kontroll
- Starta lokal server och generera riktiga paket utan mockar för 0160, 0188, 0115, 0162, 0117 med curl-flödet (search, sedan generate) som i session 87d. Använd modell Contura i8 för 0160.
- Kopiera till output/e2e_93/: kundguide_{kod}.pdf och en textfil zip_{kod}.txt med unzip -l.
- Kör en kontroll per kommun och visa utdata:
  - situationsplanen eller handlingspaketet i zip är över 100000 bytes (annars är det inte riktig geodata: STOPP på den kommunen)
  - varje numrerad zip-medlem förekommer i guidens text
  - guidens text saknar 'Ovrig', 'monter', 'montor', '(saknas)' och den långa webbadressen
  - antal sidor per guide
- Redovisa ls -la output/e2e_93/.

## R7 — hela sviten
Var och en med egen utdata: pytest-slutrad, hela Playwright-sviten, python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py.

## R8 — commits
Kod + push. Därefter CLAUDE.md och STATUS.md med commit 'docs: uppdatera CLAUDE.md och STATUS.md' + push. Ingen deploy.
