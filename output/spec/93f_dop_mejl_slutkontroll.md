# Session 93f — Rätt utgåva av prestandadeklarationen, mejlet enligt facit, slutkontroll

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna W1–W8, exakt de och inga andra, med just det innehåll som står under varje beteckning här.

## Regler
- Läs CLAUDE.md och STATUS.md först. Hitta filer med grep.
- Python: ren ASCII i källkoden, med unicode-escapes för å, ä, ö. Enkla citattecken, inga kommentarer i try/except. HTML-filer: UTF-8.
- All körning via bash scripts/k.sh. Rå utdata under varje beteckning.
- Högst 60 rader per Write eller Edit.
- Allt kommunspecifikt kommer ur data/byggr/{kod}.json. Inga literala kommunnamn i kod.
- Inga riktiga mejl i den här sessionen. Ingen deploy, inga kommandon på VPS. Mot Neon endast SELECT.
- Kan en punkt inte göras: skriv EJ KÖRD med orsak. Hitta inte på utdata och byt inte ut punkten mot något annat.

## Läget efter session 93e (kontrollerat i output/e2e_93e/ och output/eldstad_taby_lahall_12_9_a4d570e6/)
Bra: mejlets text har å, ä, ö, länken till e-tjänsten är en riktig länk, guiden använder verkliga filnamn, ingen fil står i två fält.
Kvar:
- Prestandadeklarationen som wizarden gav för Contura i8 gäller i8 men är den gamla utgåvan: EN 13229:2001, daterad 1 september 2022 (sha256 3f830091...). Registret har också den nya: EN 16510-2-2:2022, daterad 15 oktober 2025, nr Ci8-CPR-251015 (output/e2e_93c/dop_i8.pdf, sha256 bfacc2c5...).
- Mejlet visar bara fyra av guidens åtta steg.
- I mejlets bilagelista saknar 2_Planritning.pdf, 3_Prestandadeklaration_eldstad.pdf och 4_Kontrollplan.pdf sitt fält. I HTML-delen upprepas filnamnet i stället för fältet.
- I HTML-delen visas kod som text på raderna för handlingspaket.pdf och kundguide.pdf: '&lt;em style=...&gt;'.
- Mejlets länk går till https://service.taby.se/TAB-BYGG-PBL, guidens knapp till www.taby.se. De ska vara samma adress.
- Mejlet saknar montörens namn och telefon.
- Byggs mejlet utan meddelande används en äldre standardtext i stället för mallen.
- Guiden skriver 'TÄBY kommun' i versaler i den riktiga körningen.
- Situationsplanen i körningen a4d570e6 saknar flygbild (vit bakgrund, situationsplan.pdf 23 kB). Tidigare riktiga körningar hade flygbild (cirka 680 kB). Den röda punkten 'Eldstadens läge' täcker dessutom etiketten 'ELDSTAD'.
- Playwright-testerna hoppades över (46 skipped).

## W1 — baslinje
bash scripts/k.sh --ny git status, git log --oneline -3, pytest-slutrad.

## W2 — rätt utgåva av prestandadeklarationen
- Visa med SELECT hur många modeller i registret som har mer än en verifierad prestandadeklaration, och raderna för Contura i8.
- Visa med grep hur routen väljer dokument i dag.
- Ny regel: finns flera verifierade prestandadeklarationer för samma modell väljs den senaste utgåvan. EN 16510 går före EN 13229 och EN 13240. Vid lika standard väljs den med senast datum.
- Resultatsidans rad 'Prestandadeklaration eldstad' visar modell, standard och utgåvans datum i undertexten, till exempel 'Contura i8 · EN 16510 · 2025-10-15'.
- Ingen ändring i databasen. Tester för regeln.

