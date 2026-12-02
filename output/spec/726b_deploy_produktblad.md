# Session 726b - Deploy av 720 (produktbladsregeln: DoP i produktbladsfaltet dar inget separat DoP-falt finns, Lidingo monteringsanvisning i Produktinformation; kundguiden en sida for alla 10; rubriken 'Granska och klicka <sista knapp>'). Max godkannande (chatten) + DEPLOY_GODKAND (sha256 av prompt.md).

Las om den har filen efter varje kontextsammanfattning. Rapportera under BJZ, BKA, BKB, BKC, BKD, exakt de och inga andra.

## Regler
Som output/spec/718_deploy_kundguide.md ## Regler, utan undantag: INGA mejl. ALDRIG 'cd' i Bash. Aldrig git stash. Ingen Chrome, ingen Playwright mot produktionen. Inga migrationer (006 forblir okord). Ingen andring av docker-compose. IP-adresser, pilotkoder, e-post, lanktoken och SPAR_SALT skrivs aldrig ut. Bash-anrop med git push/pull eller bygget: timeout 600000 ms. Serverkommandon bara ordagrant ur prompten.

## Bakgrund
Produktion = 584a414 (deploy 718), VPS-HEAD 7156473 (docs). V = serverns HEAD i forsta BKA-kommandot; V ska vara 7156473 eller 584a414, annars STOPP. Pa main sedan 584a414 (forvantat): 7156473 (docs 718), 422daa2 (720), samt ev. 'docs:'. 720b/720c/721 andrade ingen kod. Grenen natt/2026-12-01 rors INTE (slas ihop efter deployen i egen session).

## BJZ - forkontroll
git log --oneline V..HEAD: exakt commitsen ovan plus ev. 'docs:'; annat: STOPP. git diff --stat V..HEAD listar bara: startklart/generators/kundguide.py, startklart/mejl/innehall.py, startklart/routes/eldstad.py, startklart/rules/bilagor.py, startklart/data/kommuner/, startklart/data/byggr/, scripts/, tests/, output/, CLAUDE.md, STATUS.md, docs/; annat: STOPP. output/korningar/720/rapport.md innehaller SAMLAT och output/korningar/721/rapport.md har exakt fyra rader 'SVIT RESULTAT: passed=N failed=0 errors=0' (N = 9, 8, 7, 9), annars STOPP. (726 STOPPade har pa ett felaktigt SAMLAT-krav for 721; inget kordes.) git diff --stat V..HEAD -- migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore data/regler/ scripts/hooks/ static/: tom; annat: STOPP. Sviten EXAKT EN GANG (bash scripts/svit.sh 726b). STOPP-regel som 718 BJE: kanda instabila (362, 475, test_rokror_stos150_282, test_rattning_425, test_rivning_ui_439, live_server/Page.goto-timeouter, test_admin vid Neon 'No route to host'/PoolTimeout) far koras om seriellt EN gang per fil (SVIT_FILER som 721); grona da = OK med AVVIKELSE, annars STOPP.
Separata grona: tests/test_produktblad_720.py, tests/test_kundguide_z3.py, tests/test_kundguide_etjanst_717.py, tests/test_kundguide.py, tests/test_bilagor.py, tests/test_kundflode_installator.py, tests/test_amatt_grans_687.py, tests/test_skydd_678.py, tests/test_larm_683.py, tests/test_cacheversion_519.py.
Nyckelord: passed.

## BKA - deploy
Kommandona i prompten i ordning, som 718 BJF (tag fore726b, pull + bygge, env-kontroll med \$ som 701 - nu ska KUNDFLODE, MEJL_TRANSPORT och PILOTSPARR visa containerns varden; MEJL_TRANSPORT annat an rest: STOPP; migrate --dry-run: exakt 006 okord; ERROR/Traceback 10m fore och efter).
Nyckelord: migrations.

## BKB - kontroll efter deploy (requests, inga mejl, ingen webblasare)
OBLIGATORISKT: (a)-(bg) som 699 BHF under output/e2e_prod_726b/ (mall output/e2e_prod_699/), samma resultat som 718/699 (kanda AVVIKELSE h/k/l/ac). Att hoppa over (a)-(bg) = STOPP i rapporten. Dessutom:
(bj) Generera handlingspaketet med e2e-koden for 0162 (Danderyd), 0186 (Lidingo) och 2380 (Ostersund) som mallens eldstadsanrop (ny braskamin + ny skorsten). For varje: status 200, fillistan ur zip:en sparas i output/e2e_prod_726b/fillistor.json, kundguiden (ur zip:en) har sidantal 1, innehaller 'Fyll i så här i e-tjänsten' och 'Granska och klicka ' och INTE 'Granska och skicka in'. 0186: paketet har prestandadeklaration for eldstad och skorsten; Produktinformation = monteringsanvisning om registret har en, annars ingen sadan fil (redovisa vilket). 0162: Broschyr-bilagan = prestandadeklarationerna. Avvikelse: redovisa som AVVIKELSE (ingen aterstallning; Claude bedomer).
Nyckelord: e2e_prod_726b.

## BKC - dokumenten
Som 718 BJH (session 726b, deploy <datum>). STATUS.md Nasta punkt 1: produktion = <ny HEAD> (deploy 726b: produktbladsregeln + kundguiden en sida for alla 10).
Nyckelord: COMMITS.

## BKD - avslut
Som 718 BJI med --session 726b --bas V.
Nyckelord: granska.
