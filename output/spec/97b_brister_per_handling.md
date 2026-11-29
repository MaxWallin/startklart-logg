# Session 97b — Saknade handlingar per handling, antal bilagor, utgåvans nummer. Ingen deploy.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna K1–K8, exakt de och inga andra, med just det innehåll som står under varje beteckning här.

## Regler
- Läs CLAUDE.md och STATUS.md först. Hitta filer med grep.
- Python: ren ASCII i källkoden, med unicode-escapes för å, ä, ö. Enkla citattecken, inga kommentarer i try/except. HTML-filer: UTF-8.
- All körning via bash scripts/k.sh. Rå utdata under varje beteckning, ordagrant ur logs/k.log. Skriv aldrig en platshållare i stället för utdata.
- Högst 60 rader per Write eller Edit.
- Inga riktiga mejl. Ingen deploy, inga kommandon på VPS. Mot Neon endast SELECT. Mot R2 endast läsning. Inget skript körs med --apply.
- Testadress är exakt info@startklart.ai.
- Tester som bevisar en rättning får inte bygga på påhittade dictar. Värdet ska komma samma väg som i produkten.
- Kan en punkt inte göras: skriv EJ KÖRD med orsak. Hitta inte på utdata och byt inte ut punkten mot något annat.

## Bakgrund (granskning av output/e2e_97/ efter session 97)
Godkänt: riktiga paket för alla fem kommunerna (ingen fil under 1000 bytes, samma prestandadeklaration), guiderna på en sida, vikten 100 kg ur registret, numren för Contura.
Fem fel:
1. 0115/observera.txt är tom och mejlet och guiden har ingen 'saknas'-rad, trots att Vallentuna kräver fasadritning för alla rökkanaltyper. Fältet 'Fasad/planritning' räknas som levererat eftersom planritningen ligger där. Före session 97 varnade routen. Kontrollen görs per fält, den ska göras per handling.
2. Skorstenens prestandadeklaration nämns inte längre någonstans, och ingen rad börjar med 'Valfritt:'. Specifikationen för session 97 krävde nivåerna 'kravs' och 'valfri'.
3. webb_0160/resultatsida.png och webb_0188/resultatsida.png visar 'Bilagor: 7 filer' innan förhandsvisningen. Mejlet har 5 bilagor (mejl_bilagor.txt, zip.txt).
4. mejl_text.txt i 0160, 0188, 0115, 0162 och 0117 (curl) skriver 'situationsplan.pdf', 'planritning_inomhus.pdf' och saknar raden om kundguide.pdf. I webbläsarkörningen står '1_Situationsplan.pdf'.
5. dop_nummer_forslag.csv: nio rader har det avkortade numret '1235-CPR-ELAB' (fyra olika dokument), fyra rader slutar på '-Rev', och 'C810-CPR-251015' står på två olika dokument (810 och 810 Classic). Rapporten skrev att inget nummer delas mellan dokument.

## K1 — baslinje
bash scripts/k.sh --ny git status, git log --oneline -3 (HEAD ska vara 7a0be6b, annars STOPP), pytest-slutrad.

