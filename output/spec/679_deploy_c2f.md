# Session 679 — Deploy av 673 + 678 (Skydd C2f: kommunkrav-routen svarar {}; skordaren internt verktyg). Max godkannande (chatten) + DEPLOY_GODKAND (sha256 av prompt.md).

Las om den har filen efter varje kontextsammanfattning. Rapportera under BFA, BFB, BFC, BFD, BFE, exakt de och inga andra.

## Regler
Som output/spec/585_deploy_577_584.md ## Regler, utan undantag: INGA mejl. ALDRIG 'cd' i Bash. Aldrig git stash. Ingen Chrome, ingen Playwright mot produktionen. Inga migrationer. Ingen andring av docker-compose eller av /opt/startklart-secrets. IP-adresser, pilotkoder, e-post, lanktoken och SPAR_SALT skrivs ALDRIG ut i klartext.

## Bakgrund
Produktion = bec139b (deploy 672), VPS-HEAD 80f71c6 (docs). V = serverns HEAD i forsta BFB-kommandot; V ska vara 80f71c6 eller bec139b, annars STOPP. Pa main sedan 80f71c6: 4f4bf8c (673 skordaren: scripts/skordare_290/ + tests, internt verktyg, kors inte i produktionen) och 08e81a3 (678 Skydd C2f: startklart/skydd/urval.py VITLISTA = (), GET /api/actions/kommunkrav/{kod} svarar {} efter tak-kontrollen). Ingen JS-andring, cacheversion oforandrad 20261127k. Kunden ser ingen skillnad.

## BFA — forkontroll
git log --oneline V..HEAD: exakt 4f4bf8c och 08e81a3 (plus bec139b..80f71c6 om V = bec139b) plus ev. commits som borjar med 'docs:'; annat: STOPP. git diff --stat V..HEAD listar bara filer bland: startklart/skydd/urval.py, startklart/routes/actions.py, scripts/skordare_290/, tests/, output/, CLAUDE.md, STATUS.md, docs/; annat: STOPP. output/korningar/673/rapport.md och 678/rapport.md: innehaller SAMLAT, annars STOPP. git diff --stat V..HEAD -- migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore data/regler/ scripts/hooks/ static/: tom; annat: STOPP. Sviten EXAKT EN GANG (bash scripts/svit.sh 679). STOPP-regel: passed >= 4400 OCH (failed == 0 ELLER (failed <= 2, varje fallet test ar tests/test_etiketter_overlapp_362.py, tests/test_skorsten_nock_475.py, tests/test_fasad_forhandsvisning_463.py, tests/test_steg3_355.py eller tests/test_sidnamn_532.py, gront vid EN seriell omkorning mot KUNDFLODE=1-server)); allt annat: STOPP.
Separata grona: tests/test_skydd_678.py, tests/test_skydd_632.py, tests/test_skydd_632b.py, tests/test_js_regellogik.py, tests/test_kommunkrav.py, tests/test_skordare_621.py, tests/test_regelgaranti_434.py, tests/test_fasadval_670.py, tests/test_cacheversion_519.py.
Nyckelord: passed.

## BFB — deploy
Kommandona i prompten i ordning. Serverns HEAD = V (annat: STOPP, bara BFE). tag fore679, pull + bygge. Efter bygget: KUNDFLODE=1, MEJL_TRANSPORT=rest, CF_EMAIL_TOKEN/SPAR_SALT/TAK_UNDANTAG=finns; saknas nagot: aterstall och STOPP. migrate.py --dry-run: exakt 006 okord (kors INTE). ERROR/Traceback 10m fore och efter.
Nyckelord: migrations.

## BFC — kontroll efter deploy (requests, inga mejl, ingen webblasare)
Som 672 BEK (a)-(bb) under output/e2e_prod_679/ (mall output/e2e_prod_672/; cacheversion 20261127k), samma resultat (kanda AVVIKELSE h/k/l/ac). Dessutom:
(bc) GET /api/actions/kommunkrav/0160, /2321 och /2580 med e2e-cookie: 200 och json == {}.
(bd) GET /api/actions/kommunkrav/_grund: 404.
(a)-(bd) utom (aq) och (at) ar krav for Status. Spara fillistor i output/e2e_prod_679/fillistor.json.
(at) Anvandning (las-bart, FORE bygget): kommandot 'Anvandning' i prompten, spara i output/e2e_prod_679/anvandning.txt. Kravs inte for Status.
Nyckelord: e2e_prod_679.

## BFD — dokumenten
Som 585 AQA (session 679, deploy <datum>).
Nyckelord: COMMITS.

## BFE — avslut
Som 585 AQB med --session 679 --bas V.
Nyckelord: granska.
