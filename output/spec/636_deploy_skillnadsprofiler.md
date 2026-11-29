# Session 636 — Deploy av 635, 635b, 635c (kommunprofiler som skillnader mot grundprofilen; ingen andring for kunden). Max godkannande (StartKlart OS) + DEPLOY_GODKAND (sha256 av prompt.md).

Las om den har filen efter varje kontextsammanfattning. Rapportera under BAA, BAB, BAC, BAD, BAE, exakt de och inga andra.

## Regler
Som output/spec/585_deploy_577_584.md ## Regler, utan undantag: INGA mejl. ALDRIG 'cd' i Bash. Aldrig git stash. Ingen Chrome, ingen Playwright mot produktionen. Inga migrationer. Ingen andring av docker-compose eller av /opt/startklart-secrets. IP-adresser, pilotkoder, e-post, lanktoken och SPAR_SALT skrivs ALDRIG ut i klartext.

## Bakgrund
Produktion = 0bec146 (deploy 633e), VPS-HEAD V = 3666e6e (633e AYY git pull, bara docs). Sedan dess pa main: 635 (e6608cc, 1e23d79), 635b (3d404c8, ab830d8), 635c (aadd9ec) och ev. 'docs:'-commits. Kommunfilerna i startklart/data/kommuner ar nu avvikelser mot _grund.json; profil.py slar ihop dem. Sammanslagen profil ska vara identisk med fore (tests/fixtures/skillnadsprofiler_fore_635.json).

## BAA — forkontroll
Som 625 AWS. git log --oneline V..HEAD: varje commit har '635' i meddelandet eller borjar med 'docs:'; annat: STOPP. output/korningar/635c/rapport.md sista icke-tomma raderna innehaller SAMLAT, annars STOPP. git diff --stat V..HEAD -- migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore data/regler/ scripts/hooks/: tom; annat: STOPP. Sviten EXAKT EN GANG (bash scripts/svit.sh 636). STOPP-regel: passed >= 4300 OCH (failed == 0 ELLER (failed <= 2, varje fallet test ar tests/test_etiketter_overlapp_362.py, tests/test_skorsten_nock_475.py eller tests/test_fasad_forhandsvisning_463.py, gront vid EN seriell omkorning mot KUNDFLODE=1-server)); allt annat: STOPP.
Separata grona: tests/test_skillnadsprofiler_635.py, tests/test_kommunprofil_571.py, tests/test_grundprofil_620.py, tests/test_plan_skala_602b.py, tests/test_kommunprofil_572.py, tests/test_skydd_632.py.
Nyckelord: passed.

## BAB — deploy
Kommandona i prompten i ordning. Serverns HEAD = V (annat: STOPP, bara BAE). tag fore636, pull + bygge. Efter bygget: KUNDFLODE=1, MEJL_TRANSPORT=rest, CF_EMAIL_TOKEN/SPAR_SALT/TAK_UNDANTAG=finns; saknas nagot: aterstall och STOPP. migrate.py --dry-run: exakt 006 okord (kors INTE). ERROR/Traceback 10m fore och efter.
Nyckelord: migrations.

## BAC — kontroll efter deploy (requests, inga mejl, ingen webblasare)
Som 633e AYX (a)-(ap) under output/e2e_prod_636/ (mall output/e2e_prod_633e/; cacheversion ur main:s static/index.html), samma resultat (kanda AVVIKELSE h/k/l/ac). Dessutom:
(aq) For var och en av de 11 pilotkommunerna (koder ur startklart/data/kommuner, inte hardkodade): GET /api/actions/kommunkrav/<kod> med e2e-cookie ger samma JSON som i 633e om den sparades, annars redovisa nycklarna; och dar 633e:s fillistor.json har en zip for koden: samma fillista i 636.
(a)-(aq) ar krav for Status. Spara fillistor i output/e2e_prod_636/fillistor.json.
Nyckelord: e2e_prod_636.

## BAD — dokumenten
Som 585 AQA (session 636, deploy <datum>).
Nyckelord: COMMITS.

## BAE — avslut
Som 585 AQB med --session 636 --bas V.
Nyckelord: granska.
