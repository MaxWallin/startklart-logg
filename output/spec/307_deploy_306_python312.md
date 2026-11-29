# Session 307 — Deploy av 306 (Python 3.9 -> 3.12 i Dockerfile) + kontroll i produktion. Godkand av Max i chatten (se beslutsloggen).

Las om den har filen efter varje kontextsammanfattning. Rapportera under YF, YG, YH, YI, YJ, exakt de och inga andra.

## Regler
Som output/spec/298_deploy_292_297_omstart.md ## Regler (las den), utan uppgradering och omstart av VPS:en. Mot servern bara kommandona i prompten, ordagrant, vid sin beteckning. Deploy bara 07:00-22:59 svensk tid; ar klockan efter 22:59 nar YG ska borja: STOPP, inget mot servern, bara YJ. /health svarar inte inom fem minuter efter YG:s bygge: kor aterstallningen och STOPP. Hela sviten med bash scripts/svit.sh 307 (nohup + disown, sleep 500 + tail).

## Bakgrund
Produktion kor kod 3ad79b2, serverns HEAD 3394de4 (deploy 304 + docs), basbild python:3.9-slim. Det som deployas: 306 (bd3e063): Dockerfile FROM python:3.12-slim, inget annat i produkten. Max Godkanns 2026-10-28. Bygget pa servern tar langre tid an vanligt (ny basbild, pip installerar allt pa nytt med nyaste versioner; 306 provade samma versioner under 3.12 lokalt: fastapi 0.162, numpy 2.5, geopandas 1.2, pyproj 3.7.2, rasterio 1.4.3). Fore bygget taggas den nuvarande bilden sa att aterstallningen gar fort. Inga migrationer; requirements.txt, .dockerignore, docker-compose.yml och migrations/ oforandrade sedan 3394de4 (andrat: STOPP). Dockerfile far bara ha FROM-raden andrad (annat: STOPP).
Chrome i kon (304: preflight foll i 40 min efter sviten, requests fungerade). Ordning i YH: forst punkt 1-2 med requests (krav for Status), sedan preflight (var 5:e min hogst 40 min) och e2e. Faller preflighten: bara punkt 3 ar AVVIKELSE. e2e_prod.py via omslag output/e2e_prod_307/kor.py som output/e2e_prod_301/kor.py med samma flaggor till output/e2e_prod_307/{kod}/. 0115/0117 kan falla pa skriptets klick (kant).

## YF — forkontroll
Baslinje enligt CLAUDE.md. git switch main, git pull --ff-only, HEAD = origin/main (visa). git log origin/main ska innehalla session306 och output/ko/306/KLAR ska finnas; annars STOPP (bara YJ). git diff --stat 3394de4..HEAD (visa); git diff 3394de4..HEAD -- Dockerfile (visa, bara FROM-raden); git diff --stat 3394de4..HEAD -- migrations/ requirements.txt .dockerignore docker-compose.yml (tom, annars STOPP). Hela sviten; faller ett test: kor det en gang till; faller det igen: STOPP, bara YJ.
Nyckelord: passed.

## YG — deploy
Kommandona under YG i prompten i ordning. Ar serverns HEAD i forsta kommandot inte 3394de4: STOPP, inget mer mot servern, bara YJ. Ar ledigt diskutrymme pa / under 3 GB: STOPP fore taggningen. Visa serverloggens tre tal (sedan deploy 304), byggets sista rader och tid, HEAD efter (= lokal HEAD), Python-versionen i containern (ska vara 3.12.x), /health 200 med 'migrations: ok' inom fem minuter, migrate.py --dry-run (inga okorda), ERROR/Traceback sedan start. Bygget far ta upp till 15 minuter (timeout 900000).
Nyckelord: migrations.

## YH — kontroll efter deploy (inget mejl)
1. Med requests direkt efter YG: GET / 200 och en pilotruta; POST /api/pilot/kod med en pahittad fel kod ger 401 (inte 500); /api/generate/eldstad utan cookie 401.
2. Med e2e-kod (requests): /api/pilot/status admin false, /pilotkoder 200, inget serverfel; POST /api/generate/eldstad for 0160 med e2e-cookie och samma falt som e2e_prod.py ger 200 och en zip (visa storlek och filnamnen i zip; inget mejl).
3. Preflight var 5:e min hogst 40 min; nar den ar OK: e2e fem kommuner (forhandsvisning: ok, fasadritning i zip, guide 1 sida, Danderyd hogst 2); oppna 0160/steg4.png med Read och beskriv. Faller preflighten: AVVIKELSE for punkt 3, ingen e2e.
Nyckelord: e2e_prod_307.

## YI — dokumenten
STATUS.md: session 307 overst, 306 markeras deployad (Python 3.12 i produktion), serverloggens tre tal (STATUS-rubrik och Senast uppdaterad i samma commit). CLAUDE.md: bara hashen pa raden 'Produktion kor commit ...'. Commit 'docs: uppdatera CLAUDE.md och STATUS.md' + push. Kor kommandot under YI i prompten.
Nyckelord: COMMITS.

## YJ — avslut
python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py, python3 scripts/kontrollera_integritet.py, python3 scripts/spegla_docs.py, cat output/docs/git_log.txt, bash scripts/server.sh status (stoppad). Sist: python3 scripts/granska.py --session 307 --bas 3394de4. Skriv darefter rapporten.
Nyckelord: granska.
