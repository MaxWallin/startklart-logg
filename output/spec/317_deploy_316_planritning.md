# Session 317 — Deploy av 316 (planritning: inre linje 0,3 m, rumsnamn, rum på övervåningen, avstånd från inre linjen) + kontroll i produktion. Godkand av Max i chatten 2026-10-29 11:30 (se beslutsloggen).

Las om den har filen efter varje kontextsammanfattning. Rapportera under ZP, ZQ, ZR, ZS, ZT, exakt de och inga andra.

## Regler
Som output/spec/298_deploy_292_297_omstart.md ## Regler (las den), utan uppgradering och omstart av VPS:en. Mot servern bara kommandona i prompten, ordagrant, vid sin beteckning. Deploy bara 07:00-22:59 svensk tid; ar klockan efter 22:59 nar ZQ ska borja: STOPP, inget mot servern, bara ZT. /health svarar inte inom fem minuter efter ZQ:s bygge: kor aterstallningen och STOPP. Hela sviten med bash scripts/svit.sh 317 (nohup + disown, sleep 500 + tail).

## Bakgrund
Produktion kor kod bd3e063 (deploy 307, Python 3.12), serverns HEAD 1d18368 (docs efter 307). Det som deployas: 316 (1ba4f4a): startklart/generators/planritning_inomhus.py, startklart/rules/avstand_yttervagg.py, startklart/routes/eldstad.py (FormData rum -> rum_namn + nytt rum_overvaning), static/index.html, static/js/eldstad.js. Ovrigt sedan 1d18368 ar verktyg/dokument/utredning (308-314). Inga migrationer: migrations/, requirements.txt, .dockerignore, docker-compose.yml och Dockerfile oforandrade sedan 1d18368 (andrat: STOPP). Fore bygget taggas den nuvarande bilden (startklart-web:fore317) for snabb aterstallning.
Chrome efter sviten (308): Macens och Playwrights webblasare nar inte internet efter hela sviten tills Macen startas om. Ordning i ZR: forst punkt 1-3 med requests (krav for Status), sedan preflight (var 5:e min hogst 40 min) och e2e. Faller preflighten: bara punkt 4 ar AVVIKELSE. e2e_prod.py via omslag output/e2e_prod_317/kor.py som output/e2e_prod_307/kor.py med samma flaggor till output/e2e_prod_317/{kod}/.

## ZP — forkontroll
Baslinje enligt CLAUDE.md. git switch main, git pull --ff-only, HEAD = origin/main (visa). git log origin/main ska innehalla session316 och output/ko/316/KLAR ska finnas; annars STOPP (bara ZT). git diff --stat 1d18368..HEAD (visa); git diff --stat 1d18368..HEAD -- migrations/ requirements.txt .dockerignore docker-compose.yml Dockerfile (tom, annars STOPP). Hela sviten; faller ett test: kor det en gang till; faller det igen: STOPP, bara ZT.
Nyckelord: passed.

## ZQ — deploy
Kommandona under ZQ i prompten i ordning. Ar serverns HEAD i forsta kommandot inte 1d18368: STOPP, inget mer mot servern, bara ZT. Ar ledigt diskutrymme pa / under 3 GB: STOPP fore taggningen. Visa serverloggens tre tal (sedan deploy 307), byggets sista rader och tid, HEAD efter (= lokal HEAD), Python-versionen i containern (3.12.x), /health 200 med 'migrations: ok' inom fem minuter, migrate.py --dry-run (inga okorda), ERROR/Traceback sedan start. Bygget far ta upp till 15 minuter (timeout 900000).
Nyckelord: migrations.

## ZR — kontroll efter deploy (inget mejl)
1. Med requests direkt efter ZQ: GET / 200 och en pilotruta; POST /api/pilot/kod med en pahittad fel kod ger 401 (inte 500); /api/generate/eldstad utan cookie 401.
2. Med e2e-kod (requests): /api/pilot/status admin false, /pilotkoder 200; POST /api/generate/eldstad for 0160 med e2e-cookie och samma falt som e2e_prod.py ger 200 och en zip (visa storlek och filnamnen i zip; inget mejl).
3. Samma for 0117 MARGRETELUND 13:4 med antal_vaningar 2, rum_namn 'Vardagsrum', rum_overvaning 'Sovrum': 200 och zip. Las planritningens PDF ur zip med PyMuPDF: texten ska innehalla 'VARDAGSRUM' och 'Skorstenen passerar' och 'Sovrum'. Rendera sidan till output/e2e_prod_317/0117_planritning.png och oppna den med Read: beskriv streckad inre linje, rumsnamn, overvaningstext och avstandsmattet.
4. Preflight var 5:e min hogst 40 min; nar den ar OK: e2e fem kommuner (forhandsvisning: ok, fasadritning i zip, guide 1 sida, Danderyd hogst 2). Faller preflighten: AVVIKELSE for punkt 4, ingen e2e.
Nyckelord: e2e_prod_317.

## ZS — dokumenten
STATUS.md: session 317 overst, 316 markeras deployad, serverloggens tre tal (STATUS-rubrik och Senast uppdaterad i samma commit). CLAUDE.md: bara hashen pa raden 'Produktion kor commit ...'. Commit 'docs: uppdatera CLAUDE.md och STATUS.md' + push. Kor kommandot under ZS i prompten.
Nyckelord: COMMITS.

## ZT — avslut
python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py, python3 scripts/kontrollera_integritet.py, python3 scripts/spegla_docs.py, cat output/docs/git_log.txt, bash scripts/server.sh status (stoppad). Sist: python3 scripts/granska.py --session 317 --bas 1d18368. Skriv darefter rapporten.
Nyckelord: granska.
