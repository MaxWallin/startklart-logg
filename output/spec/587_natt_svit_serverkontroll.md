# 587 — Natt 2026-11-22: svit.sh vagrar starta nar en lokal server med KUNDFLODE=1 redan lyssnar pa porten. Bara verktyg.

Nattsession (nattchatten 2026-11-22). Gren natt/2026-11-22, ALDRIG main. Bara scripts/svit.sh och en rapport. Ingen andring i startklart/, static/, tests/, data/, docs/regler, config/, hooken eller .claude/. Inga testandringar, inga nya testfiler. Ingen deploy, inga mejl, uvicorn/server.sh startas inte, HELA SVITEN KORS INTE, inget mot produktionen eller VPS, mot Neon ingenting. Lamna arbetskopian pa main, ren (AQG).

Bakgrund: 583 fick 17 fel for att en kvarstaende lokal server med KUNDFLODE=1 lyssnade pa 8000; svit.sh anvande den i fas A (halsa() ger 200, ingen omstart). Backlog prio 2.

## AQE — Gren
1. bash scripts/k.sh git status (ska vara ren; annars STOPP och redovisa). git fetch origin.
2. git checkout main && git pull --ff-only. Redovisa HEAD (vantat ebff6aa eller senare).
3. git checkout -b natt/2026-11-22 && git push -u origin natt/2026-11-22. Finns grenen redan: git checkout natt/2026-11-22. Hanger push: STOPP.
4. git branch --show-current fore varje commit (ska vara natt/2026-11-22).

## AQF — svit.sh: vagran vid KUNDFLODE=1-server
1. Las scripts/svit.sh hela. grep -rn 'svit.sh' tests/ scripts/ (redovisa beroenden).
2. Lagg till direkt efter MEJL_TRANSPORT-blocket (Session 563), fore KF_LISTA_FIL: LPIDS=$(lsof -ti:8000 -sTCP:LISTEN 2>/dev/null). For varje pid: om ps -E -p <pid> -o command= innehaller 'KUNDFLODE=1' (grep -q): skriv 'SVIT STOPP: lokal server med KUNDFLODE=1 lyssnar pid=<pid>' till stdout och till $LOGG, exit 4. Doda ingenting. Kommentar '# Session 587: ...'. Ingen annan andring; PID-laset, faserna, fas B:s egen KUNDFLODE=1-server och loggarna oforandrade.
3. bash -n scripts/svit.sh.
4. Prov BARA vagran-grenen:
   a) lsof -ti:8000 -sTCP:LISTEN ska vara tomt och /tmp/startklart_svit.pid ska saknas; annars STOPP for provet (doda inget, redovisa).
   b) I ETT k.sh-anrop: bash -c "KUNDFLODE=1 python3 -c 'import http.server,threading;s=http.server.HTTPServer((\"127.0.0.1\",8000),http.server.BaseHTTPRequestHandler);threading.Timer(25,s.shutdown).start();s.serve_forever()' & sleep 2; bash scripts/svit.sh 587; echo exit=\$?; wait" -> ska ge 'SVIT STOPP: lokal server med KUNDFLODE=1' och exit=4. Atervander anropet inte inom 60 s: STOPP.
   c) Efter provet: lsof -ti:8000 -sTCP:LISTEN tomt, /tmp/startklart_svit.pid saknas, ps aux | grep -c '[p]ytest' oforandrat, /tmp/svit_587.log innehaller bara MEJL_TRANSPORT- och STOPP-raden. Startar pytest, vack_neon eller server.sh: STOPP och redovisa (doda inget).
5. Prova ALDRIG grenen som startar sviten.
6. Kor testfilerna ur punkt 1 som namner svit.sh med bash scripts/k.sh python3 -m pytest <fil> -q. git diff --stat: bara scripts/svit.sh. Commit 'Natt: svit.sh vagrar vid KUNDFLODE=1-server (587)' + push origin natt/2026-11-22.

## AQG — Avslut
bash scripts/k.sh python3 -m pytest tests/test_docs_storlek.py -q. granska.py med --bas <origin/main HEAD> MEDAN natt/2026-11-22 ar utcheckad (fore checkout main). Rapport output/korningar/587/rapport.md med AQE-AQF, varje fallet kommando med tid, Forslag sist. Darefter git checkout main (ren, HEAD = origin/main). Sist i rapporten: HEAD natt/2026-11-22, origin/natt/2026-11-22, origin/main, git branch --show-current (main), ls /tmp/startklart_svit.pid (ska saknas), sedan raden 'SAMLAT: OK' eller 'SAMLAT: STOPP'.
