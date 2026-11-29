# Session 680 — Skydd: minifiering av static/js/*.js i Docker-bygget (esbuild, eget byggsteg). Pa main, ingen deploy.

Las om den har filen efter varje kontextsammanfattning. Rapportera under BFF, BFG, BFH, exakt de och inga andra.

## Bakgrund
Max 2026-11-28: minifiering Godkanns (output/kartlaggning_649/rapport.md, Minifiering alternativ 1). Kallfilerna i repot forblir lasbara; bara den byggda bilden far minifierade filer med samma namn. Filerna ar klassiska skript som delar globala funktioner (onclick i index.html, anrop mellan filer). esbuild utan --bundle och utan --format byter INTE namn pa toppnivasymboler, bara lokala namn och blanksteg - det ar kravet. Ingen source map i bilden.

## BFF — Dockerfile och lokal minifiering
1. Finns output/ko/679/PAGAR utan KLAR eller AVBRUTEN: STOPP. git status ren pa main, git pull --ff-only (de20950 eller senare).
2. Dockerfile blir tva steg, i denna ordning:
   FROM node:20-slim AS jsmin
   WORKDIR /b
   COPY static/js/ /b/js/
   RUN npx --yes esbuild@0.24.2 js/*.js --minify --outdir=/b/out --log-level=warning
   FROM python:3.12-slim
   (oforandrade rader: apt-get, WORKDIR /app, requirements, pip, COPY . .)
   COPY --from=jsmin /b/out/ /app/static/js/
   CMD (oforandrad)
3. Lokal minifiering med exakt samma kommando: npx --yes esbuild@0.24.2 static/js/*.js --minify --outdir=/tmp/jsmin_680 --log-level=warning. Saknas npx: docker run --rm -v /Users/max/StartKlart/static/js:/b/js:ro -v /tmp/jsmin_680:/b/out node:20-slim npx --yes esbuild@0.24.2 /b/js/*.js --minify --outdir=/b/out. Saknas bada: STOPP (redovisa). Redovisa bytes fore/efter per fil och att antalet filer ar lika.
4. Kontroll: for varje fil, lista toppnivafunktioner (grep -o '^function [A-Za-z_$][A-Za-z0-9_$]*' i kallfilen) och verifiera att varje namn finns ordagrant i den minifierade filen. Saknas nagot: STOPP.
5. node --check pa varje minifierad fil (eller motsvarande i docker). Fel: STOPP.
Nyckelord: esbuild.

## BFG — svit med minifierade filer
1. cp -p static/js/*.js output/korningar/680/js_orig/ (backup). Kopiera /tmp/jsmin_680/*.js over static/js/.
2. Satt v=20261128a pa alla assets i static/index.html.
3. Sviten EXAKT EN GANG med de minifierade filerna: bash scripts/svit.sh 680. Godkant: failed == 0 eller bara kanda instabila (362, 475, 463, 355, 532).
4. Aterstall ALLTID kallfilerna efterat: cp -p output/korningar/680/js_orig/*.js static/js/. git diff --stat -- static/js ska vara tom. Annat: STOPP.
Nyckelord: minifierad.

## BFH — tester och commit
1. tests/test_dockerfile_python_306.py: forvantningen andras till att det SISTA FROM-steget ar exakt 'FROM python:3.12-slim' och att CMD ligger efter det (syftet oforandrat: runtime ar Python 3.12). Diff i rapporten.
2. Ny tests/test_minifiering_680.py: Dockerfile har 'FROM node:20-slim AS jsmin', esbuild med lasbar version (esbuild@0.24.2), '--minify', ingen '--bundle', ingen '--format', ingen 'sourcemap', och 'COPY --from=jsmin /b/out/ /app/static/js/' efter 'COPY . .'.
3. Riktat: tests/test_dockerfile_python_306.py tests/test_minifiering_680.py tests/test_dockerbild_422.py tests/test_cacheversion_519.py tests/test_js_regellogik.py.
4. Grona: commit pa main ('Ko 680: minifiering av static/js i Docker-bygget') med Dockerfile, static/index.html (cacheversion) och testfilerna, git push origin main. static/js/ ska vara oforandrad i commiten. Annars: spara git diff + nya filer till output/parkerat_680/, git checkout -- . och ta bort nya filer, STOPP.
5. Redovisa git show --stat HEAD.
Nyckelord: SAMLAT.
