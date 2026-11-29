# Session 98 — Uppladdade filer kontrolleras, pilotklart kontrollerar zip-filen, ordning i Observera. Ingen deploy.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna L1–L7, exakt de och inga andra, med just det innehåll som står under varje beteckning här.

## Regler
- Läs CLAUDE.md och STATUS.md först. Hitta filer med grep.
- Python: ren ASCII i källkoden, med unicode-escapes för å, ä, ö. Enkla citattecken, inga kommentarer i try/except. HTML-filer: UTF-8.
- All körning via bash scripts/k.sh. Rå utdata under varje beteckning, ordagrant ur logs/k.log. Skriv aldrig en platshållare i stället för utdata.
- Högst 60 rader per Write eller Edit.
- startklart/generators/kundguide_layout.py ändras inte.
- Inga riktiga mejl. Ingen deploy, inga kommandon på VPS. Mot Neon endast SELECT. Mot R2 endast läsning. Inget skript körs med --apply.
- Testadress är exakt info@startklart.ai.
- Tester som bevisar en rättning får inte bygga på påhittade dictar. Värdet ska komma samma väg som i produkten.
- Kan en punkt inte göras: skriv EJ KÖRD med orsak. Hitta inte på utdata och byt inte ut punkten mot något annat.

## Bakgrund (granskning av output/e2e_97b/ efter session 97b)
Godkänt: saknade handlingar räknas per handling och står lika på resultatsidan, i mejlet och i guiden för alla fem kommunerna. Antalet bilagor är 5 före och efter förhandsvisningen. Mejlets filnamn är zip-filens. 66 nummer för Contura är rimliga.
Kvar:
1. I session 95 gick filer på 46 bytes rakt in i zip-filen som '3_Fasadritning.pdf' och '4_Prestandadeklaration_eldstad.pdf'. Servern kontrollerar inte att en uppladdad fil är en riktig PDF- eller bildfil. En montör som laddar upp en trasig fil skickar den vidare till kunden.
2. pilotklart.py upptäcker inte en sådan fil.
3. I Observera står 'Valfritt:'-raden före den krävda i 0160, 0162 och 0188, men efter i 0115.

## L1 — baslinje
bash scripts/k.sh --ny git status, git log --oneline -3 (HEAD ska vara 4ee0d93, annars STOPP), pytest-slutrad.

## L2 — uppladdade filer kontrolleras på servern
Visa först med grep: alla filparametrar i routen för eldstad (dop_eldstad, dop_skorsten, fasadritning, konstruktionshandling), hur varje fil sparas i dag, och hur en uppladdad bild (PNG eller JPG) som fasadritning hamnar i zip-filen (namn och innehåll). Lista också filparametrarna i övriga routes, utan att ändra dem.
Regel:
- En funktion avgör om en uppladdad fil duger. Den används för alla fyra fälten och körs innan något skrivs till disk.
- PDF duger när filen börjar med %PDF, går att öppna med pypdf, har minst en sida och inte är lösenordsskyddad.
- Bild duger när filen är PNG eller JPEG enligt de första byten och går att öppna med Pillow.
- Minsta storlek 1000 bytes.
- dop_eldstad, dop_skorsten och konstruktionshandling: endast PDF. fasadritning: PDF, PNG eller JPEG.
- Duger filen inte: 400 med ett meddelande på svenska som nämner handlingen, till exempel 'Fasadritning: filen är inte en giltig PDF- eller bildfil. Välj en annan fil.' Ingenting sparas och inget paket skapas.
- Filnamnet i zip-filen ska stämma med innehållet. Får en bild i dag ändelsen .pdf utan att vara en PDF: skriv AVVIKELSE och rätta, på det sätt som redan används för bilder på annat håll i koden.
- Visa med grep hur ett 400-svar från generate visas för montören i dag. Meddelandet ska synas vid knappen, och montören ska vara kvar i steget med sina uppgifter.
Tester genom routen med TestClient, per fält: en riktig PDF ger 200; en textfil på 46 bytes, en tom fil, en textfil med ändelsen .pdf, de första 500 byten av en riktig PDF och en lösenordsskyddad PDF ger 400; en PNG ger 400 för dop_eldstad och 200 för fasadritning. Vid 400 finns ingen ny mapp under output/. Test i webbläsaren: trasig fil som fasadritning ger meddelandet på sidan och ingen resultatsida.

## L3 — pilotklart kontrollerar zip-filen
Ny kontroll per kommun i scripts/pilotklart.py: varje medlem i zip-filen är minst 1000 bytes och är en giltig PDF (samma funktion som i L2), och antalet medlemmar är lika med zip_count i svaret. Test: kontrollen faller för en zip-fil med en medlem på 46 bytes. Visa hela utdata från pilotklart.

## L4 — ordning i Observera
Regel: krävda handlingar först, i samma ordning som i mejlet. Därefter rader som börjar med 'Valfritt:'. Därefter övriga varningar. Test för fem kommuner gånger tre rökkanaltyper.

## L5 — riktiga körningar, utan utskick
a) Webbläsaren för 0160 LAHÄLL 12:9 till output/e2e_98/webb_0160/, Contura i8, invändig, samma kund och montör som i session 97b:
- Först en fil på 46 bytes som fasadritning. Spara fel.png och fel_text.txt (meddelandet läst ur sidan).
- Sedan en riktig PDF på en sida som fasadritning (skapa den med reportlab, rubrik 'TESTFIL fasadritning'). Spara resultatsida.png, forhandsvisning.png, resultatsida_text.txt (märke, Observera, raden 'Prestandadeklaration eldstad', BILAGOR före och efter), kundguide.pdf, mejl_text.txt, mejl_bilagor.txt, zip.txt. Tryck inte på Skicka.
- Förväntat: märket '5 handlingar klara', ingen rad om att fasadritning saknas på något av de tre ställena, 'Valfritt: Prestandadeklaration skorsten saknas' i Observera, sex medlemmar i zip-filen.
b) curl för fem kommuner som i session 97b till output/e2e_98/{kod}/: zip.txt, kundguide.pdf, mejl_text.txt, observera.txt, dop_sha256.txt.
Visa: cat fel_text.txt, cat resultatsida_text.txt, cat zip.txt, raderna under BILAGOR i mejl_text.txt, guidens rader i steget 'Ladda upp handlingar' (pypdf), och per kommun cat observera.txt. Saknas någon fil: STOPP.

## L6 — hela sviten
Var och en med egen utdata: pytest-slutrad med lokal server igång, python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py, python3 scripts/kontrollera_integritet.py.

## L7 — commits
Kod + push. Därefter CLAUDE.md och STATUS.md med commit 'docs: uppdatera CLAUDE.md och STATUS.md' + push. Ingen deploy.