## W3 — mejlet enligt facit
För den riktiga körningen i W6 (Täby, kund Anna Andersson, montör Test Montör, firma Testfirma, ingen fasadritning uppladdad) ska textdelen se ut så här. Stegens rubriker och texter, fälten och filnamnen kommer ur den gemensamma källan, inte ur den här filen:

    Hej Anna,

    Här kommer underlaget till din anmälan om eldstad tillsammans med en steg-för-steg-guide. Du lämnar in anmälan själv i Täby kommuns e-tjänst med BankID. Det tar ungefär 10–15 minuter.

    Hör av dig om du undrar över något.
    Test Montör, Testfirma

    Öppna e-tjänsten: <samma adress som guidens knapp och QR-kod>

    SÅ HÄR GÖR DU
    1. Öppna e-tjänsten och logga in. Logga in med BankID.
    2. Välj fastighet. Din fastighet visas automatiskt när du loggat in. Klicka Nästa.
    3. Peka ut byggnad på kartan. Peka ut byggnaden/området på kartan. Klicka Nästa.
    4. Välj åtgärd. Välj åtgärd i listan (t.ex. Eldstad). Klicka Nästa.
    5. Sökanderoll. Välj Privatperson när frågan dyker upp (efter bilagesteget). Kontrollera e-post och telefon och klicka Nästa.
    6. Fyll i uppgifter. Värdena du ska fylla i står i kundguide.pdf.
    7. Ladda upp handlingar. Se listan nedan.
    8. Granska och skicka in. Kontrollera uppgifterna och klicka Skicka in. Du får en bekräftelse via e-post från kommunen.

    BILAGOR
    1_Situationsplan.pdf: laddas upp i fältet Situationsplan
    2_Planritning.pdf: laddas upp i fältet Planritning
    3_Prestandadeklaration_eldstad.pdf: laddas upp i fältet Övriga filtyper
    4_Kontrollplan.pdf: laddas upp i fältet Övriga filtyper
    Fasadritning: saknas, kontakta din montör
    handlingspaket.pdf: alla handlingar samlade i en fil, laddas inte upp
    kundguide.pdf: steg-för-steg-guiden, laddas inte upp

    FRÅGOR?
    Test Montör, Testfirma
    070-000 00 00
    info@startklart.ai

    Skickat av StartKlart på uppdrag av Testfirma.
    Så hanterar vi dina uppgifter: https://startklart.ai/integritet

- Alla guidens steg finns med, i guidens ordning och numrering.
- Varje numrerad fil har sitt fält. Fälten kommer ur samma uppladdningstabell som guiden.
- Hur handlingspaket.pdf och kundguide.pdf beskrivs styrs av data: laddas handlingspaketet upp i en kommun anges fältet i stället.
- Rutan 'Bra att veta' kommer före 'FRÅGOR?' när kommunen har noter.
- Byggs mejlet utan meddelande används mallen med ifyllda platshållare.
- HTML-delen har samma innehåll i samma ordning, med knapp för länken. Ingen kod får synas som text. Test: HTML-delen innehåller inte '&lt;' följt av en bokstav, och inte '&amp;' följt av 'aring', 'auml', 'ouml' eller 'lt'.
- Tester för 0160, 0188, 0115, 0162, 0117: antal steg i mejlet = antal steg i guiden, varje numrerad zip-medlem står på en rad med ett fältnamn, länken är densamma som guidens.

## W4 — kundguidens sidhuvud
Kommunnamnet skrivs 'Täby kommun' även i den riktiga körningen, inte 'TÄBY kommun'. Test med versalt kommunnamn som indata.

## W5 — situationsplanen
a) Ta reda på varför flygbilden saknas i körningen a4d570e6 (felet från hämtningen, miljövariabler för den server som skriptet startade, eller annat). Redovisa orsaken. Ändra inte kartlogiken.
b) Kan flygbilden inte hämtas ska montören få en varning på resultatsidan: 'Flygbilden kunde inte hämtas. Situationsplanen visas utan flygbild.'
c) Flytta etiketten 'ELDSTAD' så att punkten 'Eldstadens läge' inte täcker den.

## W6 — riktig körning i webbläsare, utan utskick
- Playwright-skript i Python som i 93e, lokal server med MEJL_AKTIV=1 och samma miljö som vid normal start, hela wizarden för LAHÄLL 12:9. Välj Contura och modellen i8 i gränssnittet. Kund 'Anna Andersson' info@startklart.ai, montör 'Test Montör', telefon 070-000 00 00, e-post info@startklart.ai, firma 'Testfirma'. Lämna meddelandet som det förifylls.
- Öppna förhandsvisningen men tryck inte på Skicka. Bygg mejlet för körningens mapp med den riktiga byggfunktionen och med meddelandet från sidan, utan att skicka.
- Spara i output/e2e_93f/: resultatsida.png (bredd 1600, hela sidan), mejl_text.txt, mejl_html.html, mejl_bilagor.txt, och från körningens mapp kundguide.pdf, prestandadeklaration_eldstad.pdf, situationsplan.png och zip.txt (hela utdata från unzip -l).
- Kontroller, visa utdata:
  - sha256 för prestandadeklaration_eldstad.pdf är lika med sha256 för output/e2e_93c/dop_i8.pdf
  - cat output/e2e_93f/mejl_text.txt
  - situationsplan.pdf i zip är över 200000 bytes (flygbild finns). Är den mindre: redovisa orsaken enligt W5 a
- Redovisa ls -la output/e2e_93f/. Saknas någon fil: STOPP.

## W7 — hela sviten
Var och en med egen utdata: pytest-slutrad, hela Playwright-sviten med lokal server igång (inga tester får hoppas över för att servern saknas), python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py.

## W8 — commits
Kod + push. Därefter CLAUDE.md och STATUS.md med commit 'docs: uppdatera CLAUDE.md och STATUS.md' + push. Ingen deploy.
