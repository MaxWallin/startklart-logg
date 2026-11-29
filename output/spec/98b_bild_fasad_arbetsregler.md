# Session 98b — Bild som fasadritning, uppladdade handlingar på resultatsidan, arbetsregler och spegling. Ingen deploy.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna M1–M9, exakt de och inga andra, med just det innehåll som står under varje beteckning här.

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
- Gör inget utöver det som står här. Fel du upptäcker på vägen redovisas under den beteckning där du såg dem, de rättas inte.
- Avsluta efter rapporten. Fråga inte om deploy, commits eller nästa steg.

## Bakgrund (granskning av output/e2e_98/ efter session 98)
Godkänt: en fil på 46 bytes stoppas med ett tydligt meddelande och montören är kvar i steget. Med en riktig PDF som fasadritning stämmer märket (5), zip-filen (6), mejlet och guiden. Fem kommuner med curl är oförändrade.
Kvar:
1. Session 98 visade aldrig hur en uppladdad bild (PNG eller JPEG) som fasadritning hamnar i zip-filen. En montör laddar troligen upp ett foto från telefonen.
2. Routen har ett femte filfält, foton, som inte kontrolleras.
3. resultatsida.png visar den uppladdade fasadritningen som 'fasadritning_1.pdf' med knappen 'Ladda ner'. Övriga rader har handlingens namn och knappen 'PDF'.
4. 0117/observera.txt har 'Prestandadeklaration skorsten saknas' före 'Fasadritning saknas'. Mejlet har dem i omvänd ordning.
5. Claude Code har flera gånger avslutat med att fråga om deploy.

## M1 — baslinje
bash scripts/k.sh --ny git status, git log --oneline -3 (HEAD ska vara 0f43b80, annars STOPP), pytest-slutrad.

## M2 — bild som fasadritning
Visa först med grep hela kedjan för en uppladdad fasadritning: vilket namn filen sparas under, vilket namn den får i zip-filen, hur flera fasadritningar namnges, och vad som händer i dag när filen är en bild.
Regel:
- Kunden får alltid PDF. En bild görs om till en PDF-sida i A4, med bilden inpassad med marginal, på det sätt koden redan gör bild till A4 på annat håll. Originalbilden läggs inte i zip-filen.
- Bilden skalas först till högst 2000 pixlar på längsta sidan (det finns redan en funktion för det) och vrids rätt enligt EXIF.
- Varje uppladdad fasadritning kommer med, med egna namn, och alla står på fältet för fasadritning i mejlet och i guiden.
Tester med riktiga bilder skapade med Pillow: en JPEG på 4000 x 3000 pixlar ger en PDF på en sida under 1,5 MB som pypdf kan öppna; en JPEG med EXIF-orientering 6 blir stående; två fasadritningar (en bild, en PDF) ger två medlemmar i zip-filen och två filnamn i mejlets rad.

## M3 — fältet foton
Visa med grep vad fältet foton används till och var filerna hamnar. Används det: kontrollera filerna med samma funktion som i session 98 (endast bild) och lägg till test. Används det inte: redovisa det och ändra inget.

## M4 — uppladdade handlingar på resultatsidan
Regel: en uppladdad handling visas som de genererade: handlingens namn ('Fasadritning', 'Prestandadeklaration skorsten', 'Konstruktionshandling'), grön bock och knappen 'PDF'. Raderna står i samma ordning som i zip-filen. Flera fasadritningar: 'Fasadritning 1', 'Fasadritning 2'. Test i webbläsaren som läser radernas text.

## M5 — ordning i Observera
Regel: de krävda raderna står i samma ordning som 'saknas'-raderna i mejlet. Testet från session 98 jämför bara krävd mot valfri. Lägg till jämförelsen mot mejlets ordning för fem kommuner gånger tre rökkanaltyper. 0117 med invandig ska ge 'Fasadritning saknas' först.

## M6 — arbetsregler, hook och spegling
a) Nytt avsnitt i CLAUDE.md, 'Sessionens slut':
- Fråga aldrig om deploy. Deploy sker bara när prompten säger det ordagrant.
- Commit och push görs utan fråga, i den ordning specifikationen anger.
- Avslutsrapporten är sista meddelandet. Inga frågor. Idéer om nästa steg står under 'Förslag' i rapporten.
- Före rapporten stoppas lokal server och bakgrundsprocesser. Rapporten visar att port 8000 är fri.
- Inget arbete utöver specifikationen. Upptäckta fel redovisas, de rättas inte.
- Sist körs speglingen i c).
b) Stop-hooken: finns en avslutsrapport i sessionen får varken den turen eller senare turer från assistenten ha en rad som slutar med frågetecken, utanför kodblock. Annars exit 2 med raden i stderr. Tester: fråga efter rapporten ger 2, frågetecken i kodblock ger 0, ingen fråga ger 0, svar utan avslutsrapport ger 0.
c) scripts/spegla_docs.py kopierar till output/docs/: CLAUDE.md, STATUS.md, startklart/rules/kommunkrav.py, startklart/data/byggr/*.json, config/testfastigheter.csv, startklart/generators/kundguide_layout.py, scripts/hooks/kontrollera_rapport.py. Det skriver också output/docs/git_log.txt med git log --oneline -15 och git status --short. Listan är fast i skriptet. Test: ingen sökväg i listan innehåller .env, docker, secrets eller inbox.

## M7 — riktiga körningar, utan utskick
a) Webbläsaren för 0160 LAHÄLL 12:9 till output/e2e_98b/webb_0160/, Contura i8, invändig, samma kund och montör som förut. Två fasadritningar: en JPEG på 4000 x 3000 pixlar skapad med Pillow (ett enkelt hus med skorsten och texten 'TESTFIL') och en PDF på en sida. Spara resultatsida.png, resultatsida_text.txt (märke, Observera, alla rader under Genererade handlingar, BILAGOR), kundguide.pdf, mejl_text.txt, mejl_bilagor.txt, zip.txt, och fasadritningarna ur zip-filen som fasad_1.pdf och fasad_2.pdf. Tryck inte på Skicka.
b) curl för fem kommuner som i session 98 till output/e2e_98b/{kod}/.
Visa: cat resultatsida_text.txt, cat zip.txt, raderna under BILAGOR i mejl_text.txt, guidens rader i steget 'Ladda upp handlingar' (pypdf), sidantal och sidstorlek för fasad_1.pdf, och per kommun cat observera.txt. Saknas någon fil: STOPP.

## M8 — hela sviten
Var och en med egen utdata: pytest-slutrad med lokal server igång, python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py, python3 scripts/kontrollera_integritet.py.

## M9 — commits, spegling, städning
Kod + push. Därefter CLAUDE.md och STATUS.md med commit 'docs: uppdatera CLAUDE.md och STATUS.md' + push. Sedan python3 scripts/spegla_docs.py, visa ls -la output/docs/ och cat output/docs/git_log.txt. Sist lsof -ti:8000, som ska vara tom. Ingen deploy.
