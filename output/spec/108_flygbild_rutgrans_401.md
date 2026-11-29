# Session 108 — Flygbilden täcker hela kartan över rutgräns, 401-vägen prövad med ogiltig token, rättade dokument. Ingen deploy.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna Z1–Z6, exakt de och inga andra, med just det innehåll som står under varje beteckning här.

## Regler
- Läs CLAUDE.md och STATUS.md först, docs/ref/lantmateriet.md före Z2. Hitta filer med grep.
- Python: ren ASCII i källkoden, med unicode-escapes för å, ä, ö. Enkla citattecken, inga kommentarer i try/except.
- All körning via bash scripts/k.sh. Rå utdata under varje beteckning, ordagrant ur logs/k.log. Skriv aldrig en platshållare i stället för utdata.
- Högst 60 rader per Write eller Edit.
- startklart/generators/kundguide_layout.py ändras inte.
- Inga riktiga mejl. Ingen deploy. Ingen ssh. Ingenting körs mot produktion. Mot Neon endast SELECT. Mot R2 endast läsning. Inget skript körs med --apply.
- En token, en nyckel eller en hemlighet skrivs aldrig ut, inte heller delar av den, och läggs aldrig i en adress, en sökväg eller en loggrad.
- Tester som bevisar en rättning får inte bygga på påhittade dictar. Befintliga tester ändras inte för att bli gröna.
- Skriv orsaken till ett fel bara när utdata visar den. Annars: 'orsaken är inte fastställd'. Skriv 'OK' bara när det som skulle prövas faktiskt prövades.
- Kan en punkt inte göras: skriv EJ KÖRD med orsak. Hitta inte på utdata och byt inte ut punkten mot något annat.
- Gör inget utöver det som står här. Fel du upptäcker på vägen redovisas, de rättas inte.
- Commit och push görs utan fråga. Avsluta efter rapporten, utan frågor.

## Bakgrund (granskning av output/e2e_107/ efter session 107)
Godkänt: egen token per process (A giltig i 180 sekunder medan B och C hämtades), e2e_prod.py väljer kommun, flygbilden i produktion för Täby, Norrtälje och Österåker.
Tre fel:
1. Situationsplanen för 0188 MARUM 8:32 (output/e2e_107/prod_0188/paket.zip och lokalt_0188) har flygbild bara i vänstra halvan. Bilden slutar mitt i fastigheten, och kartan är avskuren åt höger: fastigheten ligger vid kartans kant i stället för i mitten. Bildens form i session 107 var (757, 375, 3), alltså hälften så bred som hög. Förmodad orsak, inte fastställd: fastigheten ligger på gränsen mellan två bildrutor och bara en läses.
2. Y4 i session 107 prövade aldrig 401-vägen. STEG3 gav 'ingen 401 inom 300s', så token var giltig när bilderna hämtades, och loggen har ingen rad med 'invaliderad'. Rapporten skrev ändå OK. Dessutom visade STEG1 att _clear_vsicurl_cache inte gör någonting när osgeo saknas.
3. STATUS.md säger under 'Nästa' att en skarp körning finns för Österåker och att Täby och Norrtälje kördes skarpt i session 107. Det är fel: session 107 skickade inget mejl. Skarp körning finns för Täby (96), Norrtälje (99) och Vallentuna (103). Den saknas för Danderyd och Österåker.

## Z1 — baslinje
bash scripts/k.sh --ny git status, git log --oneline -3 (HEAD ska vara 31df476, annars STOPP), pytest-slutrad. Visa innehållet i den ospårade filen scripts/w5_select_nummer.py. Läser den bara: ta med den i kod-commiten. Annars: lämna den och skriv varför.

