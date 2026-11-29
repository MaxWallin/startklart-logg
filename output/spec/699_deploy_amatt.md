# Session 699 - Deploy av 687 + 689 (A-matt hogst 6,0 m valideras pa servern, matt fran oklampad placering). Max godkannande (chatten) + DEPLOY_GODKAND (sha256 av prompt.md).

Las om den har filen efter varje kontextsammanfattning. Rapportera under BHD, BHE, BHF, BHG, BHH, exakt de och inga andra.

## Regler
Som output/spec/684_deploy_larm.md ## Regler, UTAN undantag (mejl.env rors inte): INGA mejl. ALDRIG 'cd' i Bash. Aldrig git stash. Ingen Chrome, ingen Playwright mot produktionen. Inga migrationer. Ingen andring av docker-compose. IP-adresser, pilotkoder, e-post, lanktoken och SPAR_SALT skrivs aldrig ut. Bash-anrop med git push/pull eller bygget: timeout 600000 ms (inte auto-bakgrund).

## Bakgrund
Produktion = a743ab7 (deploy 684), VPS-HEAD da6f0af (docs). V = serverns HEAD i forsta BHE-kommandot; V ska vara da6f0af eller a743ab7, annars STOPP. Pa main sedan da6f0af: aab4184 (685 skordare: scripts/skordare_290/ + tests), f75f165 (687: startklart/routes/eldstad.py _parse_genomforing 400 'A-mattet far vara hogst 6,0 m' over 6,005 m + tests/test_amatt_grans_687.py), 28aafad (689: matt fran oklampad placering, samma filer), a3e3439 (695: scripts/pilotklart.py + tests/test_pilotklart.py), b7752e0 (696: config/testfastigheter.csv). Kunden ser ingen skillnad (klienten klampar redan till 6,0 m).

## BHD - forkontroll
git log --oneline V..HEAD: exakt commitsen ovan plus ev. 'docs:'; annat: STOPP. git diff --stat V..HEAD listar bara: startklart/routes/eldstad.py, scripts/skordare_290/, scripts/pilotklart.py, config/testfastigheter.csv, tests/, output/, CLAUDE.md, STATUS.md, docs/; annat: STOPP. output/korningar/687/rapport.md och 691/rapport.md innehaller SAMLAT, annars STOPP. git diff --stat V..HEAD -- migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore data/regler/ scripts/hooks/ static/: tom; annat: STOPP. Sviten EXAKT EN GANG (bash scripts/svit.sh 699). STOPP-regel som 684 BFS. Failar bara live_server/Page.goto-timeouter (miljofelet fran 689/690): EN seriell omkorning av just de filerna; grona da = OK med AVVIKELSE, annars STOPP.
Separata grona: tests/test_amatt_grans_687.py, tests/test_a_matt_562.py, tests/test_fasad_a_matt_590.py, tests/test_rattning_411.py, tests/test_skorsten_hojd_559.py, tests/test_planritning_565.py, tests/test_skydd_678.py, tests/test_larm_683.py, tests/test_minifiering_680.py, tests/test_cacheversion_519.py.
Nyckelord: passed.

## BHE - deploy
Kommandona i prompten i ordning. Serverns HEAD = V (annat: STOPP, bara BHH). tag fore699, pull + bygge. Efter bygget: KUNDFLODE=1, MEJL_TRANSPORT=rest, CF_EMAIL_TOKEN/SPAR_SALT/TAK_UNDANTAG/LARM_MEJL_TILL=finns; saknas nagot: aterstallning och STOPP. migrate.py --dry-run: exakt 006 okord (kors INTE). ERROR/Traceback 10m fore och efter.
Nyckelord: migrations.

## BHF - kontroll efter deploy (requests, inga mejl, ingen webblasare)
Som 684 BFU (a)-(bg) under output/e2e_prod_699/ (mall output/e2e_prod_684/), samma resultat (kanda AVVIKELSE h/k/l/ac, AVVIKELSE-min). Dessutom:
(bh) POST /api/eldstad/fasad_forhandsvisning med e2e-koden (som mallens anrop for 0160), polygon_json en rektangel 10 x 8 m, placement (2,0; 2,0), genomforing (9,5; 7,0) (L ca 9,0 m): 400 och detail 'A-måttet får vara högst 6,0 m'. Samma med genomforing (4,0; 4,0) (L ca 2,8 m): 200.
(bi) BHG-kommandot '[larm]' 60 min: 0 rader.
(a)-(bi) utom (aq) och (at) ar krav for Status. Fillistor i output/e2e_prod_699/fillistor.json.
Nyckelord: e2e_prod_699.

## BHG - dokumenten
Som 585 AQA (session 699, deploy <datum>). STATUS.md Nasta punkt 1: produktion = <ny HEAD> (deploy 699: A-matt-validering pa servern).
Nyckelord: COMMITS.

## BHH - avslut
Som 585 AQB med --session 699 --bas V.
Nyckelord: granska.
