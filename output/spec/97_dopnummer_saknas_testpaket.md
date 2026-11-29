# Session 97 — Utgåvans nummer i registret, saknade handlingar ur en källa, riktiga testpaket för fem kommuner. Ingen deploy.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna H1–H7, exakt de och inga andra, med just det innehåll som står under varje beteckning här.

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

## Bakgrund (granskning av output/e2e_prod_96/ och output/e2e_95/)
1. Registrets rad för Contura i8 enligt EN 16510 saknar specs.dop_nummer. Datumet '2025-10-15' läses därför ur PDF-filen vid varje körning (session 95c).
2. resultatsida_text.txt från produktion visar under Observera: 'Fasadritning saknas — ...' och 'Prestandadeklaration skorsten saknas — ...'. Mejlet och guiden har raden 'Fasadritning: saknas', men säger ingenting om skorstenens prestandadeklaration. Varningen och bilagelistan har alltså olika källor.
3. zip_0188.txt, zip_0115.txt, zip_0162.txt och zip_0117.txt i output/e2e_95/ har filer på 46 bytes som Fasadritning och Prestandadeklaration_eldstad. Paketen är alltså inte riktiga.
4. Guiden för Täby (produktion) skriver 'Vikt på eldstaden: 100 kg'. Guiderna för 0115 och 0188 (curl) skriver 160 kg för samma modell.

## H1 — baslinje
bash scripts/k.sh --ny git status, git log --oneline -3 (HEAD ska vara 3714356, annars STOPP), pytest-slutrad (senast 1515 passed, 48 skipped).

## H2 — utgåvans nummer i registret (endast förslag, ingen skrivning)
a) SELECT: antal rader per typ, varumarke, en_standard och status, med och utan specs->>'dop_nummer'.
b) Visa med grep var godkännandet i admin.py (enkel väg och _spara_multimodell) skriver specs['dop_nummer']. Test för båda vägarna: en parsad prestandadeklaration med 'Nr Ci8-CPR-251015' ger dop_nummer i den specs som sparas. Tappar någon väg fältet: rätta där.
c) Nytt skript scripts/backfill_dop_nummer.py efter mönstret i scripts/hamta_saknad_vikt.py. Utan flagga gör det ingenting annat än läser.
- För varje rad utan dop_nummer: hämta radens prestandadeklaration ur R2, kontrollera sha256 mot dokument-raden, läs numret med parserns egen funktion (ingen ny regex i skriptet), räkna datum med extrahera_dop_datum.
- Skriv output/e2e_97/dop_nummer_forslag.csv: produkt_id, typ, varumarke, modell, en_standard, status, sha12, dop_nummer, dop_datum, utfall, orsak.
- utfall FORSLAG endast om: sha256 stämmer, PDF-filen ger exakt ett nummer, och datumet (när det går att räkna ut) ligger mellan 2013-07-01 och i dag. Annars AVVISAD med orsak: dokument_saknas, sha_mismatch, inget_nummer, flera_nummer, datum_orimligt.
- Ett befintligt dop_nummer skrivs aldrig över.
- --apply --bekrafta N skriver endast specs.dop_nummer för FORSLAG-rader, i en transaktion, och avbryter om N inte är exakt antalet. Körs inte i den här sessionen.
- Tester med mockad databas och lagring: utan --apply skrivs inget, fel N avbryter, befintligt värde skrivs inte över, flera_nummer blir AVVISAD.
Visa: antal per utfall och orsak, raden för Contura i8 enligt EN 16510 (förväntat Ci8-CPR-251015 och 2025-10-15), hur många FORSLAG som delar nummer med en rad som har ett annat dokument (så som kontrollera_integritet.py räknar kollisioner), och exakt N för en senare --apply.