## K2 — saknade handlingar räknas per handling
Visa först med grep hur saknade_handlingar avgör att något saknas, och hur fasad_rokkanal_typer användes i routen före session 97 (git show 3714356:startklart/routes/eldstad.py).
Regel:
- saknade_handlingar utgår från de handlingar som ärendet ska ha, inte från fälten. Signaturen får rokkanal_typ.
- Fasadritning: förväntas när rokkanal_typ finns i kommunens fasad_rokkanal_typer. Nivå 'kravs'.
- Skorstenens prestandadeklaration: förväntas vid ny rökkanal (invandig, utanpaliggande), inte vid befintlig. Nivån står i kommunens data i kommunkrav.py, med källa. Visa för varje kommun vad källan säger (kommunkrav.py, inbox/kommun/*/kartlaggning.md). Förväntat enligt kartläggningen i session 78b: 0115 och 0117 'kravs', 0160 och 0188 'valfri', 0162 'valfri' (nämns inte). Säger källan något annat: följ källan och skriv AVVIKELSE.
- Övriga handlingar som i dag ger en 'saknas'-rad behåller sin regel.
- Etikett: fältets etikett när handlingen har ett eget fält (till exempel 'Fasadritning i skala 1:100'), annars handlingens namn ('Fasadritning', 'Prestandadeklaration skorsten').
- 'kravs' visas på tre ställen med samma etikett:
  - Observera: '<etikett> saknas', följt av ' — ' och kommunens kravtext när den finns (fasad_text).
  - Mejlet: '<etikett>: saknas, kontakta din montör', på fältets plats i listan.
  - Guiden: har handlingen ett eget fält är raden som i dag. Delar den fält med filer som finns läggs värdet {'text': '<etikett> saknas — kontakta din montör', 'saknas': True} sist i fältets lista (se K3).
- 'valfri' visas endast i Observera: 'Valfritt: <etikett> saknas'. Inte i mejlet, inte i guiden.
Test för fem kommuner gånger tre rökkanaltyper, genom routen med TestClient och utan uppladdade filer: mängden 'kravs' är lika med mejlets 'saknas'-rader, guidens 'saknas'-värden och Observera-raderna utan 'Valfritt:'. Dessutom uttryckligen: 0115 med invandig ger 'Fasadritning' och 'Prestandadeklaration skorsten' som 'kravs'; 0160 med invandig ger 'Valfritt: Prestandadeklaration skorsten saknas'; ingen kommun ger något om skorstenens prestandadeklaration vid befintlig.

## K3 — ny layoutmodul för guiden
output/spec/97b_guide/kundguide_layout.py (17712 bytes) är färdig och testad. Enda ändringen: ett värde i en tabellrad får vara en dict {'text', 'saknas'} och ritas då i samma färg som en saknas-rad. Allt annat ritas som förut.
- Kontrollera först: shasum -a 256 startklart/generators/kundguide_layout.py ska börja på dbfdc8340b98 och ls -la output/spec/97b_guide/kundguide_layout.py ska visa 17712 bytes. Annars STOPP.
- Kopiera med cp. Skriv inte om modulen.
- Läs output/spec/97b_guide/ref_vallentuna_brist.png med Read: så ska en guide med saknade handlingar i delade fält se ut.

## K4 — antal bilagor och mejlets filnamn
a) Visa med grep var talet i 'Bilagor: N filer • X MB' sätts före förhandsvisningen och efter. Regel: talet och storleken är zip-filens medlemmar, samma som mejlets bilagor, från första stund. Test i webbläsaren som läser talet före förhandsvisningen och jämför med antalet filer i svaret från förhandsvisningen.
b) Visa hur scripts/e2e_97_curl.py tog fram mejl_text.txt. Ger POST /api/mejl/forhandsvisa för en körning skapad med curl de onumrerade namnen är det ett fel i produkten: rätta det. Är det skriptet som bygger mejlet en egen väg: byt till förhandsvisningens väg. Test för fem kommuner: varje filnamn i mejlets text är en medlem i zip-filen, och raden om kundguide.pdf finns.

## K5 — utgåvans nummer (endast förslag)
- Nytt i scripts/backfill_dop_nummer.py: kolumnen kallrad (hela textraden i PDF-filen där numret står, plus nästa rad). Ett nummer som står på fler än ett dokument (olika sha12) blir AVVISAD med orsak delat_nummer, för alla rader som har det. Räkna om 'delar nummer med annat dokument' så att talet stämmer med csv-filen.
- Visa textraden för dokumenten a01add003ce3, 623229d91632, 164c15527e40, d4871550c9ad och fe9a38e60593. Kortar parsern av numret: rätta parserns funktion, med test mot den verkliga PDF-filen ur R2. Går numret inte att läsa säkert: AVVISAD med orsak osakert_nummer.
- Visa de femton första textraderna för de dokument som gav inget_nummer (tio rader i session 97). Ändra inte parsern för dem i den här sessionen, redovisa bara var numret står.
- Skriv output/e2e_97b/dop_nummer_forslag.csv. Visa antal per utfall, orsak och varumarke, och exakt N.

## K6 — riktiga körningar, utan utskick
- curl för fem kommuner som i session 97 (Contura i8 ur registret, invändig, inga uppladdade filer) till output/e2e_97b/{kod}/: zip.txt, kundguide.pdf, mejl_text.txt, observera.txt, dop_sha256.txt.
- Webbläsaren för 0115 och 0188 till output/e2e_97b/webb_{kod}/: resultatsida.png (före förhandsvisningen), forhandsvisning.png (efter), resultatsida_text.txt, kundguide.pdf, guide_lank.txt, mejl_text.txt, mejl_bilagor.txt, zip.txt. Tryck inte på Skicka.
- resultatsida_text.txt: märkets text, hela Observera-rutan, raden 'Prestandadeklaration eldstad', och texten under BILAGOR före och efter förhandsvisningen. Allt läst ur sidan.
Visa per kommun: cat observera.txt, raderna under BILAGOR i mejl_text.txt, guidens rader i steget 'Ladda upp handlingar' (pypdf), antal sidor. Visa per webbkörning: cat resultatsida_text.txt och ls -la. Saknas någon fil: STOPP.

## K7 — hela sviten
Var och en med egen utdata: pytest-slutrad med lokal server igång, python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py, python3 scripts/kontrollera_integritet.py.

## K8 — commits
Kod + push. Därefter CLAUDE.md och STATUS.md med commit 'docs: uppdatera CLAUDE.md och STATUS.md' + push. Ingen deploy.
