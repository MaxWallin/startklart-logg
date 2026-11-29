# Session 404 — Deploy av 400-403 ('Ny invändig rökkanal' valbar igen; svit.sh-rattningen fran natt 400) + kontroll i produktion. Godkand av Max i chatten 2026-11-05 08:1x (deploy nar gront 'Godkanns').

Las om den har filen efter varje kontextsammanfattning. Rapportera under KV, KW, KX, KY, KZ, exakt de och inga andra.

## Regler
Som output/spec/298_deploy_292_297_omstart.md ## Regler (las den), utan uppgradering och omstart av VPS:en. Mot servern bara kommandona i prompten, ordagrant, vid sin beteckning. MAX 2026-11-05: moten med demo i produktion kl. 10:00-ca 11:00 och kl. 12:00 — produktionen far INTE aventyras. KW far bara borja 07:00-09:30 eller 11:00-11:30 svensk tid (kontrollera med TZ=Europe/Stockholm date fore forsta KW-kommandot); ar klockan utanfor dessa fonster: STOPP, inget mot servern, bara KZ (sviten och KV ar da anda gjorda). Strular nagot i KW: kor aterstallningen direkt, ingen felsokning mot servern. KX punkt 4 (Chrome-e2e) hoppas over om klockan ar 09:50-11:00 eller efter 11:50. /health svarar inte inom fem minuter efter KW:s bygge: kor aterstallningen och STOPP. Hela sviten med bash scripts/svit.sh 404 (INTE python3 -m pytest tests/ seriellt) (nohup + disown, sleep 500 + tail tills raden 'SVIT RESULTAT' finns). svit.sh startar nu sjalv lokal server och vantar pa /health (session 400).

## Bakgrund
Produktion kor kod 65d0133 (deploy 399), serverns HEAD 0732215 (docs efter 399). Det som deployas (main efter 403): 400 (scripts/svit.sh, docs/ref/ko.md, tests/test_svit_sh_400.py; ihopslagen i 402), 401/402 (docs), 403 (static/index.html: invandig-raden som fore 396; tests/test_fyra_andringar_396.py). Inga migrationer: migrations/, requirements.txt, .dockerignore, docker-compose.yml och Dockerfile oforandrade sedan 0732215 (andrat: STOPP). Fore bygget taggas den nuvarande bilden (startklart-web:fore404).
Chrome: hela sviten i KV slar ut Chrome. Ordning i KX: forst punkt 1-3 med requests (krav for Status). Punkt 4: EN preflight (python3 -m scripts.chrome_preflight); misslyckas den -> AVVIKELSE for punkt 4 direkt, ingen e2e.

## KV — forkontroll
Baslinje enligt CLAUDE.md. git switch main, git pull --ff-only, HEAD = origin/main (visa). git log origin/main ska innehalla session 402 och session 403, och output/ko/402/KLAR och output/ko/403/KLAR ska finnas; annars STOPP (bara KZ). git diff --stat 0732215..HEAD (visa); git diff --stat 0732215..HEAD -- migrations/ requirements.txt .dockerignore docker-compose.yml Dockerfile (tom, annars STOPP). git diff 0732215..HEAD -- static/ startklart/ (visa; bara invandig-raden i static/index.html far finnas, annat: STOPP, bara KZ). Hela sviten med svit.sh. Visa raden 'SVIT RESULTAT'. Ar skipped > 10: kor varje fil med skipped-rader som INTE fanns i deploy 399 (dvs. utom test_pdf_layout_370.py, test_kundguide_r5.py, test_rivning_karta_238.py, test_rivning_karttext_260.py, test_rivning_pilot_laddning_257.py) en gang till separat med lokal server uppe (python3 -m pytest <fil> -rs) och visa slutraden; ar de da passed utan skip och ingen failed raknas sviten som skipped = 9 + kvarvarande, annars STOPP (bara KZ). STOPP (bara KZ) om loggen har 'SVIT STOPP', om skipped > 10, om errors > 0, eller om passed < 3148 (deploy 399: 3142 passed; 400 lade till 6 tester, 403 minst 1). Faller ett test: kor den filen en gang till med lokal server; faller det igen: STOPP, bara KZ. Visa -rs-raderna for alla skipped.
Nyckelord: passed.

## KW — deploy
Kommandona under KW i prompten i ordning. Ar serverns HEAD i forsta kommandot inte 0732215: STOPP, inget mer mot servern, bara KZ. Ar ledigt diskutrymme pa / under 3 GB: STOPP fore taggningen. Visa serverloggens tre tal (sedan deploy 399), byggets sista rader och tid, HEAD efter (= lokal HEAD), Python-versionen i containern (3.12.x), /health 200 med 'migrations: ok' inom fem minuter, migrate.py --dry-run (inga okorda), ERROR/Traceback sedan start. Bygget far ta upp till 15 minuter (timeout 900000).
Nyckelord: migrations.

## KX — kontroll efter deploy (inget mejl)
1. Med requests direkt efter KW: GET / 200 och en pilotruta; POST /api/pilot/kod med en pahittad fel kod ger 401 (inte 500); /api/generate/eldstad utan cookie 401.
2. Den serverade index.html: input rokkanal=invandig har INTE disabled, har onchange='eldUpdateRokkanal()' och raden saknar 'Kommer snart'; input rokkanal=utanpaliggande har disabled och 'Kommer snart'; befintlig checked. Oforandrat fran 399: serverade ui.js filtrerar bygga_nytt; #eld-rum-seg exakt Vardagsrum, Kök, Sovrum, Annat; #eld-rum-ov-seg exakt Sovrum (aktiv), Vardagsrum, Kök, Annat; inget data-value='Hall'.
3. Med e2e-kod (requests, mall output/e2e_prod_399/ eller output/e2e_prod_390/jb2.py, under output/e2e_prod_404/; inget mejl): POST /api/generate/eldstad 0160 LAHÄLL 12:9, Contura 510 Style, rokkanal_typ=invandig -> 200 och zip (lista medlemmarna); samma med befintlig -> 200. 0188 MARUM 8:32 befintlig -> 200.
4. EN preflight; ar den OK: e2e fem kommuner med scripts/e2e_prod.py (standard --rokkanal befintlig; forhandsvisning: ok, fasadritning i zip, guide 1 sida, Danderyd hogst 2) och bild output/e2e_prod_404/steg2_rokkanal_iphone.png med invandig vald. Oppna bilden med Read och beskriv allt, aven det som ser fel ut. Faller preflighten: AVVIKELSE for punkt 4, ingen e2e.
Nyckelord: e2e_prod_404.

## KY — dokumenten
STATUS.md: session 404 overst, 400-403 markeras deployade, serverloggens tre tal, sviten (passed/errors/skipped) (STATUS-rubrik och Senast uppdaterad i samma commit). CLAUDE.md: bara hashen pa raden 'Produktion kor commit ...'. Commit 'docs: uppdatera CLAUDE.md och STATUS.md' + push. Kor kommandot under KY i prompten.
Nyckelord: COMMITS.

## KZ — avslut
python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py, python3 scripts/kontrollera_integritet.py, python3 scripts/spegla_docs.py, cat output/docs/git_log.txt, bash scripts/server.sh status (stoppad). Sist: python3 scripts/granska.py --session 404 --bas 0732215. Skriv darefter rapporten.
Nyckelord: granska.
