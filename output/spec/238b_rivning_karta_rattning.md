# Session 238 — Rivningsflödet: rättning av kartsteget efter 236 (delad ortofotofil, dubbla zoomknappar, flygbilden täcker inte kartan). Ingen deploy. (Version b: ersätter 238_rivning_karta_rattning.md.)

Claudes granskning av 236:s skärmbild output/korningar/236/rivning_karta_desktop.png (inom gränsen: rättning av fel): kartsteget visar Lantmäteriets ortofoto och fastighetsgränsen, men (1) två uppsättningar zoomknappar (uppe till vänster och uppe till höger) och (2) flygbilden täcker bara en ruta i mitten; resten av kartytan är grå. (3) ALLVARLIGAST: GET /ortofoto svarar med en och samma fil för alla, {"image":"/files/_ortofoto.png", ...} — två kunder samtidigt skriver över varandras flygbild och kan se en annan kunds fastighet. Grundprincip (Max 2026-10-21): återanvänd eldstadsflödets kod — rätta i den gemensamma kartkoden, inte med en rivningsvariant. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Inget befintligt test ändras, tas bort eller skippas. Eldstadsflödet och montörsflödet ska bete sig som förut.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under NQ, NR, NS, NT, exakt de och inga andra.

## Regler
Läs CLAUDE.md, STATUS.md och output/korningar/236/rapport.md och 237/rapport.md först. All körning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Ren ASCII-Python/JS med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Ingen ny kartkälla, inga nya nycklar. VÄNTA PÅ SVITEN SÅ HÄR: starta 'bash scripts/k.sh bash -c "python3 -m pytest tests/ -q > /tmp/svit_238.log 2>&1"' med Bash-verktygets run_in_background, vänta sedan med upprepade förgrundskommandon 'bash scripts/k.sh python3 -c "import time; time.sleep(500)"' följt av tail på loggen tills slutraden finns. Använd aldrig ScheduleWakeup eller Monitor; avsluta ALDRIG turen medan något kör. Döda aldrig processer utanför Playwrights egen Chromium. Commit aldrig en annan sessions ändringar; smutsig arbetskatalog eller opushade commits som inte är sessionens egna: STOPP. Status OK bara när det prövats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. Commit och push utan fråga på main. Avsluta utan frågor.

## NQ — baslinje
Kräv output/ko/237/KLAR (annars STOPP, bara NT). git switch main, git pull --ff-only, HEAD = origin/main (visa). Baslinje enligt CLAUDE.md. Visa var zoomkontrollerna skapas (båda) och hur flygbilden läggs in (källa, bbox/upplösning, lager). Är felen redan rättade (skärmbild bevisar): skriv det och gå till NT. Skriv BASLINJE.

## NR — rättning
- /ortofoto: unik fil per förfrågan eller per fastighet (t.ex. i en katalog med slumpat namn som eldstadens projektmappar, eller fastighetsnyckel + hash), aldrig ett delat filnamn; ingen ?t=-cache-buster behövs för att dölja det. Samma källa/funktion som eldstaden (fetch_ortofoto). Ingen kunduppgift i filnamnet utöver fastighetsbeteckningen. Test: två samtidiga anrop för olika fastigheter ger olika filer med olika innehåll. Visa i NQ alla anropare av /ortofoto och av den delade filen (även eldstad och attefall) och om eldstadens generate skriver till en delad fil; rätta alla anropare på samma sätt.
- Exakt en uppsättning zoomknappar.
- Flygbilden täcker hela den synliga kartytan när steget öppnas, desktop (1280 bred) och mobil (390x844): hämta bilden för ett område som minst motsvarar kartytan (samma funktion som eldstaden, större bbox vid behov) och/eller begränsa vyn (fitBounds + maxBounds + minZoom) så att inget grått syns vid start eller vid utzoomning till minsta tillåtna nivå.
- Nya tester tests/test_rivning_karta_238.py (Playwright): antal element '.leaflet-control-zoom' = 1; vid start täcker flygbildslagret kartcontainerns hela yta (jämför getBoundingClientRect), desktop och mobil.
Nyckelord: zoom.


## NS — kontroll i webbläsaren
Starta servern. Skärmbilder av rivningens kartsteg för Österåker 0117 MARGRETELUND 13:4 och Danderyd 0162 MENJA 6, desktop och mobil, före och efter utzoomning till minsta nivå, i output/korningar/238/. Läs bilderna och beskriv: en zoomkontroll, inget grått, fastighetsgränsen syns, klick på byggnad fungerar. Stoppa servern.
Nyckelord: skärmbild.

## NT — avslut
Hela sviten enligt Regler; mål 0 fel, eller endast fel som också faller på HEAD från NQ (visa). Commit med STATUS.md i SAMMA commit ('## ⏳ Session 238 ...' överst, 'Senast uppdaterad: 2026-10-21 (session 238)'); STATUS.md under 20000 byte; test_docs_storlek passerar. Push main. spegla_docs.py. Servern stoppad. granska.py --session 238 --bas <HEAD från NQ> sist; rapporten även till output/korningar/238/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
