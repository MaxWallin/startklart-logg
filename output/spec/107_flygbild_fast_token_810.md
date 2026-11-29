# Session 107 — Flygbilden håller: egen token per process, verkligt prov av 401-vägen, e2e_prod.py väljer kommun, Contura 810 Classic. Ingen deploy.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna Y1–Y9, exakt de och inga andra, med just det innehåll som står under varje beteckning här.

## Regler
- Läs CLAUDE.md och STATUS.md först, docs/ref/lantmateriet.md före Y3 och docs/ref/produktregister_dop.md före Y7. Hitta filer med grep.
- Python: ren ASCII i källkoden, med unicode-escapes för å, ä, ö. Enkla citattecken, inga kommentarer i try/except.
- All körning via bash scripts/k.sh. Rå utdata under varje beteckning, ordagrant ur logs/k.log. Skriv aldrig en platshållare i stället för utdata.
- Högst 60 rader per Write eller Edit.
- startklart/generators/kundguide_layout.py ändras inte.
- Inga riktiga mejl. Ingen deploy. Ingen ssh. Mot Neon endast SELECT. Mot R2 endast läsning. Inget skript körs med --apply.
- Mot produktion görs bara det som står under Y6: scripts/e2e_prod.py utan --skicka.
- En token, en nyckel eller en hemlighet skrivs aldrig ut, inte heller delar av den, och läggs aldrig i en adress, en sökväg eller en loggrad. Tillåtet: de åtta första tecknen i tokens sha256.
- Tester som bevisar en rättning får inte bygga på påhittade dictar. Befintliga tester ändras inte för att bli gröna.
- Skriv orsaken till ett fel bara när utdata visar den. Annars: 'orsaken är inte fastställd'.
- Kan en punkt inte göras: skriv EJ KÖRD med orsak. Hitta inte på utdata och byt inte ut punkten mot något annat.
- Gör inget utöver det som står här. Fel du upptäcker på vägen redovisas, de rättas inte.
- Commit och push görs utan fråga. Avsluta efter rapporten, utan frågor.

## Bakgrund (granskning av output/e2e_106/ och output/e2e_prod_106/ efter session 106)
Godkänt: deployen (128ac36), de 24 numren, flygbilden i produktion för Vallentuna (situationsplan 1 260 587 bytes, bilden granskad).
Fastställt: när en ny token hämtas för samma nyckel blir den förra ogiltig efter 30–120 sekunder.
Fyra saker återstår:
1. Rotorsaken finns kvar. Varje process som hämtar en token (webbprocessen, /health, skript på servern, den lokala datorn) gör de andras ogiltig. Produkten klarar sig i dag bara genom att försöka igen efter 401.
2. Vägen där GDAL får 401 är aldrig prövad på riktigt. I session 106 läkte en vanlig nedladdning token före flygbilden ('invaliderad orsak=manuell'). STEG7 i aterkallelse_*.txt läste dessutom flygbilden med en ogiltig token, vilket tyder på att GDAL:s cache inte tömdes eller att rubriken inte byttes.
3. scripts/e2e_prod.py väljer kommun med namn utan å, ä, ö ('Taby', 'Norrtalje', 'Osteraker'). Täby, Norrtälje och Österåker kunde därför inte köras.
4. Contura 810 och 810 Classic saknar nummer (delat_nummer). Max hittar ingen produkt som heter 810 Classic. Beslut: 810 Classic ska ha samma värden som 810.

## Y1 — baslinje
bash scripts/k.sh --ny git status, git log --oneline -3 (HEAD ska vara 2f348c7, annars STOPP), pytest-slutrad.

## Y2 — e2e_prod.py väljer kommun
Kommunen väljs på kommunkoden (alternativets value i listan), inte på namnet. Går det inte: visa varför, och hämta då namnet ur samma källa som sidan använder. Ingen egen namntabell i skriptet.
Test som läser listan ur den riktiga sidan (lokal server) och visar att alla fem koderna går att välja. Kör sedan skriptet lokalt utan --skicka för 0160, 0188 och 0117 till output/e2e_107/lokalt_{kod}/ och visa situationsplanens rad i zip.txt för varje.

## Y3 — egen token per process
a) Visa med grep alla ställen där en token hämtas: webbprocessen, /health, skript.
b) Nytt skript scripts/diagnos_lm_scope.py, endast läsande, inga argument, allt till stdout, körbart både lokalt och genom 'python3 -' i containern. Det prövar om token-tjänsten ger skilda tokens för skilda scope av formen 'device_<id>':
1. Token A med scope=device_<slump a>. Skriv sha8, expires_in och svarets scope-fält.
2. Tre anrop med A: 'Range: bytes=0-1023' mot flygbilden för LAHÄLL 12:9, samma mot fastighetsindelningens zip för 0160, och en sökning i stac-bild. Skriv statuskoderna.
3. Token B med scope=device_<slump b>, och en token C utan scope (som produkten gör i dag).
4. Samma tre anrop med A direkt, efter 60 sekunder och efter 180 sekunder. Skriv klockslag och statuskoder.
Kör lokalt, spara i output/e2e_107/scope_lokalt.txt och visa filen.
c) Bara om A ger 2xx i alla anrop hela vägen: TokenManager skickar scope=device_<id>, där id är de tolv första tecknen i sha256 av värdnamn, kolon och processens pid. Ingen ny miljövariabel. Loggraden '[token] fornyad' får scope med. Tester: två olika pid ger olika scope, samma process ger samma, och begäran till token-tjänsten innehåller scope.
Blir A ogiltig, eller ger något anrop 401 eller 403 från början: ändra ingenting i TokenManager och skriv vad utdata visar.

