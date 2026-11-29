# Session 682 — Deploy av 681 (Skydd: minifiering av static/js i Docker-bygget). Max godkannande (chatten) + DEPLOY_GODKAND (sha256 av prompt.md).

Las om den har filen efter varje kontextsammanfattning. Rapportera under BFK, BFL, BFM, BFN, BFO, exakt de och inga andra.

## Regler
Som output/spec/585_deploy_577_584.md ## Regler, utan undantag: INGA mejl. ALDRIG 'cd' i Bash. Aldrig git stash. Ingen Chrome, ingen Playwright mot produktionen. Inga migrationer. Ingen andring av docker-compose eller av /opt/startklart-secrets. IP-adresser, pilotkoder, e-post, lanktoken och SPAR_SALT skrivs ALDRIG ut i klartext.

## Bakgrund
Produktion = 08e81a3 (deploy 679), VPS-HEAD de20950 (docs). V = serverns HEAD i forsta BFL-kommandot; V ska vara de20950 eller 08e81a3, annars STOPP. Pa main sedan de20950: 353c876 (681: Dockerfile tvastegs - node:20-slim AS jsmin kor npx --yes esbuild@0.24.2 js/*.js --minify, python-steget kopierar /b/out/ over /app/static/js/; static/index.html v=20261128a; tester). Repots static/js ar oforandrad kallkod. Kunden ser ingen skillnad; serverade JS-filer blir minifierade (toppnivanamn kvar). 680/681: svit med minifierade filer gav 0 beteendefel (78 kallkodstester, se output/korningar/681/rapport.md). Bygget tar langre tid (node-bild + esbuild hamtas forsta gangen).

## BFK — forkontroll
git log --oneline V..HEAD: exakt 353c876 (plus 08e81a3..de20950 om V = 08e81a3) plus ev. commits som borjar med 'docs:'; annat: STOPP. git diff --stat V..HEAD listar bara filer bland: Dockerfile, static/index.html, tests/, output/, CLAUDE.md, STATUS.md, docs/; annat: STOPP. output/korningar/681/rapport.md innehaller SAMLAT, annars STOPP. git diff --stat V..HEAD -- migrations/ requirements.txt docker-compose.yml .dockerignore data/regler/ scripts/hooks/ static/js/: tom; annat: STOPP. Sviten EXAKT EN GANG (bash scripts/svit.sh 682). STOPP-regel: passed >= 4400 OCH (failed == 0 ELLER (failed <= 2, varje fallet test ar tests/test_etiketter_overlapp_362.py, tests/test_skorsten_nock_475.py, tests/test_fasad_forhandsvisning_463.py, tests/test_steg3_355.py eller tests/test_sidnamn_532.py, gront vid EN seriell omkorning mot KUNDFLODE=1-server)); allt annat: STOPP.
Separata grona: tests/test_minifiering_680.py, tests/test_dockerfile_python_306.py, tests/test_dockerbild_422.py, tests/test_cacheversion_519.py, tests/test_js_regellogik.py, tests/test_skydd_678.py, tests/test_regelgaranti_434.py.
Nyckelord: passed.

## BFL — deploy
Kommandona i prompten i ordning. Serverns HEAD = V (annat: STOPP, bara BFO). tag fore682, pull + bygge. Bygget far ta upp till 15 minuter; misslyckas det (exit != 0 eller 'esbuild' fel i utdata): aterstallning och STOPP. Efter bygget: KUNDFLODE=1, MEJL_TRANSPORT=rest, CF_EMAIL_TOKEN/SPAR_SALT/TAK_UNDANTAG=finns; saknas nagot: aterstall och STOPP. Minifieringskontroll i containern (kommandot i prompten): eldstad.js har farre an 50 radbrytningar och 13 js-filer finns; annars aterstall och STOPP. migrate.py --dry-run: exakt 006 okord (kors INTE). ERROR/Traceback 10m fore och efter.
Nyckelord: migrations.

## BFM — kontroll efter deploy (requests, inga mejl, ingen webblasare)
Som 679 BFC (a)-(bd) under output/e2e_prod_682/ (mall output/e2e_prod_679/; cacheversion 20261128a i alla kontroller), samma resultat (kanda AVVIKELSE h/k/l/ac). En kontroll som letar efter en JS-delstrang med blanksteg eller enkla citattecken i serverad JS och faller ENBART for att filen nu ar minifierad: gor om samma kontroll mot kallfilen i repot plus kontrollera att funktionen/strangen finns i minifierad form; redovisa som AVVIKELSE-min, inte STOPP. Dessutom:
(be) Serverad static/js/eldstad.js?v=20261128a: status 200, farre an 50 radbrytningar, bytes < 75 % av kallfilens bytes i repot, innehaller 'eldUpdateRokkanal' och 'startEldstad' och 'eldFetchKommunkrav'.
(bf) Alla 13 filer i static/js/ serveras med 200 och har farre an 50 radbrytningar. Serverad / innehaller v=20261128a och inte 20261127k.
(a)-(bf) utom (aq) och (at) ar krav for Status. Spara fillistor i output/e2e_prod_682/fillistor.json.
(at) Anvandning (las-bart, FORE bygget): kommandot 'Anvandning' i prompten, spara i output/e2e_prod_682/anvandning.txt. Kravs inte for Status.
Nyckelord: e2e_prod_682.

## BFN — dokumenten
Som 585 AQA (session 682, deploy <datum>).
Nyckelord: COMMITS.

## BFO — avslut
Som 585 AQB med --session 682 --bas V.
Nyckelord: granska.
