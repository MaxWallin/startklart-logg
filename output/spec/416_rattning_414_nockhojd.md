# Session 416 — Rattning efter 414: 'Nockhöjd — m (beräknad)' i fasadsteget + bilder via routen. Dagtid pa main. Ingen deploy.

Bakgrund: Claudes granskning av output/e2e_414/steg4_*_panel.png (dator och iPhone, mitt och nocklinje): raden 'Nockhöjd — m (beräknad)' visar streck i stallet for varde. I 412:s bild (output/e2e_412/steg4_mitt_full.png, samma Lahall-flode) stod 'Nockhöjd 4,9 m (beräknad)'. Misstankt regression fran 414 (static/js/eldstad.js +46 rader) eller skillnad i bildskriptet. Dessutom gjordes 414:s ritningsbilder med direktskript (output/e2e_414/bild_ritningar.py) — titelrutan visar 'Täby kommun kommun' och 'Vägg 2,60 m' trots 2,7 i fasadsteget; specen kravde /api/generate/eldstad (zip).

Las om den har filen efter varje kontextsammanfattning. Rapportera under MU, MV, MW, exakt de och inga andra.

## Regler
Som session 406 ## Regler (las output/spec/406_regelregister_kontrollplan.md). HELA SVITEN KORS INTE (pytest tests/ ar forbjudet, inte scripts/svit.sh). Inga befintliga tester andras, tas bort eller skippas (tests/test_steg4_rader_414.py ar befintligt: lagg till nya tester i tests/test_rattning_416.py). Bilder ENDAST via riktigt flode (lokal server, KUNDFLODE=1) resp. /api/generate/eldstad (zip), utan skorsten_over_nock_m. Sakerhetsspärren fran 413 ar aktiv. Hanger eller misslyckas git push: STOPP och rapportera; las aldrig inloggningsuppgifter, dod inga processer.

## MU — baslinje och orsak
Krav output/ko/414/KLAR. git switch main, git pull --ff-only, HEAD = origin/main (alla 40 tecken). Baslinje. Hitta var nockhojdsraden fylls (static/js/eldstad.js, static/index.html). Kor output/e2e_414/bild_steg4.py (eller 412:s output/e2e_412/bild_fasadsteg.py) mot lokal server bade pa d2fea6d (git worktree under output/wt_416/, tas bort efterat) och pa HEAD och visa nockhojdsraden i bada. Orsak i en mening: regression i 414 / bildskriptet / annat. Skriv BASLINJE.

## MV — rattning och tester
Ar det en regression: ratta sa att nockhojden visas (sadeltak Lahall: 4,9 m beraknad, samma tal som ritningen). Ar det bildskriptet: ratta skriptet. tests/test_rattning_416.py (Playwright, lokal server, KUNDFLODE=1, dator 1440x900): efter steg 1-3 for Lahall 12:9 (byggnad 12,4 x 8,7 m, trakt 'LAHÄLL') visar fasadsteget 'Nockhöjd X,X m (beräknad)' med siffra (inte '—'), efter Justera av taklutningen andras nockhojden; route-zip for samma fall: fasadritningens titelruta har exakt en gang 'kommun' efter 'Täby' och vagghojden i ritningen = 2,7 m (vardet fasadsteget visar). Visar route-zip 'kommun kommun' eller annan vagghojd: ratta och testa. Kor nya + tests/test_steg4_rader_414.py + test_frontend_kontrakt + test_genomforing_410 + test_docs_storlek: 0 failed, 0 skipped. Nyckelord: Nockhöjd.

## MW — bilder och avslut
Bilder EFTER -> output/e2e_416/: fasadsteget dator (mitt och nocklinje), fasadritningens titelruta och textblock ur route-zip (150 dpi). Oppna ALLA med Read och beskriv allt, aven det som ser fel ut. Commit med STATUS.md i SAMMA commit ('## Session 416 (2026-11-06) — Rättning efter 414: nockhöjd i fasadsteget' overst, 'Senast uppdaterad: 2026-11-06 (session 416)', under 20000 byte). Push main. spegla_docs.py. Servern stoppad. granska.py --session 416 --bas <HEAD fran MU, alla 40 tecken> sist; rapporten aven till output/korningar/416/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
Nyckelord: granska.
