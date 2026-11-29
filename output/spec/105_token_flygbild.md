# Session 105 — Varför Lantmäteriet svarar 401 i produktion, token som förnyas rätt, fler nummerformat. Ingen deploy.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna V1–V8, exakt de och inga andra, med just det innehåll som står under varje beteckning här.

## Regler
- Läs CLAUDE.md och STATUS.md först, docs/ref/lantmateriet.md före V2 och docs/ref/produktregister_dop.md före V5. Hitta filer med grep.
- Python: ren ASCII i källkoden, med unicode-escapes för å, ä, ö. Enkla citattecken, inga kommentarer i try/except.
- All körning via bash scripts/k.sh. Rå utdata under varje beteckning, ordagrant ur logs/k.log. Skriv aldrig en platshållare i stället för utdata.
- Högst 60 rader per Write eller Edit.
- startklart/generators/kundguide_layout.py ändras inte.
- Inga riktiga mejl. Ingen deploy. Mot Neon endast SELECT. Mot R2 endast läsning. Inget skript körs med --apply.
- Mot servern och produktion görs bara det som står ordagrant under V2. Ingenting ändras på servern.
- En token, en nyckel eller en hemlighet skrivs aldrig ut, inte heller delar av den. Tillåtet: de åtta första tecknen i tokens sha256.
- Tester som bevisar en rättning får inte bygga på påhittade dictar. Befintliga tester ändras inte för att bli gröna.
- Skriv orsaken till ett fel bara när utdata visar den. Annars: 'orsaken är inte fastställd'.
- Kan en punkt inte göras: skriv EJ KÖRD med orsak. Hitta inte på utdata och byt inte ut punkten mot något annat.
- Gör inget utöver det som står här. Fel du upptäcker på vägen redovisas, de rättas inte.
- Commit och push görs utan fråga. Avsluta efter rapporten, utan frågor.

## Bakgrund (granskning av output/e2e_104/ efter session 104)
Godkänt: tre försök för flygbilden, bindestrecken i parsern, granskningssidan, hooken, scripts/e2e_prod.py, testerna för STATUS.md.
Två saker:
1. Flygbilden saknas i produktion för alla fem kommunerna. Loggen säger 'RasterioIOError: HTTP response code: 401'. Lokalt fungerar samma kod vid samma tid. Docker-bilden byggdes med samma lager som i session 99, då flygbilden fungerade i produktion. Skillnaden ligger alltså inte i biblioteken.
Arbetshypotes, inte fastställd: produktion och den lokala datorn använder samma nyckel hos Lantmäteriet. Token-tjänsten lämnar då ut samma token till båda, med den livslängd som återstår. Räknar koden med en fast livslängd från hämtningen, eller förnyar den inte efter ett 401, sitter serverprocessen kvar med en token som har gått ut. Containern startade 16:02 och felet sågs 16:17 och 16:37.
2. dop_textrader_rensade.txt visar sju dokument (19 rader i registret) där numret står i en form parsern inte läser: 'Nr. C620-C660 CPR-130608-SE-1', 'DoP F100eco.2ll-CPR-150221', 'DoP F 162-CPR-20130821 (Revision 1)', 'DoP F 163-CPR-20130821', 'DoP F200V2-F205V2-CPR-200325', 'No.  F230 - CPR-171101', 'No.  F370 Advance-CPR-160620'.

## V1 — baslinje
bash scripts/k.sh --ny git status, git log --oneline -3 (HEAD ska vara 75efa9b, annars STOPP), pytest-slutrad.

