# Session 106 — Deploy, flygbilden i produktion, 24 nummer i registret, skarp körning för Österåker.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna W1–W8, exakt de och inga andra, med just det innehåll som står under varje beteckning här.

## Regler
- Läs CLAUDE.md och STATUS.md först, docs/ref/lantmateriet.md före W2. Hitta filer med grep.
- Python: ren ASCII i källkoden, med unicode-escapes för å, ä, ö. Enkla citattecken, inga kommentarer i try/except.
- All körning via bash scripts/k.sh. Rå utdata under varje beteckning, ordagrant ur logs/k.log. Skriv aldrig en platshållare i stället för utdata.
- Högst 60 rader per Write eller Edit.
- Den enda kod som skrivs är scripts/diagnos_lm_aterkallelse.py (W2). Ingen annan kod ändras. startklart/generators/kundguide_layout.py ändras inte.
- Mot servern, databasen och produktion körs bara de kommandon som står ordagrant i prompten, och bara under den beteckning de står vid. Läsande SELECT mot Neon är tillåtet.
- Exakt ett mejl skickas, i W6, till exakt info@startklart.ai. Misslyckas det görs inget nytt försök.
- En token, en nyckel eller en hemlighet skrivs aldrig ut, inte heller delar av den. Tillåtet: de åtta första tecknen i tokens sha256, tokens längd och antalet punkter i den.
- Hittas ett fel under deploy eller körning: redovisa det och föreslå. Rätta inte, och deploya inte om.
- Skriv orsaken till ett fel bara när utdata visar den. Annars: 'orsaken är inte fastställd'.
- Kan en punkt inte göras: skriv EJ KÖRD med orsak. Hitta inte på utdata och byt inte ut punkten mot något annat.
- Commit och push görs utan fråga. Avsluta efter rapporten, utan frågor.

## Bakgrund (granskning av output/e2e_105/ efter session 105)
Godkänt: token-förnyelsen efter 401, stoppet i scripts/e2e_prod.py, de nya nummerformaten (24 FORSLAG, 0 ERSATT, 0 RENSA, 0 GRANSKA).
Kvar: flygbilden saknas i produktion och orsaken är inte fastställd. Två iakttagelser ur session 105:
1. Token-tjänsten gav en ny token vid varje hämtning (fyra hämtningar, fyra olika sha8, expires_in 3600 varje gång).
2. Mätningen gjordes i fel ordning: fyra nya tokens hämtades 15:15:13–15:15:34 UTC, och produktionskörningen gjordes 15:16. Serverprocessen använde då en token den hade sparat tidigare.
Ny arbetshypotes, inte fastställd: när en ny token hämtas för samma nyckel blir den förra ogiltig. Då gör varje hämtning lokalt, eller i en annan process på servern, serverprocessens sparade token ogiltig tills den går ut. Rättningen från session 105 (ny token och ett nytt försök efter 401) skulle i så fall räcka. W2 och W4 prövar det.

## W1 — baslinje
bash scripts/k.sh --ny git status, git log --oneline -3 (HEAD ska vara 916a086, annars STOPP). git diff --stat 45ac5cf..HEAD för migrations/, requirements.txt, Dockerfile, .dockerignore, docker-compose.yml och startklart/config.py: finns en ny migration eller en ny miljövariabel: STOPP. Pytest-slutrad med lokal server igång.

## W2 — blir en token ogiltig när en ny hämtas? (lokalt, endast läsning)
Nytt skript scripts/diagnos_lm_aterkallelse.py. Det tar inga argument, skriver inga filer och skriver allt till stdout, så att det går att köra både lokalt och genom 'python3 -' i containern. Körningen tar ungefär tre minuter. Stegen:
1. Skriv versionerna av Python, rasterio och GDAL och klockslaget i UTC.
2. Ta fram adressen till den flygbild read_ortofoto öppnar för LAHÄLL 12:9 i Täby, med produktens egna funktioner. Skriv bara värdnamnet och filändelsen.
3. Hämta token A direkt från token-tjänsten, inte genom det TokenManager har sparat. Skriv sha8, längd och antal punkter.
4. GET mot adressen med 'Range: bytes=0-1023' och token A, utan att följa omdirigeringar. Skriv statuskoden och, vid 3xx, värdnamnet i Location. Gör sedan samma anrop med omdirigeringar påslagna och skriv den slutliga statuskoden.
5. Hämta token B. Gör anropet i 4 med token A direkt, efter 30 sekunder och efter 120 sekunder. Gör det sedan med token B. Skriv klockslag och statuskod för varje anrop.
6. Töm GDAL:s vsicurl-cache. Öppna adressen med rasterio på exakt samma sätt som read_ortofoto, med samma miljövariabler, med token B, och läs ett fönster på 16 gånger 16 bildpunkter. Skriv OK och fönstrets form, eller felklass och felmeddelande.
7. Töm cachen igen och gör samma sak med token A.
Kör lokalt och spara utskriften i output/e2e_106/aterkallelse_lokalt.txt. Visa filen.
Redovisa:
- Ger A 200 före B och 401 efter B: en ny token gör den förra ogiltig.
- Ger A 200 hela vägen: en ny token gör inte den förra ogiltig, och orsaken till felet är en annan.
- Något annat: skriv vad utdata visar och 'orsaken är inte fastställd'.
Commit av skriptet + push före W3. Visa git log --oneline -1. Det är den commiten som deployas.

