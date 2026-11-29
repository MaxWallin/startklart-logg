# Session 681 — Minifiering omtag: klassa 680:s 78 fel, och om alla ar kallkodstester: Dockerfile-bygget pa main. Ingen deploy.

Las om den har filen efter varje kontextsammanfattning. Rapportera under BFI, BFJ, exakt de och inga andra.

## Bakgrund
680 (output/korningar/680/rapport.md - las den) korde sviten med minifierade filer i static/js: 4478 passed, 78 failed. Enligt 680 lasar de 78 testerna kallfilernas text (strangsokningar som id:'eldstad', var RV_STIL) och esbuild normaliserar citattecken/var-satser. Men i den riktiga losningen minifieras filerna BARA i Docker-bilden; repots static/js forblir kallkod, sa kallkodstesterna laser fortfarande kallkod och ar grona. Det som maste bevisas ar att inget BETEENDE-test (Playwright i webblasare, HTTP mot lokal server som serverar de minifierade filerna) foll. Arbetet ligger i output/parkerat_680/ (Dockerfile, index.html, working_diff.patch); loggar i output/korningar/680/ (svit_full.log, fasA.log, fasB1.log, fasB2.log).

## BFI — klassning (las-bart)
1. Finns output/ko/680/PAGAR utan KLAR eller AVBRUTEN: STOPP. git status ren pa main (de20950 eller senare), git pull --ff-only.
2. Ur output/korningar/680/svit_full.log och fas-loggarna: lista alla 78 FAILED (fil::test). For varje: raden dar det foll (ur traceback) och kategori:
   KALLKOD = assertion pa text som lasts fran en fil under static/js med open()/read_text()/Path (ingen webblasare, ingen HTTP);
   BETEENDE = allt annat (Playwright, page., expect_, TimeoutError, TestClient/requests, JS-fel i konsolen).
   Ar en traceback otydlig: BETEENDE.
3. Tabell + summa per kategori. Nyckelord: klassning.
4. BETEENDE > 0: STOPP (inget andras). Redovisa vilka beteenden som brots.

## BFJ — Dockerfile pa main (bara om BETEENDE == 0)
1. Ta Dockerfile ur output/parkerat_680/Dockerfile (tvastegs: node:20-slim AS jsmin, npx --yes esbuild@0.24.2 js/*.js --minify --outdir=/b/out, FROM python:3.12-slim ..., COPY . ., COPY --from=jsmin /b/out/ /app/static/js/, CMD). Jamfor med specen 680 BFF 2; avvikelse: STOPP.
2. static/index.html: v=20261128a pa alla assets.
3. tests/test_dockerfile_python_306.py: forvantningen andras till att det SISTA FROM-steget ar exakt 'FROM python:3.12-slim' och CMD ligger efter det. Ny tests/test_minifiering_680.py: Dockerfile har 'FROM node:20-slim AS jsmin', 'esbuild@0.24.2', '--minify', ingen '--bundle', ingen '--format', ingen 'sourcemap', och 'COPY --from=jsmin /b/out/ /app/static/js/' efter 'COPY . .'.
4. static/js/ andras INTE (git diff --stat -- static/js tom).
5. Sviten EXAKT EN GANG (kallkod i static/js): bash scripts/svit.sh 681. Godkant: failed == 0 eller bara kanda instabila (362, 475, 463, 355, 532).
6. Grona: commit pa main ('Ko 681: minifiering av static/js i Docker-bygget') med Dockerfile, static/index.html och de tva testfilerna, git push origin main. Annars: spara diff i output/parkerat_681/, git checkout -- . och ta bort nya filer, STOPP.
7. git show --stat HEAD.
Nyckelord: SAMLAT.
