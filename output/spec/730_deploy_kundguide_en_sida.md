# Session 730 - Deploy av 729b + 729c (kundguiden en sida for alla 10 med e2e-indata och e-tjanstens exakta faltnamn; kompakt andra rendering bara nar forsta ger mer an en sida) + 722/725 skordarskript (ingen produktpaverkan). Max godkannande (chatten) + DEPLOY_GODKAND (sha256 av prompt.md).

Las om den har filen efter varje kontextsammanfattning. Rapportera under BKK, BKL, BKM, BKN, BKO, exakt de och inga andra.

## Regler
Som output/spec/718_deploy_kundguide.md ## Regler, utan undantag: INGA mejl. ALDRIG 'cd' i Bash. Aldrig git stash. Ingen Chrome, ingen Playwright mot produktionen. Inga migrationer (006 forblir okord). Ingen andring av docker-compose. IP-adresser, pilotkoder, e-post, lanktoken och SPAR_SALT skrivs aldrig ut. Bash-anrop med git push/pull eller bygget: timeout 600000 ms. Serverkommandon bara ordagrant ur prompten.

## Bakgrund
Produktion = 422daa2 (deploy 726b), VPS-HEAD 589e824 (docs). V = serverns HEAD i forsta BKL-kommandot; V ska vara 589e824 eller 422daa2, annars STOPP. Pa main sedan 589e824 (forvantat): f8172fb + e07793a (skordare 722/725), 91ecfd6 (merge natt/2026-12-01), 1c779ba (729b kundguiden en sida), c56428e (729c exakta faltnamn), samt ev. 'docs:'.

## BKK - forkontroll
git log --oneline V..HEAD: exakt commitsen ovan plus ev. 'docs:'; annat: STOPP. git diff --stat V..HEAD listar bara: startklart/generators/kundguide.py, scripts/skordare_290/, tests/, output/, CLAUDE.md, STATUS.md, docs/; annat: STOPP. output/korningar/728/rapport.md, 729b/rapport.md och 729c/rapport.md innehaller SAMLAT, annars STOPP. git diff --stat V..HEAD -- migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore data/regler/ scripts/hooks/ static/ startklart/data/: tom; annat: STOPP. Sviten EXAKT EN GANG (bash scripts/svit.sh 730). Vanta pa raden 'SVIT RESULTAT' i sviten huvudlogg (inte i .fasA-filen). STOPP-regel: kanda instabila (362, 475, test_rokror_stos150_282, test_rattning_425, test_rivning_ui_439, test_ag2_pilotrutan (fall i 729c, ror inte kundguiden), live_server/Page.goto-timeouter, test_admin vid Neon 'No route to host'/PoolTimeout) far koras om EN gang per fil med SVIT_FILER=<testfil> bash scripts/svit.sh 730 (som 721, sa att servern och Playwright finns); passed = OK med AVVIKELSE; failed eller bara skipped = STOPP.
Separata grona: tests/test_kundguide_faltnamn_729c.py, tests/test_kundguide_en_sida_729.py, tests/test_kundguide_z3.py, tests/test_kundguide_etjanst_717.py, tests/test_produktblad_720.py, tests/test_kundguide.py, tests/test_kundflode_installator.py, tests/test_skordare_621.py, tests/test_skydd_678.py, tests/test_larm_683.py, tests/test_cacheversion_519.py.
Nyckelord: passed.

## BKL - deploy
Kommandona i prompten i ordning, som 726b BKA (tag fore730, pull + bygge, env-kontroll med \$ som 701 - nu ska KUNDFLODE, MEJL_TRANSPORT och PILOTSPARR visa containerns varden; MEJL_TRANSPORT annat an rest: STOPP; migrate --dry-run: exakt 006 okord; ERROR/Traceback 10m fore och efter).
Nyckelord: migrations.

## BKM - kontroll efter deploy (requests, inga mejl, ingen webblasare)
OBLIGATORISKT: (a)-(bg) som 727 BKE under output/e2e_prod_730/ (mall output/e2e_prod_727/), samma resultat (kanda AVVIKELSE h/k/l/ac); (bg) med BKM-ssh-kommandot i prompten. Att hoppa over (a)-(bg) = STOPP i rapporten. Dessutom:
(bj) Som output/e2e_prod_726b/kor_bj.py men for alla 10 pilotkommuner (0160, 0115, 0188, 0117, 0162, 0123, 0163, 0186, 2380, 2580): status 200, kundguiden ur zip:en har sidantal 1, innehaller 'Fyll i så här i e-tjänsten', 'Granska och klicka ', 'Vikt på eldstaden' och 'prestandadeklarationen' och inte 'Granska och skicka in' eller 'DoP'. Fillistor i output/e2e_prod_730/fillistor.json; kundguidetexterna sparas som .txt. Avvikelse: AVVIKELSE (ingen aterstallning; Claude bedomer).
Nyckelord: e2e_prod_730.

## BKN - dokumenten
Som 726b BKC (session 730, deploy <datum>). STATUS.md Nasta punkt 1: produktion = <ny HEAD> (deploy 730: kundguiden en sida for alla 10 med exakta faltnamn).
Nyckelord: COMMITS.

## BKO - avslut
Som 726b BKD med --session 730 --bas V.
Nyckelord: granska.
