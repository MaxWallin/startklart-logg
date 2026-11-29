# Session 684 — Deploy av 683 (larm vid onormal anvandning per pilotkod) + LARM_MEJL_TILL i mejl.env. Max godkannande (chatten) + DEPLOY_GODKAND (sha256 av prompt.md).

Las om den har filen efter varje kontextsammanfattning. Rapportera under BFS, BFT, BFU, BFV, BFW, exakt de och inga andra.

## Regler
Som output/spec/585_deploy_577_584.md ## Regler, med ETT undantag: Max har 2026-11-28 godkant att raden LARM_MEJL_TILL laggs till i /opt/startklart-secrets/mejl.env (bara med BFT-kommandona i prompten; inget annat i filen andras, filen visas aldrig). Ovrigt utan undantag: INGA mejl skickas av sessionen. ALDRIG 'cd' i Bash. Aldrig git stash. Ingen Chrome, ingen Playwright mot produktionen. Inga migrationer. Ingen andring av docker-compose. IP-adresser, pilotkoder, e-post, lanktoken och SPAR_SALT skrivs ALDRIG ut i klartext (adressen i LARM_MEJL_TILL skrivs inte heller ut - bara finns/saknas).

## Bakgrund
Produktion = 353c876 (deploy 682), VPS-HEAD fd177e3 (docs). V = serverns HEAD i forsta BFT-kommandot; V ska vara fd177e3 eller 353c876, annars STOPP. Pa main sedan fd177e3: a743ab7 (683: startklart/skydd/larm.py, tak.py anropar larm, config med LARM_* - larmmejl till LARM_MEJL_TILL vid 6 kommuner / 20 genereringar per dygn eller > 10 anrop per minut per pilotkod, hogst ett per kod och dygn; TAK_UNDANTAG larmar aldrig). Kunden ser ingen skillnad.

## BFS — forkontroll
git log --oneline V..HEAD: exakt a743ab7 (plus 353c876..fd177e3 om V = 353c876) plus ev. commits som borjar med 'docs:'; annat: STOPP. git diff --stat V..HEAD listar bara filer bland: startklart/config/__init__.py, startklart/skydd/larm.py, startklart/skydd/tak.py, tests/, output/, CLAUDE.md, STATUS.md, docs/; annat: STOPP. output/korningar/683/rapport.md innehaller SAMLAT, annars STOPP. git diff --stat V..HEAD -- migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore data/regler/ scripts/hooks/ static/: tom; annat: STOPP. Sviten EXAKT EN GANG (bash scripts/svit.sh 684). STOPP-regel: passed >= 4400 OCH (failed == 0 ELLER (failed <= 2, varje fallet test ar tests/test_etiketter_overlapp_362.py, tests/test_skorsten_nock_475.py, tests/test_fasad_forhandsvisning_463.py, tests/test_steg3_355.py eller tests/test_sidnamn_532.py, gront vid EN seriell omkorning mot KUNDFLODE=1-server)); allt annat: STOPP.
Separata grona: tests/test_larm_683.py, tests/test_skydd_631.py, tests/test_skydd_632.py, tests/test_skydd_632b.py, tests/test_skydd_678.py, tests/test_mejl_vakt_555.py, tests/test_minifiering_680.py, tests/test_cacheversion_519.py.
Nyckelord: passed.

## BFT — deploy
Kommandona i prompten i ordning. Serverns HEAD = V (annat: STOPP, bara BFW). Kopia av mejl.env (mejl.env.fore684), sedan LARM_MEJL_TILL-raden (laggs bara till om den saknas; antal rader med LARM_MEJL_TILL ska bli exakt 1, annars aterstall kopian och STOPP). tag fore684, pull + bygge. Efter bygget: KUNDFLODE=1, MEJL_TRANSPORT=rest, CF_EMAIL_TOKEN/SPAR_SALT/TAK_UNDANTAG/LARM_MEJL_TILL=finns; saknas nagot: aterstall (kod och mejl.env-kopian) och STOPP. migrate.py --dry-run: exakt 006 okord (kors INTE). ERROR/Traceback 10m fore och efter.
Nyckelord: migrations.

## BFU — kontroll efter deploy (requests, inga mejl, ingen webblasare)
Som 682 BFM (a)-(bf) under output/e2e_prod_684/ (mall output/e2e_prod_682/ inkl. dess minifieringsanpassningar; cacheversion 20261128a), samma resultat (kanda AVVIKELSE h/k/l/ac, AVVIKELSE-min). Dessutom:
(bg) Efter alla kontroller: BFU-kommandot visar 0 rader '[larm]' de senaste 60 minuterna (e2e-koden ar undantagen) och 0 rader 'mottagare saknas'.
(a)-(bg) utom (aq) och (at) ar krav for Status. Spara fillistor i output/e2e_prod_684/fillistor.json.
(at) Anvandning (las-bart, FORE bygget): kommandot 'Anvandning' i prompten, spara i output/e2e_prod_684/anvandning.txt. Kravs inte for Status.
Nyckelord: e2e_prod_684.

## BFV — dokumenten
Som 585 AQA (session 684, deploy <datum>). STATUS.md Kanda rester: LARM_MEJL_TILL finns i /opt/startklart-secrets/mejl.env sedan 684 (namn, inte varde).
Nyckelord: COMMITS.

## BFW — avslut
Som 585 AQB med --session 684 --bas V.
Nyckelord: granska.