## Z2 — flygbilden täcker hela kartan
a) Orsaken, endast läsning. Visa koden som väljer bildruta i sökningen och koden som bestämmer kartans utsnitt. Visa för MARUM 8:32: kartans utsnitt i SWEREF 99 TM, varje träff i sökningen (år, rutans utsnitt, filnamn utan adress), vilken som läses, och bildens utsnitt. Gör samma sak för LAHÄLL 12:9 som jämförelse. Skriv orsaken bara om utdata visar den.
b) Rättning:
- Kartans utsnitt bestäms av fastigheten, på samma sätt för alla fastigheter, och aldrig av bildens utsnitt.
- Alla bildrutor som skär kartans utsnitt läses och fogas ihop till en bild som täcker hela utsnittet. Senaste året används. Täcker det årets rutor inte hela utsnittet fylls resten med närmast äldre år.
- Varje ruta läses med samma token-hantering och samma försök som i dag.
- Loggraden '[ortofoto]' får med antal rutor och täckning (andel av kartans utsnitt som har bild, två decimaler).
- Saknas bild för en del av utsnittet även efter det: bilden används ändå, och täckningen syns i loggen. Ingen ny varning till användaren.
c) Bevis med riktiga data, inte ersatta svar: för var och en av LAHÄLL 12:9, MARUM 8:32, HACKSTA 1:14 och MARGRETELUND 13:4 visa antal rutor, täckning (ska vara minst 0,99), bildens form och tiden. Visa för MARUM 8:32 samma värden före rättningen (ur a).
d) Kör scripts/e2e_prod.py lokalt (http://localhost:8000, utan --skicka) för 0160, 0188, 0115 och 0117 till output/e2e_108/lokalt_{kod}/. Visa situationsplanens rad i zip.txt och Observera-raderna för varje. paket.zip ska ligga kvar i mapparna: bilderna granskas i chatten efteråt.
Enhetstester för sammanfogningen får använda små påhittade raster. De ersätter inte c.

## Z3 — 401-vägen genom GDAL, med en token som verkligen är ogiltig
Ändra scripts/diagnos_flygbild_401.py: steg 3 väntar inte längre på att token ska bli ogiltig. I stället läggs en ogiltig token in i processens TokenManager (en sträng som inte är en token, med giltighetstiden kvar), så att Lantmäteriet svarar 401 på riktigt. Därefter steg 4 som förut, men med HACKSTA 1:14 som den adress GDAL inte har sett. Lägg till efter varje hämtning i steg 4: är TokenManagers token nu en annan än den ogiltiga (ja eller nej, inget värde).
Kör lokalt, spara i output/e2e_108/flygbild_401_fore.txt och visa filen.
Godkänt: båda bilderna kommer, och loggen har '[token] invaliderad orsak=gdal_401' följt av '[token] fornyad'.
Kommer någon bild inte: rätta read_ortofoto och kör om till output/e2e_108/flygbild_401_efter.txt. Tillåtna åtgärder: pröva token med ett litet Range-anrop som förnyar vid 401 innan rasterio.open, och töm GDAL:s cache på ett sätt som fungerar utan osgeo.
Oavsett utfall: _clear_vsicurl_cache får inte finnas kvar som en funktion som inte gör någonting. Antingen tömmer den cachen (visa det i en verklig körning) eller så tas den och anropet bort, och texten i CLAUDE.md och docs/ref/lantmateriet.md om att cachen töms rättas.
Skriptet ska fortfarande gå att köra genom 'python3 -' i containern.

## Z4 — hela sviten
Var och en med egen utdata: pytest-slutrad med lokal server igång (inget test får falla), python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py, python3 scripts/kontrollera_integritet.py.

## Z5 — dokumenten
Följ 'Dokumentregler' i CLAUDE.md. STATUS.md:
- Session 108 överst.
- 'Nästa', punkt 2: skarp körning finns för Täby (session 96), Norrtälje (session 99) och Vallentuna (session 103). Saknas för Danderyd och Österåker. Session 107 nämns inte där.
- 'Kända rester': skriv om raden om flygbilden kort. Fastställt: en ny token för samma nyckel och samma scope gör den förra ogiltig; egen scope per process sedan session 107; det Z2 och Z3 visade. Lägg till en rad: session 107 är inte deployad, produktion kör 128ac36.
- I avsnittet om session 107: rätta raden om Y4 till det som faktiskt visades (token blev aldrig ogiltig, 401-vägen prövades inte).
docs/ref/lantmateriet.md: hur bildrutor väljs och fogas ihop, och det Z3 visade. Visa head -24 STATUS.md.

## Z6 — commits, spegling, städning
Kod + push. Därefter dokumenten med commit 'docs: uppdatera CLAUDE.md och STATUS.md' + push. Visa git show --stat HEAD och git status --short. Sedan python3 scripts/spegla_docs.py, cat output/docs/git_log.txt och lsof -ti:8000, som ska vara tom. Ingen deploy.
