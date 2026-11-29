# Session 246 — Rättning av rivningsguiden från 244 (Claudes granskning av PNG-bilderna). Ingen deploy.

Claudes granskning av output/korningar/244/Guide_rivning_*_sida1.png (inom gränsen: rättning av fel; regel: inget namn, fält-id eller alternativ lånas eller hittas på). Underlag: docs/ref/rivning_etjanst_231.md. Ingen deploy, inga mejl, inga kommandon mot servern (inte heller läsande), mot Neon bara SELECT. Inget befintligt test ändras, tas bort eller skippas (inte heller 244:s). kundguide_layout.py ändras inte. Montörsflödet oförändrat. Eldstadens guide oförändrad.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under OX, OY, OZ, exakt de och inga andra.

## Regler
Läs CLAUDE.md, STATUS.md, output/korningar/244/rapport.md och docs/ref/rivning_etjanst_231.md först. All körning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Ren ASCII-Python/JS med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Använd aldrig ScheduleWakeup eller Monitor; avsluta ALDRIG turen medan något kör. Döda aldrig processer utanför Playwrights egen Chromium. Commit aldrig en annan sessions ändringar; smutsig arbetskatalog eller opushade commits som inte är sessionens egna: STOPP. Status OK bara när det prövats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. Commit och push utan fråga på main. Avsluta utan frågor.

## OX — baslinje
Kräv output/ko/244/KLAR. git switch main, git pull --ff-only, HEAD = origin/main (visa). Baslinje enligt CLAUDE.md. Skriv BASLINJE.

## OY — rättningar
1. Kommunnamnet i guidens rubrikrad skrivs med å/ä/ö ('Osteraker kommun' ska vara 'Österåker kommun'); hämtas från samma källa som eldstadens guide och rivningens handlingar (KOMMUNNAMN). Kontrollera alla fem.
2. Rubriken för lov: 'Så lämnar du in din ansökan om rivningslov' (inte 'din rivningslov'); för anmälan oförändrad 'Så lämnar du in din rivningsanmälan'. Undertexten 'Rivningslov'/'Rivningsanmälan' oförändrad.
3. Österåker steg 2: 231 visar att 'Rivningslov eller marklov' är ett val i kommunens e-tjänstkatalog, inte ett alternativ på en sida. Texten blir: 'Välj "Rivningslov eller marklov".' utan sidnamn. Täby och Norrtälje: kontrollera att texten bara använder det som står i 231 (radio 'Rivning' under 'Välj önskad åtgärd'); inga påhittade sidnamn.
4. Tabellen i steg 4: kolumnrubriken 'Fält i e-tjänsten' får bara användas där bilagefälten är kartlagda (Täby: Situationsplan, Fotografi, Rivningsplan, Övriga filtyper enligt 231). Täby: filer utan eget fält (kontrollplan, materialinventering) mappas till 'Övriga filtyper'. Övriga fyra kommuner: kolumnrubriken blir 'Handling' och ingressen 'Ladda upp filerna som bilagor i e-tjänsten:' — inga fältnamn.
5. Nya tester tests/test_guide_rivning_rattning_246.py: kommunnamn med å/ä/ö för alla fem; lovrubriken; Österåkers steg 2 utan sidnamn; 'Fält i e-tjänsten' bara för 0160; ingen fältbenämning i 0188/0115/0117/0162 som inte står i 231. Generera om de två guiderna från 244 och 0160 lov, visa sida 1 som PNG i output/korningar/246/ (läs och beskriv).
Nyckelord: Österåker.

## OZ — avslut
Hela sviten: starta 'bash scripts/k.sh bash -c "python3 -m pytest tests/ -q > /tmp/svit_246.log 2>&1"' med Bash-verktygets run_in_background, vänta med upprepade förgrundskommandon 'bash scripts/k.sh python3 -c "import time; time.sleep(500)"' följt av tail på loggen tills slutraden finns. Mål 0 fel. Commit med STATUS.md i SAMMA commit ('## ⏳ Session 246 ...' överst, 'Senast uppdaterad: 2026-10-22 (session 246)'); STATUS.md under 20000 byte; test_docs_storlek passerar. Push main. spegla_docs.py. Servern stoppad. granska.py --session 246 --bas <HEAD från OX> sist; rapporten även till output/korningar/246/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