## H3 — saknade handlingar ur en källa
Följ kedjan innan du ändrar något, och visa varje led:
a) Var routen skapar varningarna 'Fasadritning saknas' och 'Prestandadeklaration skorsten saknas'.
b) Var mejlet och guiden får sina 'saknas'-rader (upload_rader).
c) För var och en av 0160, 0188, 0115, 0162, 0117: vad kommunens data (kommunkrav.py och data/byggr/{kod}.json) säger om skorstenens prestandadeklaration vid ny rökkanal, med källa. Saknas belägg: skriv det, hitta inte på ett krav.
Regel:
- En funktion i startklart/mejl/upload.py avgör vilka handlingar som saknas. Den returnerar per handling: nyckel, etikett och nivå ('kravs' eller 'valfri'). Nivån kommer ur kommunens data, inte ur text i routen eller i JavaScript.
- 'kravs': visas i Observera på resultatsidan och som 'saknas'-rad i mejlet och i guiden, med samma etikett på alla tre ställen.
- 'valfri': visas endast på resultatsidan, i Observera, och raden börjar med 'Valfritt:'. Visas inte för kunden.
- Varningar som inte gäller en saknad handling (till exempel saknad flygbild) ändras inte.
Test för fem kommuner gånger tre rökkanaltyper, genom routen med TestClient: mängden 'kravs' är lika med mejlets 'saknas'-rader, guidens 'saknas'-rader och Observera-raderna utan 'Valfritt:'. Testet ska falla om någon av dem går isär.
Övrigt innehåll i guiden och mejlet ändras inte.

## H4 — riktiga paket för fem kommuner (curl)
scripts/e2e_97_curl.py efter scripts/e2e_95_curl.py, samma fastigheter (config/testfastigheter.csv).
- Hämta produkt_id för Contura i8 ur GET /api/produkter/eldstad/modeller?varumarke=Contura och skicka produkt_id. Ladda inte upp någon prestandadeklaration, fasadritning eller annan fil. Rökkanal: invändig.
- Skriptet stoppar med fel om någon zip-medlem är under 1000 bytes eller inte börjar med %PDF.
- Spara per kommun i output/e2e_97/{kod}/: zip.txt, kundguide.pdf, mejl_text.txt (samma väg som förhandsvisningen, inget utskick), observera.txt (varningarna i svaret från generate), dop_sha256.txt.
Visa per kommun: cat zip.txt, cat observera.txt, raderna med 'saknas' i mejl_text.txt, guidens rader i steget 'Ladda upp handlingar' (pypdf), guidens tre första textrader, antal sidor, cat dop_sha256.txt (förväntat bfacc2c5223b... för alla fem).

## H5 — riktig körning i webbläsaren, utan utskick
scripts/e2e_97.py efter scripts/e2e_95c.py, med kommun som argument. Kör två gånger: 0188 MARUM 8:32 och 0160 LAHÄLL 12:9. Contura i8 vald i gränssnittet, rökkanal invändig, kund 'Anna Andersson' info@startklart.ai, montör 'Test Montör', 070-000 00 00, info@startklart.ai, firma 'Testfirma'. Tryck inte på Skicka.
- Spara i output/e2e_97/webb_{kod}/: resultatsida.png (sidhuvudet icke-fast via page.add_style_tag), resultatsida_text.txt, kundguide.pdf, guide_lank.txt, mejl_text.txt, mejl_bilagor.txt, zip.txt.
- resultatsida_text.txt: märkets text, hela Observera-rutan och hela raden 'Prestandadeklaration eldstad', lästa ur sidan i webbläsaren.
- Vikten: visa med SELECT registrets vikt_kg för Contura i8 (alla en_standard) och guidens rad om vikt i båda körningarna. Redovisa var guidens värde kommer ifrån. Skiljer det sig från registret: skriv AVVIKELSE. Rätta inte i den här sessionen.
Visa per körning: cat resultatsida_text.txt, cat guide_lank.txt, cat zip.txt, raderna med 'saknas' i mejl_text.txt, ls -la på mappen. Saknas någon fil: STOPP.

## H6 — hela sviten
Var och en med egen utdata: pytest-slutrad med lokal server igång, python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py, python3 scripts/kontrollera_integritet.py (läser endast).

## H7 — commits
Kod + push. Därefter CLAUDE.md och STATUS.md med commit 'docs: uppdatera CLAUDE.md och STATUS.md' + push. Ingen deploy.
