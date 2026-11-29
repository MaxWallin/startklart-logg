# Session 255 — Tydligare byggnader på rivningens karta (flygbild). Ingen deploy.

Max 2026-10-23: "man ser inte byggnaderna tydligt på kartan efter kartbytet. Gör byggnaderna tydligare". Gäller kartsteget i rivningsflödet (static/js/map.js, initMap och selectBuilding) där bakgrunden sedan 236/238 är Lantmäteriets flygbild (L.imageOverlay). Byggnaderna ritas i dag grå (#475569/#64748B, fillOpacity 0.55, weight 2) och grannarnas byggnader ljusgrå — försvinner mot flygbilden. Bara utseendet ändras: ingen ändrad logik, inga nya steg, inga nya texter, attefall (kbInitMap) och fastighetsgränsen (röd streckad) oförändrade. Situationsplanen (PDF) ändras inte.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under QE, QF, QG, exakt de och inga andra.

## Regler
Läs CLAUDE.md, STATUS.md och docs/ref/ko.md först (specmallens regler gäller). All körning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Ren ASCII i JS med unicode-escapes, enkla citattecken. Högst 60 rader per Write/Edit. Inget befintligt test ändras, tas bort eller skippas. Använd aldrig ScheduleWakeup eller Monitor; avsluta ALDRIG turen medan något kör. Döda aldrig processer utanför Playwrights egen Chromium. Stäng aldrig av TLS-verifiering. Radera inget. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Commit aldrig en annan sessions ändringar; smutsig arbetskatalog eller opushade commits som inte är sessionens egna: STOPP. Status OK bara när det prövats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. Commit och push utan fråga på main. Avsluta utan frågor.

## QE — baslinje och före-bild
git switch main, git pull --ff-only, HEAD = origin/main (visa). Baslinje enligt CLAUDE.md. Skriv BASLINJE. Starta servern lokalt och ta en skärmbild av rivningens kartsteg för Danderyd MENJA 6 och Täby LAHÄLL 12:9 (Playwright channel='chrome', wait_until='domcontentloaded' + vänta på att flygbilden (img.leaflet-image-layer) laddats och att minst en byggnadspolygon finns) till output/korningar/255/fore_0162.png och fore_0160.png. Faller Chrome med ERR_TIMED_OUT även mot localhost: skriv det ordagrant, försök en gång till efter 60 s, sedan AVVIKELSE och fortsätt utan bilder.

## QF — ny stil
I static/js/map.js, en gemensam stilkonstant (t.ex. RV_STIL) som initMap, mouseover/mouseout och selectBuilding använder (i dag upprepas färgerna på fyra ställen):
- Byggnad på fastigheten (valbar): kontur gul '#FACC15' weight 3, fyllning '#FACC15' fillOpacity 0.25, och en vit halo under konturen (en extra L.polygon med color '#FFFFFF', weight 6, opacity 0.9, fill false, interactive false, ritad före den valbara polygonen) så att konturen syns på både mörk och ljus flygbild.
- Hover: kontur '#DC2626' weight 3, fyllning '#EF4444' fillOpacity 0.35.
- Vald: kontur '#DC2626' weight 4, fyllning '#EF4444' fillOpacity 0.45 (som i dag men tjockare).
- Grannarnas byggnader (inte på fastigheten): kontur vit '#FFFFFF' weight 1.5 opacity 0.9, fyllning '#FFFFFF' fillOpacity 0.12, interactive false.
Haloerna läggs i en egen lista (rvLayers.halo) så att rvLayers.bldgs fortfarande har exakt en polygon per byggnad i samma ordning som rvData.byggnader (selectBuilding och testerna räknar med det). Nya tester i tests/test_karta_byggnader_255.py: map.js innehåller stilkonstanten och färgerna ovan; Playwright-test att antalet byggnadspolygoner i rvLayers.bldgs = len(rvData.byggnader), att en valbar byggnad har stroke '#FACC15' och att klick ger '#DC2626'. Efter-bilder output/korningar/255/efter_0162.png, efter_0160.png och efter_0162_vald.png (en byggnad klickad). Läs bilderna själv och beskriv i rapporten om byggnaderna syns tydligt mot flygbilden.
Nyckelord: FACC15.

## QG — avslut
Hela sviten: starta 'nohup bash scripts/k.sh bash -c "python3 -m pytest tests/ -q > /tmp/svit_255.log 2>&1" > /dev/null 2>&1 & disown' (hooken spärrar run_in_background), vänta med upprepade förgrundskommandon 'bash scripts/k.sh python3 -c "import time; time.sleep(500)"' följt av tail på loggen tills slutraden finns. Mål 0 fel; ett test som faller redovisas med namn och isolerad omkörning (AVVIKELSE). Commit med STATUS.md i SAMMA commit ('## ⏳ Session 255 ...' överst, 'Senast uppdaterad: 2026-10-23 (session 255)'); STATUS.md under 20000 byte; test_docs_storlek passerar. Push main. spegla_docs.py. Servern stoppad. granska.py --session 255 --bas <HEAD från QE> sist; rapporten även till output/korningar/255/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
