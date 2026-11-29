# Session 257 — Rivningens pilotruta (ny sista mening) och "Hämtar flygbild…" i rivningens karta. Ingen deploy.

Max 2026-10-23 (svar C och D, Godkänns): (C) rivningens pilotruta ska inte säga att installatören skapar anmälan; sista meningen blir "Du gör anmälan själv i kommunens e-tjänst med eget BankID." (D) laddningsindikator "Hämtar flygbild…" i rivningens kartsteg (flygbilden tar ca 5 s i produktion). Eldstadens och startsidans pilotrutor ändras INTE. Attefall (kbInitMap) ändras inte.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under QN, QO, QP, exakt de och inga andra.

## Regler
Läs CLAUDE.md, STATUS.md och docs/ref/ko.md först (specmallens regler gäller). All körning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Ren ASCII i JS/Python med unicode-escapes, enkla citattecken. Högst 60 rader per Write/Edit. Inget befintligt test ändras, tas bort eller skippas — faller ett befintligt test på grund av ändringen: STOPP för den punkten, redovisa testets namn och förväntan, ändra inte. Använd aldrig ScheduleWakeup eller Monitor; avsluta ALDRIG turen medan något kör. Döda aldrig processer utanför Playwrights egen Chromium. Stäng aldrig av TLS-verifiering. Radera inget. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Commit aldrig en annan sessions ändringar; smutsig arbetskatalog eller opushade commits som inte är sessionens egna: STOPP. Status OK bara när det prövats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. Commit och push utan fråga på main. Avsluta utan frågor.

## QN — baslinje
git switch main, git pull --ff-only, HEAD = origin/main (visa). Baslinje enligt CLAUDE.md. Skriv BASLINJE. Visa var rivningens pilottext sätts i dag (static/js/eldstad.js eldKundflodeSidtexter: rv-pilot-info kopierar eld-pilot-info) och var flygbilden hämtas (static/js/map.js _rvHamtaOrtofoto).

## QO — ändringar
(C) I eldKundflodeSidtexter: rivningens ruta får egen text = eldstadsrutans första två meningar oförändrade ("Du är en del av piloten för StartKlart. Under piloten tar vi fram alla handlingar som behövs till din anmälan, och du skickar själv in den till kommunen.") följt av "Du gör anmälan själv i kommunens e-tjänst med eget BankID." — inte meningen om ombud/installatör. Eldstadsrutan (eld-pilot-info) och startsidans ruta (pilot-info) ska ha exakt samma text som före sessionen (visa före/efter med Playwright).
(D) I _rvHamtaOrtofoto: visa en ruta ovanpå kartan (inne i #rv-map, z-index över Leaflet-panes, centrerad, liten snurra som Handlingar-snurran om en sådan CSS-klass finns, annars bara text) med texten "Hämtar flygbild…" innan fetch; dölj den när bilden lagts in (imageOverlay 'load') och även vid fel, tom svarskropp eller catch. Ingen ny feltext. Andra anrop till initMap (rvMapInit redan sann) visar ingen ruta.
Nya tester i tests/test_rivning_pilot_laddning_257.py: texten i rivningens ruta efter kundflöde (Playwright med mockad /api/mejl/status kundflode true), eldstadens ruta oförändrad, indikatorn syns medan /ortofoto är fördröjd (route som väntar 2 s) och är borta när bilden laddats, samt borta när /ortofoto svarar 500.
Skärmbilder (Playwright channel='chrome' mot localhost, wait_until='domcontentloaded'): output/korningar/257/pilot_rivning.png, laddning_0162.png (under fördröjningen), karta_0162.png (efter). Läs bilderna med Read och beskriv.
Nyckelord: BankID.

## QP — avslut
Hela sviten: starta 'nohup bash scripts/k.sh bash -c "python3 -m pytest tests/ -q > /tmp/svit_257.log 2>&1" > /dev/null 2>&1 & disown', vänta med upprepade förgrundskommandon 'bash scripts/k.sh python3 -c "import time; time.sleep(500)"' följt av tail på loggen tills slutraden finns. Mål 0 fel; ett test som faller redovisas med namn och isolerad omkörning (AVVIKELSE). Commit med STATUS.md i SAMMA commit ('## ⏳ Session 257 ...' överst, 'Senast uppdaterad: 2026-10-23 (session 257)'); STATUS.md under 20000 byte; test_docs_storlek passerar. Push main. spegla_docs.py. Servern stoppad. granska.py --session 257 --bas <HEAD från QN> sist; rapporten även till output/korningar/257/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
