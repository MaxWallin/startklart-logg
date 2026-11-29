# Session 236 — Rivningsflödet: samma karta som eldstadsflödet (bort med OpenStreetMap). Ingen deploy.

Max beslut 2026-10-21 10:10: rivningsflödet ska använda samma karta som eldstadsflödet. Grundprincip (Max 2026-10-21): återanvänd så mycket som möjligt mellan flödena — ingen egen kartlösning för rivning. Bakgrund: static/js/map.js (rivning) laddar tile.openstreetmap.org, vilket bryter produktregeln 'OpenStreetMap/Overpass används inte' och gav networkidle-timeouts i testerna (233). Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Inget befintligt test ändras, tas bort eller skippas (233:s conftest-ändring får stå kvar men får inte längre behövas för rivningen). Eldstadsflödet och montörsflödet ska bete sig exakt som förut.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under NI, NJ, NK, NL, exakt de och inga andra.

## Regler
Läs CLAUDE.md, STATUS.md, docs/ref/rivning_vs_eldstad_224.md, docs/ref/lantmateriet.md och output/korningar/233/rapport.md först. All körning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Ren ASCII-Python/JS med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Inga nya externa kartkällor, inga nya nycklar eller avtal; bara det eldstadsflödet redan använder. VÄNTA PÅ SVITEN SÅ HÄR: starta 'bash scripts/k.sh bash -c "python3 -m pytest tests/ -q > /tmp/svit_236.log 2>&1"' med Bash-verktygets run_in_background, vänta sedan med upprepade förgrundskommandon 'bash scripts/k.sh python3 -c "import time; time.sleep(500)"' följt av tail på loggen tills slutraden finns. Använd aldrig ScheduleWakeup eller Monitor; avsluta ALDRIG turen medan något kör. Döda aldrig processer utanför Playwrights egen Chromium (sökväg med ms-playwright); Google Chrome och Claude-appen rörs aldrig. Commit aldrig en annan sessions ändringar; smutsig arbetskatalog eller opushade commits som inte är sessionens egna: STOPP. Status OK bara när det prövats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. Commit och push utan fråga på main. Avsluta utan frågor.

## NI — baslinje och kartläggning
Kräv output/ko/235/KLAR (annars STOPP, bara NL). git switch main, git pull --ff-only, HEAD = origin/main (visa). Baslinje enligt CLAUDE.md. Visa: (a) hur eldstadsflödet visar kartan (fil, funktion, endpoint/kartkälla, bibliotek, hur fastighetsgränsen ritas), (b) hur rivningsflödet gör i dag (static/js/map.js m.fl.), (c) grep i hela repot efter 'openstreetmap', 'osm', 'overpass', 'nominatim' (alla träffar). Skriv BASLINJE.

## NJ — byte
Rivningsflödet använder eldstadens kartkomponent och kartkälla: gemensam funktion/fil (flytta till en delad modul om det behövs så att båda flödena anropar samma kod), samma utseende och samma sätt att rita fastigheten och peka ut byggnaden. Ta bort all OpenStreetMap-användning i rivning. Övriga OSM-träffar från NI som inte hör till rivning: lista, ändra inte. Cache-buster för ändrade JS-filer. Nya tester tests/test_rivning_karta_236.py: ingen sida i appen (statiska filer och mallar) innehåller 'openstreetmap'; rivningens karta anropar samma funktion/källa som eldstadens; Playwright: rivningsflödets kartsteg laddar till networkidle utan conftest-undantaget för OSM (visa att det prövats).
Nyckelord: openstreetmap.

## NK — kontroll i webbläsaren
Starta servern. Skärmbild av kartsteget i rivning (Österåker 0117 MARGRETELUND 13:4) och i eldstad (samma fastighet), desktop och mobil (390x844), i output/korningar/236/. Läs bilderna och beskriv att kartorna ser likadana ut och att fastigheten syns. Gå vidare i rivningsflödet till nedladdningen (zip skapas). Stoppa servern.
Nyckelord: skärmbild.

## NL — avslut
Hela sviten enligt Regler; mål 0 fel, eller endast fel som också faller på HEAD från NI (visa). Commit med STATUS.md i SAMMA commit ('## ⏳ Session 236 ...' överst, 'Senast uppdaterad: 2026-10-21 (session 236)'); STATUS.md under 20000 byte; test_docs_storlek passerar. Push main. spegla_docs.py. Servern stoppad. granska.py --session 236 --bas <HEAD från NI> sist; rapporten även till output/korningar/236/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
