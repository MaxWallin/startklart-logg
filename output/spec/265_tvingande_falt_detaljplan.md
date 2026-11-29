# Session 265 — Tvingande fält i eldstadsflödet och detaljplanrutan bara vid utanpåliggande skorsten (Max punkt 8 och 2). Ingen deploy.

Max 2026-10-24 ca 12:00 bad om nio justeringar; frågor besvarade 12:05 (detaljplan: eldstad bara vid fasad; bara PDF: Godkänns; antal våningar = eldstadsflödet; teständringar Godkänns; ordning 264-267). Max ser bilderna och beslutar om deploy efteråt.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under RV, RW, RX, RY, exakt de och inga andra.

## Regler
Läs CLAUDE.md, STATUS.md och docs/ref/ko.md först (specmallens regler gäller). All körning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Ren ASCII i JS/Python med unicode-escapes, enkla citattecken, inga kommentarer i try/except. Högst 60 rader per Write/Edit. Arbeta på main (git pull --ff-only först). Rör inte grenen gra/2026-10-24 och inte kartstegets bakgrund/byggnadsstil i static/js/map.js (session 263). Teständringar: Max Godkänns 2026-10-24 12:05 — befintliga testrader som kontrollerar JUST det gamla beteendet i den här specens punkter får ändras; visa hela diffen per testfil i rapporten med punktnummer. Alla andra tester orörda, inga skip. Montörsflödet (KUNDFLODE=0), kundguide_layout.py och data/byggr/*.json orörda. GRUNDPRINCIP: återanvänd samma komponent i eldstad och rivning. Använd aldrig ScheduleWakeup eller Monitor; avsluta ALDRIG turen medan något kör. Döda aldrig processer utanför Playwrights egen Chromium. Stäng aldrig av TLS-verifiering. Radera inget. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. Status OK bara när det prövats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. Commit och push utan fråga på main. Avsluta utan frågor.
Skärmbilder: Playwright channel='chrome' mot localhost, wait_until='domcontentloaded', dator 1280x900 och iPhone 390x844 (device_scale_factor 3, is_mobile True); läs varje bild med Read och beskriv.

## RV — baslinje
Kräv output/ko/264/KLAR. git switch main, git pull --ff-only, HEAD = origin/main (visa). Baslinje enligt CLAUDE.md. Skärmbilder FÖRE av de berörda stegen till output/korningar/265/fore_*.png. Skriv BASLINJE.

## RW — tvingande fält
Punkt 8: i eldstadsflödet är Tillverkare, Modell, Konstruktion och Förbränningsluft obligatoriska. Knappen Nästa på det steget går inte vidare förrän de är ifyllda: markera fälten med röd ram och kort text 'Fyll i …' under fältet, scrolla till första felet. Samma mönster som befintlig validering i flödet (återanvänd). Kontrollera också att det inte går att nå sista sidan via stegmätaren/länkar eller direkt anrop av steg-funktionen utan fälten. Playwright-bevis: tomma fält → stannar på steget (visa felrutor), ifyllda → går vidare. Lista vilka andra fält som redan är tvingande. Nyckelord: Nästa.

## RX — detaljplan
Punkt 2 (Max beslut 2026-10-24: 'Eldstad bara vid fasad'): i eldstadsflödet visas rutan/frågan 'inom detaljplan' BARA när rökkanalen är utanpåliggande (fasaden påverkas). Annars dold och skickas inte som ett krav på användaren (resolver.py får samma resultat som när frågan inte är relevant; visa vad resolver.py gör med värdet i dag, rad ca 90-109, och att utfallet för invändig/befintlig inte ändras). Rivningsflödet oförändrat (frågan visas alltid där). Playwright-bevis för invändig, befintlig, utanpåliggande. Nyckelord: detaljplan.

## RY — avslut
Hela sviten: starta 'nohup bash scripts/k.sh bash -c "python3 -m pytest tests/ -q > /tmp/svit_265.log 2>&1" > /dev/null 2>&1 & disown', vänta med upprepade förgrundskommandon 'bash scripts/k.sh python3 -c "import time; time.sleep(500)"' följt av tail tills slutraden finns. Mål 0 fel; ett fallet test redovisas med namn och isolerad omkörning (AVVIKELSE). Commit med STATUS.md i SAMMA commit ('## ⏳ Session 265 ...' överst, 'Senast uppdaterad: 2026-10-24 (session 265)'); STATUS.md under 20000 byte; test_docs_storlek passerar. Push main. spegla_docs.py. Servern stoppad. granska.py --session 265 --bas <HEAD från RV> sist; rapporten även till output/korningar/265/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
