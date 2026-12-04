# Session 754 - Deploy av Fas B: 6 nya pilotkommuner (0184, 0380, 0183, 0139, 0187, 0191; 0114 profil med men ej valbar, 753, Max 2026-12-02 vanta pa ritmotor) med profiler + kundguide, bilagor.py-robusthet, kundguidetexter (bekraftelsemeningen bort, vikt-text, villkorad byggstart), cacheversion 20261202a, stabila tester. Max godkannande (chatten) + DEPLOY_GODKAND (sha256 av prompt.md).

Las om den har filen efter varje kontextsammanfattning. Rapportera under BNE, BNF, BNG, BNH, BNI, exakt de och inga andra.

## Regler
Som output/spec/730_deploy_kundguide_en_sida.md ## Regler, utan undantag: INGA mejl. ALDRIG 'cd' i Bash. Aldrig git stash. Ingen Chrome, ingen Playwright mot produktionen. Inga migrationer (006 forblir okord). Ingen andring av docker-compose. IP-adresser, pilotkoder, e-post, lanktoken och SPAR_SALT skrivs aldrig ut. Bash-anrop med git push/pull eller bygget: timeout 600000 ms. Serverkommandon bara ordagrant ur prompten.

## Bakgrund
Produktion = c56428e (deploy 730). V = serverns HEAD i forsta BNF-kommandot; V ska vara c56428e eller en 'docs:'-commit vars forsta forfader utanfor 'docs:' ar c56428e (730 BKN pullade docs), annars STOPP. Pa main sedan c56428e (forvantat, i ordning): 2df5d6c (734), 74a04cd (735), 9487b52 (741), b1861ff (742), 3d31e8a (743), ce7caf8 (744), 35d528c (745), 6b87438 (746), a521acf (747/748), fac9d6c (749/749b), en commit 'Ko 753: 0114 Upplands Vasby ej valbar ...' (753), samt ev. 'docs:'.

## BNE - forkontroll
git log --oneline V..HEAD: exakt commitsen ovan plus ev. 'docs:'; annat: STOPP. git diff --stat V..HEAD far bara lista: startklart/data/kommuner/, startklart/data/byggr/, startklart/data/kommun_register*, startklart/generators/kundguide.py, startklart/generators/kundguide_rivning.py, startklart/mejl/innehall.py, startklart/rules/bilagor.py, static/js/kommuner.js, static/index.html (bara ?v=), scripts/pilotklart.py, scripts/skordare_290/, tests/, output/, CLAUDE.md, STATUS.md, docs/; annat: STOPP. git diff V..HEAD -- static/index.html far bara andra ?v=-varden. git diff --stat V..HEAD -- migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore data/regler/ scripts/hooks/: tom; annat: STOPP. output/korningar/<NNN>/rapport.md innehaller SAMLAT for 741b, 742, 743, 744, 745, 746, 748, 749b, 753; annars STOPP.
Sviten EXAKT EN GANG (bash scripts/svit.sh 754c). Vanta pa 'SVIT RESULTAT' i huvudloggen. STOPP-regel: kanda instabila (362, 475, test_rokror_stos150_282, test_rattning_425, test_rivning_ui_439, test_ag2_pilotrutan, test_iphone_oinzoomat_mitt_ingen_overlap, test_planritning_rum_ui_316, test_fasad_forhandsvisning_463, test_server_sh.py (server.sh /health under last, 754b), test_hela_flodet_0162 (pyproj), live_server/Page.goto-timeouter, test_admin vid Neon 'No route to host'/PoolTimeout) far koras om EN gang per fil med SVIT_FILER=<testfil> bash scripts/svit.sh 754c; passed = OK med AVVIKELSE; failed eller bara skipped = STOPP.
Pilotkontroll lokalt: python3 scripts/pilotklart.py --alla --ut output/korningar/754/pilotklart: 17 PASS + 0114 KAND LUCKA (ej i pilot), 0 FAIL; annat: STOPP.
Nyckelord: passed.

## BNF - deploy
Kommandona i prompten i ordning, som 730 BKL (tag fore754, pull + bygge, env-kontroll med \$ som 701; MEJL_TRANSPORT annat an rest: STOPP; migrate --dry-run: exakt 006 okord; ERROR/Traceback 10m fore och efter). /health inom fem minuter, annars aterstallning + STOPP.
Nyckelord: migrations.

## BNG - kontroll efter deploy (requests, inga mejl, ingen webblasare)
OBLIGATORISKT: (a)-(bg) som 730 BKM under output/e2e_prod_754/ (mall output/e2e_prod_730/), samma resultat (kanda AVVIKELSE h/k/l/ac); (bg) med BNG-ssh-kommandot. Att hoppa over (a)-(bg) = STOPP i rapporten. Dessutom:
(bj) Som output/e2e_prod_730/ men for alla 17 pilotkommuner (0160, 0115, 0188, 0117, 0162, 0123, 0163, 0186, 2380, 2580, 2321, 0184, 0380, 0183, 0139, 0187, 0191): status 200; zip:ens filer motsvarar profilens bilagefalt; kundguiden ur zip:en har sidantal 1 och innehaller 'Fyll i så här i e-tjänsten' och kommunens sista knapp ur profilen (Slutför / Ansök / Gå till signering + Signera och skicka in / generisk text dar sista_knapp ar null); och innehaller INTE 'DoP', 'bekräftelse via e-post' eller 'Se prestandadeklarationen'. 0183/0139/0187: 'OBS: anmälan skickas direkt' finns. 0114: /api/generate/eldstad svarar som for en ej-pilotkommun (som lokalt i 753 BNB), inte 200 med paket. Fillistor i output/e2e_prod_754/fillistor.json; kundguidetexter som .txt. Avvikelse: AVVIKELSE (ingen aterstallning; Claude bedomer).
(bk) /api/actions/kommunkrav/<kod> for de 6 nya valbara: 200 (inte 422).
Nyckelord: e2e_prod_754.

## BNH - dokumenten
Som 730 BKN (session 754, deploy <datum>). STATUS.md Nasta punkt 1: produktion = <ny HEAD> (deploy 754: Fas B, 17 pilotkommuner; 0114 vantar ritmotor).
Nyckelord: COMMITS.

## BNI - avslut
Som 730 BKO med --session 754 --bas V.
Nyckelord: granska.
