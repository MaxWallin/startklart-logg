# Session 672 — Deploy av 670 + 671 (Skydd C2b: fasadval per rokkanal + hinttext pa servern). Max godkannande (chatten) + DEPLOY_GODKAND (sha256 av prompt.md).

Las om den har filen efter varje kontextsammanfattning. Rapportera under BEI, BEJ, BEK, BEL, BEM, exakt de och inga andra.

## Regler
Som output/spec/585_deploy_577_584.md ## Regler, utan undantag: INGA mejl. ALDRIG 'cd' i Bash. Aldrig git stash. Ingen Chrome, ingen Playwright mot produktionen. Inga migrationer. Ingen andring av docker-compose eller av /opt/startklart-secrets. IP-adresser, pilotkoder, e-post, lanktoken och SPAR_SALT skrivs ALDRIG ut i klartext.

## Bakgrund
Produktion = 73badda (deploy 669), VPS-HEAD a37c63e (docs). V = serverns HEAD i forsta BEJ-kommandot; V ska vara a37c63e eller 73badda, annars STOPP. Pa main sedan a37c63e: 11dd6bd (670 Skydd C2b: startklart/rules/fasadval.py + POST /api/eldstad/fasadval bakom pilotsparren; eldstad.js visar serverns svar) och bec139b (671: reservvagen bort, sparrtest). Kunden ser samma sak som fore (fasadritning visas/kravs per kommun och rokkanal, samma hinttext).

## BEI — forkontroll
git log --oneline V..HEAD: exakt 11dd6bd och bec139b plus ev. commits som borjar med 'docs:'; annat: STOPP. git diff --stat V..HEAD listar bara filer bland: startklart/rules/fasadval.py, startklart/routes/eldstad.py, static/index.html, static/js/eldstad.js, tests/, output/; annat: STOPP. output/korningar/670/rapport.md och 671/rapport.md: innehaller SAMLAT, annars STOPP. git diff --stat V..HEAD -- migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore data/regler/ scripts/hooks/: tom; annat: STOPP. Sviten EXAKT EN GANG (bash scripts/svit.sh 672). STOPP-regel: passed >= 4400 OCH (failed == 0 ELLER (failed <= 2, varje fallet test ar tests/test_etiketter_overlapp_362.py, tests/test_skorsten_nock_475.py, tests/test_fasad_forhandsvisning_463.py eller tests/test_steg3_355.py, gront vid EN seriell omkorning mot KUNDFLODE=1-server)); allt annat: STOPP.
Separata grona: tests/test_fasadval_670.py, tests/test_js_regellogik.py, tests/test_regelgaranti_434.py, tests/test_fasad_steg2.py, tests/test_fasad_forhandsvisning.py, tests/test_takform_mobil.py, tests/test_fasad_text_666.py, tests/test_konstruktionshandling_651.py, tests/test_cacheversion_519.py.
Nyckelord: passed.

## BEJ — deploy
Kommandona i prompten i ordning. Serverns HEAD = V (annat: STOPP, bara BEM). tag fore672, pull + bygge. Efter bygget: KUNDFLODE=1, MEJL_TRANSPORT=rest, CF_EMAIL_TOKEN/SPAR_SALT/TAK_UNDANTAG=finns; saknas nagot: aterstall och STOPP. migrate.py --dry-run: exakt 006 okord (kors INTE). ERROR/Traceback 10m fore och efter.
Nyckelord: migrations.

## BEK — kontroll efter deploy (requests, inga mejl, ingen webblasare)
Som 669 BDY (a)-(az) under output/e2e_prod_672/ (mall output/e2e_prod_669/; cacheversion ur main:s static/index.html = 20261127k), samma resultat (kanda AVVIKELSE h/k/l/ac). Dessutom:
(ba) POST /api/eldstad/fasadval utan pilotcookie: 401. Med e2e-cookie: for 0115 och 2321 och varje rokkanal (invandig, utanpaliggande, befintlig) = raden i tests/fixtures/fasadniva_670.json (visa_fasad, fasad_kravs, hint_text).
(bb) Serverad static/js/eldstad.js (?v=20261127k) saknar 'niva_per_rokkanal', 'fasadritning_niva' och 'Kommunen beg'.
(a)-(bb) utom (aq) och (at) ar krav for Status. Spara fillistor i output/e2e_prod_672/fillistor.json.
(at) Anvandning (las-bart, FORE bygget): kommandot 'Anvandning' i prompten, spara i output/e2e_prod_672/anvandning.txt. Kravs inte for Status.
Nyckelord: e2e_prod_672.

## BEL — dokumenten
Som 585 AQA (session 672, deploy <datum>).
Nyckelord: COMMITS.

## BEM — avslut
Som 585 AQB med --session 672 --bas V.
Nyckelord: granska.
