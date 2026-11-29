# Session 93e — Mejlets text, en källa för guide och mejl, och kontroller på riktig körning

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna V1–V8, exakt de och inga andra, med just det innehåll som står under varje beteckning här.

## Regler
- Läs CLAUDE.md och STATUS.md först. Hitta filer med grep.
- Python: ren ASCII i källkoden, med unicode-escapes för å, ä, ö. Enkla citattecken, inga kommentarer i try/except. HTML-filer: UTF-8.
- All körning via bash scripts/k.sh. Rå utdata under varje beteckning.
- Högst 60 rader per Write eller Edit.
- Allt kommunspecifikt kommer ur data/byggr/{kod}.json. Inga literala kommunnamn i kod.
- Inga riktiga mejl i den här sessionen. Ingen deploy, inga kommandon på VPS.
- Kan en punkt inte göras: skriv EJ KÖRD med orsak. Hitta inte på utdata och byt inte ut punkten mot något annat.

## Läget efter session 93d (kontrollerat i output/e2e_93d/)
Bra: sidan är bred, fälten har rätt stil, standardmeddelandet är rätt, bockarna är gröna, bekräftelsen ligger i Skicka-kortet.
Fel i mejlet (output/e2e_93d/mejl_text.txt och mejl_html.html):
- Textdelen saknar å, ä, ö: 'Sa har lamnar du in', 'Ga till', 'e-tjansten', 'Har du fragor', 'pa uppdrag'.
- HTML-delen är dubbelt escapad: 'G&amp;aring; till', '&lt;a href=...&gt;', '&lt;br&gt;', 'anm&amp;auml;lan'. Länken visas som kod i stället för som länk.
- Mejlet har tre egna, allmänna steg och adressen https://service.taby.se/TAB-BYGG-PBL. Kundguiden har kommunens riktiga steg och en annan adress. De ska ha samma källa.
- Bilagelistan märker varje rad med 'Krävs' eller 'Valfri', även handlingspaketet. Det är förvirrande.
- Dumpen byggdes på en testfixtur (bilagor på 10 bytes, namn som 'Marksektionsritning.pdf' och '4_Ovriga_bilagor.pdf'), inte på en riktig körning.
Inte gjort i 93d: kundguidens fel med samma fil i två fält, och kontrollen av vilken prestandadeklaration gränssnittet ger för Contura i8.

## V1 — baslinje
bash scripts/k.sh --ny git status, git log --oneline -3, pytest-slutrad.

## V2 — en källa för guide och mejl
- En enda funktion tar fram innehållet: e-tjänstens adress, stegen (rubrik och text), uppladdningstabellen (fält och filer), noterna i kundanpassad form och montörens kontaktuppgifter.
- Både kundguidens PDF och mejlet bygger på den funktionen. Mejlet har inga egna stegtexter och ingen egen adress.
- Visa med grep att mejlbyggaren anropar samma funktion som kundguiden.
- Test för 0160, 0188, 0115, 0162, 0117: mejlets adress till e-tjänsten är densamma som guidens, och mejlets stegrubriker är desamma som guidens, i samma ordning.

## V3 — mejlets innehåll, text- och HTML-del
Ordning:
1. montörens meddelande
2. länk 'Öppna e-tjänsten' (i HTML som knapp)
3. 'Så här gör du': stegen numrerade, rubrik och en rad text per steg, och raden 'Värdena du ska fylla i står i kundguide.pdf.'
4. 'Bilagor': varje numrerad fil med fältet den laddas upp i. handlingspaket.pdf och kundguide.pdf förklaras enligt data: laddas en av dem inte upp står det så. Inga märkningar 'Krävs' eller 'Valfri'. Saknar ett krävs-fält fil står det 'Saknas, kontakta din montör' för det fältet.
5. 'Bra att veta' med noterna, om det finns några
6. kontakt: montörens namn, firma, telefon och e-post
7. sidfoten 'Skickat av StartKlart på uppdrag av {firma}' med länk till /integritet

Språk: å, ä, ö är rätt i båda delarna. Test för alla fem kommunerna: textdelen innehåller 'Så här gör du' och innehåller inte 'Sa har', 'Ga till', 'tjansten', 'fragor', 'pa uppdrag' eller 'lamnar'.
HTML: varje värde escapas exakt en gång, och länkar är riktiga a-element. Test: HTML-delen innehåller inte '&amp;aring', '&amp;auml', '&amp;ouml', '&lt;a ' eller '&lt;br', och innehåller ett a-element med e-tjänstens adress.

## V4 — kundguiden: samma fil i två fält
I output/e2e_93c/kundguide_0115.pdf står 1_Fasadritning.pdf både under 'Fasad/planritning' och under 'Fasadritningar med marklinjer'.
- En fil hör till ett enda fält: det första fältet i ordningen, och krävs-fält går före valfria.
- Ett valfritt fält utan egen fil utelämnas ur guiden och ur mejlets bilagelista.
- Test för alla fem kommunerna: inget filnamn förekommer på mer än en rad i uppladdningstabellen.

## V5 — sidan, små justeringar
a) Bannern, varningarna och 'Sammanfattning av uppgifterna' har samma bredd som de två kolumnerna.
b) 'Bilagor' i raden under meddelandet visar antal och storlek redan innan förhandsvisningen, med decimalkomma ('6 filer · 1,9 MB').
c) 'Avsändare' i samma rad visar bara namnet, utan e-postadress inom vinkelparenteser.

## V6 — riktig körning i webbläsare, utan utskick
- Playwright-skript i Python som i 93b och 93d, lokal server med MEJL_AKTIV=1, hela wizarden för LAHÄLL 12:9. Välj Contura och modellen i8 i gränssnittet så som en användare gör. Kund 'Anna Andersson' info@startklart.ai, montörens e-post info@startklart.ai, firma 'Testfirma'.
- Öppna förhandsvisningen men tryck inte på Skicka.
- Bygg mejlet för just den körningens mapp med den riktiga byggfunktionen, utan att skicka.
- Spara i output/e2e_93e/: resultatsida.png (bredd 1600, hela sidan), mejl_text.txt, mejl_html.html, mejl_bilagor.txt (namn och bytes), och från körningens mapp kundguide.pdf, prestandadeklaration_eldstad.pdf och zip.txt med hela utdata från unzip -l.
- Kontroll: bilagorna är tillsammans över 500000 bytes. Annars är det inte en riktig körning: STOPP.
- Visa sha256 för körningens prestandadeklaration_eldstad.pdf och för output/e2e_93c/dop_i8.pdf och output/e2e_93c/dop_i1.pdf. Förväntat: lika med dop_i8.pdf. Är den lika med dop_i1.pdf eller något annat: redovisa med fil:rad hur gränssnittet skickar vald modell och hur routen väljer dokument. Rätta inte.
- Redovisa ls -la output/e2e_93e/. Saknas någon fil: STOPP.

## V7 — hela sviten
Var och en med egen utdata: pytest-slutrad, hela Playwright-sviten med lokal server igång (inga tester får hoppas över för att servern saknas), python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py.

## V8 — commits
Kod + push. Därefter CLAUDE.md och STATUS.md med commit 'docs: uppdatera CLAUDE.md och STATUS.md' + push. Ingen deploy.
