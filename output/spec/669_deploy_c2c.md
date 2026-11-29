# Session 669 — Deploy av 668 (Skydd C2c: BFS/NVI-texterna byggs pa servern). Max godkannande (chatten) + DEPLOY_GODKAND (sha256 av prompt.md).

Las om den har filen efter varje kontextsammanfattning. Rapportera under BDW, BDX, BDY, BDZ, BEA, exakt de och inga andra.

## Regler
Som output/spec/585_deploy_577_584.md ## Regler, utan undantag: INGA mejl. ALDRIG 'cd' i Bash. Aldrig git stash. Ingen Chrome, ingen Playwright mot produktionen. Inga migrationer. Ingen andring av docker-compose eller av /opt/startklart-secrets. IP-adresser, pilotkoder, e-post, lanktoken och SPAR_SALT skrivs ALDRIG ut i klartext.

## Bakgrund
Produktion = d65af5a (deploy 665b), VPS-HEAD 7c8a882 (docs). V = serverns HEAD i forsta BDX-kommandot; V ska vara 7c8a882 eller d65af5a, annars STOPP. Pa main sedan 7c8a882: 73badda (668 Skydd C2c: startklart/rules/fasad_text.py bygger BFS 2024:7- och NVI 3000/Premodul-texterna; /api/eldstad/fasad_forhandsvisning returnerar bfs_skorsten_rad, bfs_varning_ny, bfs_krav_befintlig, bfs_varning_befintlig, mynning_rad; eldstad.js visar dem; 6 poster i data/regler/_sparrar/kanda_forekomster.json, Max Godkanns). Kunden ser samma text som fore.

## BDW — forkontroll
git log --oneline V..HEAD: exakt 73badda plus ev. commits som borjar med 'docs:'; annat: STOPP. git diff --stat V..HEAD listar bara filer bland: startklart/rules/fasad_text.py, startklart/routes/eldstad.py, static/index.html, static/js/eldstad.js, data/regler/_sparrar/kanda_forekomster.json, tests/, output/; annat: STOPP. output/korningar/668/rapport.md: innehaller SAMLAT, annars STOPP. git diff --stat V..HEAD -- migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore scripts/hooks/: tom; i data/regler/ bara _sparrar/kanda_forekomster.json; annat: STOPP. Sviten EXAKT EN GANG (bash scripts/svit.sh 669). STOPP-regel: passed >= 4400 OCH (failed == 0 ELLER (failed <= 2, varje fallet test ar tests/test_etiketter_overlapp_362.py, tests/test_skorsten_nock_475.py, tests/test_fasad_forhandsvisning_463.py eller tests/test_steg3_355.py, gront vid EN seriell omkorning mot KUNDFLODE=1-server)); allt annat: STOPP.
Separata grona: tests/test_fasad_text_666.py, tests/test_js_regellogik.py, tests/test_regelgaranti_434.py, tests/test_fasad_nvi3000_408.py, tests/test_not_under_nock_618.py, tests/test_konstruktionshandling_651.py, tests/test_cacheversion_519.py.
Nyckelord: passed.

## BDX — deploy
Kommandona i prompten i ordning. Serverns HEAD = V (annat: STOPP, bara BEA). tag fore669, pull + bygge. Efter bygget: KUNDFLODE=1, MEJL_TRANSPORT=rest, CF_EMAIL_TOKEN/SPAR_SALT/TAK_UNDANTAG=finns; saknas nagot: aterstall och STOPP. migrate.py --dry-run: exakt 006 okord (kors INTE). ERROR/Traceback 10m fore och efter.
Nyckelord: migrations.

## BDY — kontroll efter deploy (requests, inga mejl, ingen webblasare)
Som 665b BDH (a)-(ax) under output/e2e_prod_669/ (mall output/e2e_prod_665/; cacheversion ur main:s static/index.html = 20261127i), samma resultat (kanda AVVIKELSE h/k/l/ac). Dessutom:
(ay) Med e2e-cookie: POST /api/eldstad/fasad_forhandsvisning for 0160 LAHALL 12:9 ny skorsten (a) over nock och (b) under nock (samma indata som tests/test_fasad_text_666.py): meta innehaller bfs_skorsten_rad och mynning_rad; texterna ar lika med tests/fixtures/fasad_text_666.json for motsvarande fall; (b) mynning_rad innehaller 'NVI 3000'.
(az) Serverad static/js/eldstad.js (?v=20261127i) saknar 'BFS 2024', 'NVI 3000', 'Premodul', '4 kap. 16'.
(a)-(az) utom (aq) och (at) ar krav for Status. Spara fillistor i output/e2e_prod_669/fillistor.json.
(at) Anvandning (las-bart, FORE bygget): kommandot 'Anvandning' i prompten, spara i output/e2e_prod_669/anvandning.txt. Kravs inte for Status.
Nyckelord: e2e_prod_669.

## BDZ — dokumenten
Som 585 AQA (session 669, deploy <datum>).
Nyckelord: COMMITS.

## BEA — avslut
Som 585 AQB med --session 669 --bas V.
Nyckelord: granska.