## W3 — deploy
Kör de tre kommandona under W3 i prompten, i ordning. Visa serverns HEAD före och efter (efter ska vara commiten från W2), /health (ska ge 200 med 'migrations: ok' inom två minuter, annars: visa de 60 sista loggraderna och STOPP), utdata från migrate.py --dry-run, och antalet rader med ERROR eller Traceback i loggen sedan starten.

## W4 — flygbilden i produktion (inget mejl)
Fastigheterna står i config/testfastigheter.csv. Varje körning görs med scripts/e2e_prod.py mot https://startklart.ai, utan --skicka, till en egen mapp under output/e2e_prod_106/. Att skriptet avbryter för att flygbilden saknas är ett resultat, inte ett fel i körningen.
a) 0160 LAHÄLL 12:9 direkt efter deploy, till output/e2e_prod_106/0160_a/.
b) Kör diagnosskriptet i containern med kommandot under W4 i prompten. Spara utskriften i output/e2e_106/aterkallelse_prod.txt och visa den.
c) 0160 LAHÄLL 12:9 en gång till, direkt efter b, till output/e2e_prod_106/0160_c/.
d) 0188 MARUM 8:32, 0115 HACKSTA 1:14, 0162 MENJA 6 och 0117 MARGRETELUND 13:4, till output/e2e_prod_106/{kod}/.
Visa för varje körning: situationsplanens rad i zip.txt, Observera-raderna i resultatsida_text.txt, och loggen från servern för körningens tid med logg-kommandot under W4 i prompten.
Godkänt för en kommun: situationsplanen är över 300 000 bytes och varningen om flygbilden finns inte. 0162 har ingen situationsplan och bedöms inte.
Redovisa särskilt för c: finns raderna '[token] invaliderad orsak=gdal_401' och '[token] fornyad' i loggen, och kom flygbilden med? Det visar om rättningen från session 105 gör sitt jobb när serverns token har blivit ogiltig.
Jämför steg 6 i aterkallelse_prod.txt med steg 6 i aterkallelse_lokalt.txt: läser GDAL flygbilden med en ny token i containern?
Skriv en slutsats om orsaken bara om W2 och W4 tillsammans bär den.

## W5 — 24 nummer i registret
a) python3 scripts/backfill_dop_nummer.py utan flaggor, till output/e2e_prod_106/dop_nummer_forslag.csv. Raderna med FORSLAG ska vara exakt de 24 i output/e2e_105/dop_nummer_forslag.csv (samma produkt_id, sha12 och dop_nummer). Visa jämförelsen. Skiljer något: STOPP för W5.
b) SELECT för de 24 produkt_id: id, varumarke, modell och specs->>'dop_nummer', till output/e2e_prod_106/nummer_fore.csv. Alla 24 ska sakna nummer, annars STOPP för W5.
c) Kör kommandot under W5 i prompten. Visa hela utskriften.
d) Samma SELECT till output/e2e_prod_106/nummer_efter.csv: 24 med nummer. Visa filen.
e) python3 scripts/backfill_dop_nummer.py utan flaggor igen: 0 FORSLAG, och 2 AVVISAD med delat_nummer (Contura 810 och 810 Classic). python3 scripts/kontrollera_integritet.py: visa kontroll 18 och slutraden.

## W6 — skarp körning, Österåker
Görs bara om 0117 är godkänd i W4. Annars: EJ KÖRD, flygbilden saknas.
Före körningen: visa med grep vilken mottagaradress scripts/e2e_prod.py använder. Är den inte exakt info@startklart.ai: STOPP.
Kör kommandot under W6 i prompten, en gång.
Visa: cat resultatsida_text.txt, cat mejl_bilagor.txt, cat zip.txt, raderna med 'saknas' i mejl_text.txt, svar.json utan personuppgifter (kopia_status och antal bilagor), raden i mejl_utskick för körningens run_id (status, maskerad mottagare, antal bilagor), ls -la på mappen, och knappens text efter utskicket.

## W7 — dokumenten
Följ 'Dokumentregler' i CLAUDE.md. STATUS.md: session 106 överst. Under 'Kända rester': skriv om raden om flygbilden efter vad W2 och W4 visade, och ta bort raden om att servern står på 45ac5cf. Under 'Nästa': skriv vilka kommuner som har en skarp körning. CLAUDE.md: raden 'Produktion kör commit ...' uppdateras med den deployade commiten och det W6 visade. docs/ref/lantmateriet.md: skriv det W2 och W4 visade om tokens, och inget som inte visades.
Commit 'docs: uppdatera CLAUDE.md och STATUS.md' + push. Kör sedan kommandot under W7 i prompten, så att servern har samma commit som origin. Bilden byggs inte om.

## W8 — avslut
Var och en med egen utdata: python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py, python3 scripts/kontrollera_integritet.py. Sedan python3 scripts/spegla_docs.py, cat output/docs/git_log.txt och lsof -ti:8000, som ska vara tom.