## Y4 — 401-vägen genom GDAL, prövad på riktigt
Nytt skript scripts/diagnos_flygbild_401.py, inga argument, allt till stdout, körbart både lokalt och genom 'python3 -' i containern. I en och samma process:
1. Skriv versionerna, om osgeo går att importera, och vad _clear_vsicurl_cache gör när den anropas (lyckades tömningen eller inte).
2. Hämta flygbilden för LAHÄLL 12:9 med samma funktion som /api/generate/eldstad använder. Skriv om bilden kom, dess form och tiden.
3. Gör processens sparade token ogiltig på riktigt: hämta en ny token direkt från token-tjänsten med samma scope som TokenManager använder, utan att TokenManager får veta det. Fråga sedan med den sparade token var femtonde sekund (Range-anrop mot flygbilden, inte genom TokenManager) tills svaret är 401, högst fem minuter. Skriv hur lång tid det tog.
4. Hämta flygbilden för LAHÄLL 12:9 igen med produktens funktion, och sedan för MARUM 8:32 (en adress GDAL inte har sett). Skriv för var och en: om bilden kom, tiden, och loggraderna med '[token]' och '[ortofoto]'.
Kör lokalt och spara i output/e2e_107/flygbild_401_fore.txt. Visa filen.
Kom båda bilderna i steg 4: ändra ingenting i produkten, och förklara STEG7 från session 106 med det utdata visar.
Kom någon bild inte: rätta read_ortofoto och kör om, till output/e2e_107/flygbild_401_efter.txt. Tillåtna åtgärder: pröva token med ett litet Range-anrop som förnyar vid 401 innan rasterio.open, och töm GDAL:s cache på ett sätt som fungerar utan osgeo. Visa i en verklig körning att tömningen sker. Båda bilderna ska komma i steg 4.

## Y5 — hela sviten
Var och en med egen utdata: pytest-slutrad med lokal server igång (inget test får falla), python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py, python3 scripts/kontrollera_integritet.py.

## Y6 — flygbilden i produktion för tre kommuner (inget mejl)
Görs efter Y3 och Y4, så att serverns sparade token med stor sannolikhet har blivit ogiltig av de lokala hämtningarna. Produktion kör 128ac36.
python3 scripts/e2e_prod.py mot https://startklart.ai utan --skicka för 0160 LAHÄLL 12:9, 0188 MARUM 8:32 och 0117 MARGRETELUND 13:4, till output/e2e_107/prod_{kod}/. Visa för varje: situationsplanens rad i zip.txt och Observera-raderna i resultatsida_text.txt.
Godkänt: situationsplanen är över 300 000 bytes och varningen om flygbilden finns inte. Avbryter skriptet för att flygbilden saknas är det ett resultat: redovisa det, kör inte om.

## Y7 — Contura 810 och 810 Classic (endast förslag)
a) Visa med SELECT de två raderna (produkt_id 6933380c-e10c-4f87-84c7-4710fedbab09 och 2d7d7e82-65c4-4f25-adaa-a3485bba0ef1): modell, en_standard, status, dokumentets sha256 och hela specs.
b) Jämför de två prestandadeklarationerna ur R2 (575850716ad5 och 7db1c37d0db4): antal sidor, och de textrader som skiljer. Skriv vilka modellnamn som står i vart dokument.
c) Nytt skript scripts/satt_varden_fran_modell.py med --fran och --till (produkt_id). Utan --apply läser det bara. Förslaget: raden --till får samma värde som --fran för varje nyckel i specs, och båda raderna får dop_nummer C810-CPR-251015, som parsern läser ur dokumentet för --fran. Modellnamn, sökord, status och dokument rörs inte.
- Skriv output/e2e_107/810_forslag.csv: produkt_id, modell, nyckel, varde_fore, varde_efter, atgard (LIKA, NY, ERSATT).
- --apply --bekrafta N skriver i en transaktion och avbryter om N inte är exakt antalet rader med NY eller ERSATT. Körs inte i den här sessionen.
- Tester med ersatt databas: utan --apply skrivs inget, fel N avbryter, nycklar utanför specs rörs inte.
d) Visa regeln för delat nummer i scripts/kontrollera_integritet.py och vad den ger om båda raderna har C810-CPR-251015 med var sitt dokument. Ändra inte regeln.
Visa hela 810_forslag.csv och exakt N.

## Y8 — dokumenten
Följ 'Dokumentregler' i CLAUDE.md. STATUS.md:
- Session 107 överst.
- Under 'Kommande utveckling', ny punkt: Lantmäteriets API:er uppdateras längre fram (fastighetsinformation och fastighetsgränser). Då skaffas också en egen nyckel för produktion, så att servern och utvecklingsdatorn inte delar nyckel.
- Under 'Kända rester': rätta raden om flygbilden. Giltighetstiden efter en ny token var ungefär 30 sekunder lokalt och ungefär två minuter i containern. Skriv vad Y3, Y4 och Y6 visade.
- Under 'Nästa': ta bort texten om felet i e2e_prod.py om Y2 är klar.
docs/ref/lantmateriet.md: det Y3 och Y4 visade, och inget som inte visades. Visa head -30 STATUS.md.

## Y9 — commits, spegling, städning
Kod + push. Därefter dokumenten med commit 'docs: uppdatera CLAUDE.md och STATUS.md' + push. Visa git show --stat HEAD. Sedan python3 scripts/spegla_docs.py, cat output/docs/git_log.txt och lsof -ti:8000, som ska vara tom. Ingen deploy.
