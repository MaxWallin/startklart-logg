# Session 639d — Deploy av 638 + 638b (ersatter 639/639b/639c: 639 AVVISAD dagfonster, 639b och 639c STOPP korrekt i BAR pga specfel om 637/637b-commits) (skydd del C1: rivningens klassning till servern; ingen andring for kunden). Max godkannande (StartKlart OS) + DEPLOY_GODKAND (sha256 av prompt.md).

Las om den har filen efter varje kontextsammanfattning. Rapportera under BAR, BAS, BAT, BAU, BAV, exakt de och inga andra.

## Regler
Som output/spec/585_deploy_577_584.md ## Regler, utan undantag: INGA mejl. ALDRIG 'cd' i Bash. Aldrig git stash. Ingen Chrome, ingen Playwright mot produktionen. Inga migrationer. Ingen andring av docker-compose eller av /opt/startklart-secrets. IP-adresser, pilotkoder, e-post, lanktoken och SPAR_SALT skrivs ALDRIG ut i klartext.

## Bakgrund
Produktion = aadd9ec (deploy 636). VPS-HEAD V = serverns HEAD i forsta BAS-kommandot; V ska vara aadd9ec eller en 'docs:'-commit direkt efter (git log --oneline aadd9ec..V bara 'docs:'), annars STOPP. Sedan dess pa main: 637 (a73f437) och 637b (0299511) skordaren (bara scripts/skordare_290/ och tests/, ror inte produkten), 638 (e471808, 5858d39, e973f4e: facit, /api/rivning/klassificera, rivning.js utan regler, cacheversion 20261125b) och 638b (402a4cd: test 227/228 pekar mot servern) och ev. 'docs:'. Den gamla klientlogiken ar facit (tests/fixtures/rivning_klassning_638.json, 84 rader).

## BAR — forkontroll
Som 625 AWS. git log --oneline V..HEAD: varje commit har '638' i meddelandet, borjar med 'docs:', eller ar exakt a73f437 eller 0299511 (Skordare 637/637b); annat: STOPP. git show --stat --format= a73f437 listar exakt dessa 6 filer och inga andra: output/kartlaggning_621/kandidater.json, output/korningar/637/rapport.md, scripts/skordare_290/kalibrera.py, scripts/skordare_290/kor.py, scripts/skordare_290/sok.py, tests/test_skordare_621.py. git show --stat --format= 0299511 listar exakt dessa 4 filer och inga andra: scripts/skordare_290/kor.py, scripts/skordare_290/kor_11.py, scripts/skordare_290/sok.py, tests/test_skordare_621.py. Annat: STOPP. output/korningar/638b/rapport.md sista icke-tomma raderna innehaller SAMLAT, annars STOPP. git diff --stat V..HEAD -- migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore data/regler/ scripts/hooks/: tom; annat: STOPP. Sviten EXAKT EN GANG (bash scripts/svit.sh 639d). STOPP-regel: passed >= 4300 OCH (failed == 0 ELLER (failed <= 2, varje fallet test ar tests/test_etiketter_overlapp_362.py, tests/test_skorsten_nock_475.py eller tests/test_fasad_forhandsvisning_463.py, gront vid EN seriell omkorning mot KUNDFLODE=1-server)); allt annat: STOPP.
Separata grona: tests/test_rivning_klass_638.py, tests/test_rivning_avgift_228.py, tests/test_rivning_bedomning_227.py, tests/test_cacheversion_519.py, tests/test_skydd_631.py, tests/test_skydd_632.py.
Nyckelord: passed.

## BAS — deploy
Kommandona i prompten i ordning. Serverns HEAD = V (annat: STOPP, bara BAV). tag fore639, pull + bygge. Efter bygget: KUNDFLODE=1, MEJL_TRANSPORT=rest, CF_EMAIL_TOKEN/SPAR_SALT/TAK_UNDANTAG=finns; saknas nagot: aterstall och STOPP. migrate.py --dry-run: exakt 006 okord (kors INTE). ERROR/Traceback 10m fore och efter.
Nyckelord: migrations.

## BAT — kontroll efter deploy (requests, inga mejl, ingen webblasare)
Som 633e AYX (a)-(ap) under output/e2e_prod_639/ (mall output/e2e_prod_636/; cacheversion ur main:s static/index.html), samma resultat (kanda AVVIKELSE h/k/l/ac). Dessutom:
(ar) POST /api/rivning/klassificera UTAN cookie: 401. MED e2e-cookie: for 5 rader ur fixturen (en fri, en anm, en lov, en okand, en med kulturhist) ar svaret identiskt med fixturens utdata.
(as) GET /static/js/rivning.js?v=<cacheversion> fran produktionen innehaller inte '50.0', 'Rivningslov kr' eller 'Avgift tas ut' och innehaller '/api/rivning/klassificera'.
(a)-(as) utom (aq) ar krav for Status. Spara fillistor i output/e2e_prod_639/fillistor.json.
(at) Anvandning (las-bart, FORE bygget eftersom loggen forsvinner vid ombyggnad): kommandot 'Anvandning' i prompten. Redovisa tabell dag / kod-hash / typ / antal / antal olika kommuner; e2e-koden (TAK_UNDANTAG-id:t syns inte i loggen) kanns igen pa att den bara forekommer under deploy-tider - markera inte, redovisa bara. Spara i output/e2e_prod_639/anvandning.txt. Kravs inte for Status.
Nyckelord: e2e_prod_639.

## BAU — dokumenten
Som 585 AQA (session 639, deploy <datum>).
Nyckelord: COMMITS.

## BAV — avslut
Som 585 AQB med --session 639 --bas V.
Nyckelord: granska.
