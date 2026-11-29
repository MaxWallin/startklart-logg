# Session 284 — Eldstad: stosens ledtext under rubriken Rokrorsdiameter + ny ordning pa sektionerna i planritningssteget. Ingen deploy.

Beslut av Max i chatten 2026-10-26 09:10 (ny UI-andring, Max egen begaran):
1) Ledtexten 'Anvisningen anger O150 mm utvandigt - ange invandigt matt enligt installationsanvisningen' (den som visas vid rokrorsfaltet nar bara stosens utvandiga matt finns, session 219/273/282; exakt text och tecken som i dag) ska ligga UNDER rubriken 'Rokrorsdiameter (mm)', inte ovanfor. Texten i sig andras inte.
2) Sektionerna i planritningssteget (eldstad, steget dar eldstaden placeras) far denna ordning uppifran:
   Sektion 1 = I vilken av byggnaderna ska eldstaden placeras (valrutorna #eld-byggval, session 267/272)
   Sektion 2 = Vaningsplan
   Sektion 3 = Rum
   Sektion 4 = Planritningen (ritytan)
   Bara ordningen andras: falt, texter, validering, beroenden (t.ex. att planritningen ritas for vald byggnad) och skickade varden oforandrade. Om nagon sektion i dag beror pa en annan som nu hamnar under den (t.ex. att vaningsplan kraver vald byggnad): behall beroendet, redovisa hur det fungerar i nya ordningen.

Galler bada flodena (KUNDFLODE=1 och 0) och bade dator och iPhone. Rivningen andras inte.

Las om den har filen efter varje kontextsammanfattning. Rapportera under UX, UY, UZ, VA, exakt de och inga andra.

## Regler
Las CLAUDE.md, STATUS.md (session 282) och docs/ref/ko.md forst. All korning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Ren ASCII i JS/Python/HTML med unicode-escapes eller HTML-entiteter, enkla citattecken, inga kommentarer i try/except. Hogst 60 rader per Write/Edit. Befintliga tester far andras BARA i filerna pa raden 'Tillatna testandringar' i prompten och BARA dar de provar den gamla placeringen/ordningen; varje andrat test redovisas med gammal och ny forvantan. Testandringar gors med Edit-verktyget, aldrig via python/sed/redirect. Inga tester tas bort eller skippas. Nya tester i ny fil tests/test_ordning_steg3_284.py. Kommunernas krav (data/byggr/*.json), resolver.py och kundguide_layout.py oforandrade. Anvand aldrig ScheduleWakeup eller Monitor; hela sviten med nohup + disown och sleep 500 + tail i forgrunden; avsluta aldrig turen medan nagot kor. Doda aldrig processer utanfor Playwrights egen Chromium. Stang aldrig av TLS-verifiering. Ingen deploy, inga mejl, inga kommandon mot servern, mot Neon bara SELECT. gallra_lokalt.py --radera enligt CLAUDE.md ar tillaten, ingen annan radering. Status OK bara nar det provats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. Commit och push utan fraga pa main. Avsluta utan fragor.

## UX — baslinje
Krav output/ko/282/KLAR. git switch main, git pull --ff-only, HEAD = origin/main = 5cf1443 (visa). Baslinje enligt CLAUDE.md. Visa med grep var ledtexten och rubriken finns (static/index.html, static/js/eldstad.js) och sektionernas nuvarande ordning i planritningssteget. Bilder FORE (iPhone 390x844 + dator 1280x900, KUNDFLODE=1, eldstad 0162 MENJA 6): rokrorsfaltet med ledtexten synlig (valj en modell dar ledtexten visas, t.ex. via Justera eller manuellt lage; redovisa hur), och hela planritningssteget (helsidesbild) -> output/korningar/284/fore_*.png. Skriv BASLINJE.

## UY — ledtexten under rubriken
Flytta elementet sa att ordningen blir: rubrik 'Rokrorsdiameter (mm)' -> ledtext -> falt/knappar. Nyckelord: ledtext.

## UZ — ny ordning i planritningssteget
Ordning 1 byggnad, 2 vaningsplan, 3 rum, 4 planritningen. Kontrollera att valet av byggnad fortfarande styr planritningen och att det ar lika pa iPhone. Nyckelord: ordning.

## VA — avslut
Nya tester i tests/test_ordning_steg3_284.py: (1) ledtexten ligger efter rubriken i DOM-ordning och visuellt under (y-koordinat) pa dator och iPhone; (2) sektionernas y-ordning i planritningssteget ar byggnad < vaningsplan < rum < planritning, pa dator och iPhone, i bada flodena; (3) hela flodet 0162 till Handlingar fungerar som fore. Bilder EFTER (samma vyer som UX) -> output/korningar/284/efter_*.png; las dem och beskriv. Hela sviten mot nystartad server (standardmiljo), mal 0 fel. Commit med STATUS.md i SAMMA commit ('## Session 284 (2026-10-26) — ...' overst, 'Senast uppdaterad: 2026-10-26 (session 284)'); test_docs_storlek passerar. Push main. spegla_docs.py. Servern stoppad. granska.py --session 284 --bas <HEAD fran UX> sist; rapporten aven till output/korningar/284/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
