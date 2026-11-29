# Session 422 — Regelregistret (data/regler/) med i Docker-bilden + test som stoppar sant fel fore deploy. Dagtid pa main. Ingen deploy.

Bakgrund: deploy 421 STOPP i NM: bygget gick (c2ae0bb), men 'docker compose exec -T web ls data/regler' -> 'No such file or directory' eftersom .dockerignore innehaller 'data/'. Aterstallning kord (git checkout 0732215 + bygg, /health 200). 409 hade antagit att COPY . tar med data/regler — fel. Produktionen kor 0732215 (kod som 65d0133); serverns git star i 'detached HEAD' pa 0732215.

Las om den har filen efter varje kontextsammanfattning. Rapportera under NQ, NR, NS, exakt de och inga andra.

## Regler
Som session 406 ## Regler (las output/spec/406_regelregister_kontrollplan.md). HELA SVITEN KORS INTE. Inga befintliga tester andras, tas bort eller skippas. Ingen produktkod andras utom .dockerignore (och sokvagar i startklart/ BARA om NQ visar att det ar enda losningen — da STOPP efter NQ och forslag). Inga kommandon mot servern. Docker finns inte pa Macen (bygg inte). Sakerhetsspärren fran 413 ar aktiv. Hanger eller misslyckas git push: STOPP och rapportera; las aldrig inloggningsuppgifter, dod inga processer.

## NQ — baslinje och kartlaggning
Krav output/ko/421/KLAR. git switch main, git pull --ff-only, HEAD = origin/main (alla 40 tecken). Baslinje. Visa .dockerignore och Dockerfile i sin helhet. Varfor utesluts data/ (git log -S'data/' -- .dockerignore, vad finns lokalt under data/ och hur stort, vad ar gitignorerat)? grep i startklart/, scripts/ och routes efter sokvagar som laser fran data/ (data/regler, data/byggr, data/... — lista fil:rad och om filen ar spårad i git). Vilka av dessa behovs i produktionen och saknas darfor i bilden (jamfor: hur fungerar data/byggr i produktion i dag — ligger den under startklart/data?). Skriv BASLINJE.

## NR — rattning och test
.dockerignore: behall uteslutningen av lokala/stora data, men ta med det som produktionen laser och som ar spårat i git (minst data/regler/), t.ex. med '!data/regler/' + '!data/regler/**' efter 'data/' (Docker-syntax; kontrollera ordningen). Inga andra andringar i .dockerignore. Nytt test tests/test_dockerbild_422.py: (1) tolkar .dockerignore med Dockers regler (pathspec-paketet om det finns, annars en egen tolkning av raderna inkl. '!' och '**', dokumentera) och kontrollerar att varje spårad fil (git ls-files) under data/regler/, docs/regler/ och varje data-fil som startklart/regelregister.py och startklart/rules/*.py laser SKULLE komma med i bilden; (2) att varje regel i data/regler/*.json har sin dokumentfil under docs/regler/ med i bilden; (3) negativt test: en paheittad .dockerignore med bara 'data/' ger fel for data/regler. Kor tests/test_dockerbild_422.py + tests/test_regelregister*.py + test_docs_storlek: 0 failed, 0 skipped. Nyckelord: dockerignore.

## NS — avslut
docs/ref/ko.md + CLAUDE.md (en rad var): 'Ny katalog som produktionen laser: kontrollera .dockerignore (test_dockerbild_422).' Commit med STATUS.md i SAMMA commit ('## Session 422 (2026-11-06) — data/regler med i Docker-bilden' overst, 'Senast uppdaterad: 2026-11-06 (session 422)', under 20000 byte). Push main. spegla_docs.py. granska.py --session 422 --bas <HEAD fran NQ, alla 40 tecken> sist; rapporten aven till output/korningar/422/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
Nyckelord: granska.