## V2 — orsaken till 401 (endast läsning)
a) Visa koden: hur token hämtas och sparas (startklart/api/auth.py och anropen i lantmateriet.py), hur länge den anses giltig, om svarets expires_in används, var token läggs i GDAL_HTTP_HEADERS, och vad som händer efter ett 401.
b) Fungerar flygbilden i produktion nu? Generera för 0160 LAHÄLL 12:9 mot https://startklart.ai som i session 104 (inget mejl), till output/e2e_105/prod_0160_fore/. Visa situationsplanens storlek och varningarna. Läs sedan loggen, exakt (sätt --since till tiden då körningen började):
ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since <tid> web 2>&1 | grep -i -E -B3 -A8 "ortofoto|flygbild|rasterio|vsicurl|token"'
c) Nytt skript scripts/diagnos_lm_token.py, endast läsande: hämtar en token med produktens egen funktion och miljövariabler, och skriver ut expires_in ur svaret, de åtta första tecknen i tokens sha256, klockslaget i UTC, och versionerna av Python, rasterio och GDAL. Det väntar fem sekunder och hämtar en gång till. Det skriver aldrig ut token. Kör det lokalt, och i containern utan deploy, exakt:
ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web python3 -' < scripts/diagnos_lm_token.py
Spara båda utskrifterna i output/e2e_105/token_lokalt.txt och output/e2e_105/token_prod.txt.
Redovisa: är sha256-början densamma lokalt och i produktion, är expires_in den återstående tiden (minskar den mellan de två hämtningarna, är den under 3600), och stämmer det koden gör i a) med det. Skriv slutsatsen bara om utdata bär den.

## V3 — token förnyas rätt
Gäller oavsett vad V2 visar, eftersom det är rätt beteende:
- En token anses giltig i den tid svarets expires_in anger, minus 60 sekunder. Ingen fast livslängd.
- Svarar Lantmäteriet 401 (i ett vanligt anrop eller genom GDAL): den sparade token kastas, en ny hämtas, och anropet görs om en gång. För flygbilden sker det inom de tre försöken från session 104, och GDAL:s sparade svar för adressen töms före nästa försök (visa hur).
- Varje förnyelse loggas med orsak, utan token.
Tester med ersatta svar och ersatt klocka: expires_in 120 ger ny hämtning efter 60 sekunder; 401 följt av 200 ger exakt en förnyelse och ett lyckat svar; 401 två gånger ger felet vidare.

## V4 — den skarpa körningen stoppar vid saknad flygbild
scripts/e2e_prod.py: finns varningen om att flygbilden inte kunde hämtas på resultatsidan avbryter skriptet före Skicka, med ett tydligt meddelande, och sparar ändå resultatsida.png och resultatsida_text.txt. Test för det.

## V5 — fler nummerformat (endast förslag)
Utökning av format A från session 102. Allt annat gäller oförändrat:
- Raden får också börja med 'No.'.
- Koden får också innehålla punkt och bindestreck.
- Före 'CPR' får det stå ett bindestreck med valfria mellanslag runt, eller ett mellanslag.
- Efter 'CPR-' får det stå åtta siffror (år, månad, dag) i stället för sex.
- Text efter numret på samma rad, som '(Revision 1)' eller 'rev 1', hör inte till numret.
- Numret lagras med '-CPR-' utan mellanslag runt, i övrigt som det står.
Tester mot de sju verkliga PDF-filerna ur R2 (f45a835ebd44, a355ba1ac070, 749b768090f1, 950bd43937bb, b0d4ddc3cb93, 65cdda425aeb, 8085b8008396): varje dokument ger ett nummer, och visa numret. Alla tester från session 102 och 104 är gröna utan ändring.
Kör python3 scripts/ratta_dop_nummer.py utan flaggor till output/e2e_105/ratta_dop_nummer.csv (förväntat 0 ERSATT, 0 RENSA, 0 GRANSKA: inget redan lagrat nummer får ändras av de nya reglerna) och python3 scripts/backfill_dop_nummer.py utan flaggor till output/e2e_105/dop_nummer_forslag.csv. Visa alla rader med FORSLAG och exakt N (förväntat ungefär 24). Visa kontroll 18.

## V6 — dokumenten
Följ 'Dokumentregler' i CLAUDE.md. I STATUS.md under 'Kända rester': skriv om raden om flygbilden efter vad V2 visade. Beskriv token-hanteringen i docs/ref/lantmateriet.md. Visa head -40 STATUS.md.

## V7 — hela sviten
Var och en med egen utdata: pytest-slutrad med lokal server igång (inget test får falla), python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py, python3 scripts/kontrollera_integritet.py.

## V8 — commits, spegling, städning
Kod + push. Därefter dokumenten med commit 'docs: uppdatera CLAUDE.md och STATUS.md' + push. Visa git show --stat HEAD. Sedan python3 scripts/spegla_docs.py, cat output/docs/git_log.txt och lsof -ti:8000, som ska vara tom. Ingen deploy.
