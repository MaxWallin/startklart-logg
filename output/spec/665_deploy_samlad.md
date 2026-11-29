# Session 665 — Samlad deploy: Skydd C2a (663) + Vald byggnad/BYA/inget registret (664) + skordare/ko/pilotkontroll (653, 655, 657). Max godkannande (chatten) + DEPLOY_GODKAND (sha256 av prompt.md).

Las om den har filen efter varje kontextsammanfattning. Rapportera under BDF, BDG, BDH, BDI, BDJ, exakt de och inga andra.

## Regler
Som output/spec/585_deploy_577_584.md ## Regler, utan undantag: INGA mejl. ALDRIG 'cd' i Bash. Aldrig git stash. Ingen Chrome, ingen Playwright mot produktionen. Inga migrationer. Ingen andring av docker-compose eller av /opt/startklart-secrets. IP-adresser, pilotkoder, e-post, lanktoken och SPAR_SALT skrivs ALDRIG ut i klartext.

## Bakgrund
Produktion = a850dcd (deploy 646), VPS-HEAD aefb0ac (docs). V = serverns HEAD i forsta BAS-kommandot; V ska vara aefb0ac eller a850dcd, annars STOPP. Pa main sedan aefb0ac: 0162bb8 (653 skordare), 3b1769e (655 vakt), 89fafdb (657 pilotkontroll), d74fe11 (663 Skydd C2a: konstruktionshandling-regeln pa servern, POST /api/eldstad/konstruktionshandling bakom pilotsparren), d65af5a (664 Vald byggnad = byggnadstyp + BYA, ny BYA-text, inget 'registret' i produktvalet). Andring for kunden: rutan Vald byggnad visar en rad; BYA-hjalptexten ny; ordet registret syns inte i produktvalet; konstruktionshandling-sektionen styrs av servern (samma utfall som fore).

## BDF — forkontroll
git log --oneline V..HEAD: exakt 0162bb8, 3b1769e, 89fafdb, d74fe11, d65af5a plus ev. commits som borjar med 'docs:'; annat: STOPP. git diff --stat V..HEAD listar bara filer bland: scripts/skordare_290/, scripts/sok_*.py, scripts/ko/vakt.py, scripts/pilotklart.py, startklart/rules/konstruktionshandling.py, startklart/routes/eldstad.py, static/index.html, static/js/eldstad.js, static/js/map.js, tests/, output/; annat: STOPP. output/korningar/663/rapport.md och 664/rapport.md: sista icke-tomma raden SAMLAT (664: SAMLAT finns fore ## Forslag), annars STOPP. git diff --stat V..HEAD -- migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore data/regler/ scripts/hooks/: tom; annat: STOPP. Sviten EXAKT EN GANG (bash scripts/svit.sh 665). STOPP-regel: passed >= 4400 OCH (failed == 0 ELLER (failed <= 2, varje fallet test ar tests/test_etiketter_overlapp_362.py, tests/test_skorsten_nock_475.py, tests/test_fasad_forhandsvisning_463.py eller tests/test_steg3_355.py, gront vid EN seriell omkorning mot KUNDFLODE=1-server)); allt annat: STOPP.
Separata grona: tests/test_konstruktionshandling_651.py, tests/test_vald_byggnad_647.py, tests/test_inget_register_648.py, tests/test_frontend_kontrakt.py, tests/test_cacheversion_519.py, tests/test_rivning_klass_638.py, tests/test_fasad_befintlig_eldstad_642.py.
Nyckelord: passed.

## BDG — deploy
Kommandona i prompten i ordning. Serverns HEAD = V (annat: STOPP, bara BDJ). tag fore665, pull + bygge. Efter bygget: KUNDFLODE=1, MEJL_TRANSPORT=rest, CF_EMAIL_TOKEN/SPAR_SALT/TAK_UNDANTAG=finns; saknas nagot: aterstall och STOPP. migrate.py --dry-run: exakt 006 okord (kors INTE). ERROR/Traceback 10m fore och efter.
Nyckelord: migrations.

## BDH — kontroll efter deploy (requests, inga mejl, ingen webblasare)
Som 646 BAT (a)-(av) under output/e2e_prod_665/ (mall output/e2e_prod_646/; cacheversion ur main:s static/index.html = 20261127h), samma resultat (kanda AVVIKELSE h/k/l/ac). Dessutom:
(aw) POST /api/eldstad/konstruktionshandling utan pilotcookie: 401. Med e2e-cookie: vikt 600 + invandig -> visa true; vikt 200 + invandig -> visa false; vikt 200 + utanpaliggande -> visa true; svaret har banner_text_okand_vikt. Utfallen ska vara lika med tests/fixtures/konstruktionshandling_651.json for samma indata.
(ax) Serverad static/js/eldstad.js (med ?v=20261127h): saknar 'ELD_TUNG_ELDSTAD_KG', 'vikt > ' och 'Ur registret'; serverad index.html saknar 'Registret svarar inte' och 'Min modell finns inte i registret' och innehaller 'Produktinformationen kan inte laddas'.
(a)-(ax) utom (aq) och (at) ar krav for Status. Spara fillistor i output/e2e_prod_665/fillistor.json.
(at) Anvandning (las-bart, FORE bygget): kommandot 'Anvandning' i prompten, spara i output/e2e_prod_665/anvandning.txt. Kravs inte for Status.
Nyckelord: e2e_prod_665.

## BDI — dokumenten
Som 585 AQA (session 665, deploy <datum>).
Nyckelord: COMMITS.

## BDJ — avslut
Som 585 AQB med --session 665 --bas V.
Nyckelord: granska.
