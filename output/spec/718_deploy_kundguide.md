# Session 718 - Deploy av 717 + 717b + 717c (kundguiden: "Fyll i så här i e-tjänsten" per kommun, Slutför-knappen, kartpunkt, byggstart) + skript/tester sedan b7752e0. Max godkannande (chatten) + DEPLOY_GODKAND (sha256 av prompt.md).

Las om den har filen efter varje kontextsammanfattning. Rapportera under BJE, BJF, BJG, BJH, BJI, exakt de och inga andra.

## Regler
Som output/spec/699_deploy_amatt.md ## Regler, utan undantag: INGA mejl. ALDRIG 'cd' i Bash. Aldrig git stash. Ingen Chrome, ingen Playwright mot produktionen. Inga migrationer. Ingen andring av docker-compose. IP-adresser, pilotkoder, e-post, lanktoken och SPAR_SALT skrivs aldrig ut. Bash-anrop med git push/pull eller bygget: timeout 600000 ms. Serverkommandon bara ordagrant ur prompten.

## Bakgrund
Produktion = b7752e0 (deploy 699), VPS-HEAD 34a65e8 (docs). V = serverns HEAD i forsta BJF-kommandot; V ska vara 34a65e8 eller b7752e0, annars STOPP. Pa main sedan b7752e0 (forvantat): f7ea16f (backupskript), 01fe634 (705 iCloud-skript), 082d0ff + 8648e8f (skordare pass 2), 6648d08 (715 testsokvagar), 9bca506 (717 kundguide fyll-i-tabell + profiler etjanst_svar), c9de884 (717b produktdata + Kontrollera-forslag), 584a414 (717c en sida + rokkanal marke/modell i routes/eldstad.py), samt ev. 'docs:'.

## BJE - forkontroll
git log --oneline V..HEAD: exakt commitsen ovan plus ev. 'docs:'; annat: STOPP. git diff --stat V..HEAD listar bara: startklart/generators/kundguide.py, startklart/mejl/innehall.py, startklart/routes/eldstad.py, startklart/data/kommuner/, startklart/data/byggr/, scripts/, tests/, output/, CLAUDE.md, STATUS.md, docs/; annat: STOPP. output/korningar/717/, 717b/, 717c/rapport.md innehaller SAMLAT, annars STOPP. git diff --stat V..HEAD -- migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore data/regler/ scripts/hooks/ static/: tom; annat: STOPP. Sviten EXAKT EN GANG (bash scripts/svit.sh 718). STOPP-regel som 699 BHD: kanda instabila (362, 475, live_server/Page.goto-timeouter) far koras om seriellt EN gang; grona da = OK med AVVIKELSE, annars STOPP.
Separata grona: tests/test_kundguide_etjanst_717.py, tests/test_kundguide_z3.py, tests/test_kundguide_r5.py, tests/test_kundguide.py, tests/test_kundflode_installator.py, tests/test_amatt_grans_687.py, tests/test_skydd_678.py, tests/test_larm_683.py, tests/test_minifiering_680.py, tests/test_cacheversion_519.py.
Nyckelord: passed.

## BJF - deploy
Kommandona i prompten i ordning, som 699 BHE (tag fore718, pull + bygge, env-kontroll, migrate --dry-run: exakt 006 okord, ERROR/Traceback 10m fore och efter).
Nyckelord: migrations.

## BJG - kontroll efter deploy (requests, inga mejl, ingen webblasare)
Som 699 BHF (a)-(bi) under output/e2e_prod_718/ (mall output/e2e_prod_699/), samma resultat (kanda AVVIKELSE h/k/l/ac). Dessutom:
(bj) Generera handlingspaketet med e2e-koden for 0115 (Vallentuna) och 2380 (Ostersund) som mallens eldstadsanrop (ny braskamin + ny skorsten) och las kundguidens text ur paketet: innehaller "Fyll i så här i e-tjänsten", "Slutför" (0115) och "Märke och modell på rökkanalen" med skorstenens modell (2380); innehaller INTE "Skicka in". Kundguiden en sida (sidantal 1).
Nyckelord: e2e_prod_718.

## BJH - dokumenten
Som 699 BHG (session 718, deploy <datum>). STATUS.md Nasta punkt 1: produktion = <ny HEAD> (deploy 718: kundguidens fyll-i-tabell per kommun ur inloggad kartlaggning 2026-11-30).
Nyckelord: COMMITS.

## BJI - avslut
Som 699 BHH med --session 718 --bas V.
Nyckelord: granska.
