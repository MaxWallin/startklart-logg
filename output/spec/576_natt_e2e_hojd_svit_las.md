# 576 — Natt 2026-11-21: 564 --befintlig-hojd manuellt in i scripts/e2e_prod.py + PID-las i scripts/svit.sh + kontroll login.grandid.com. Bara verktyg.

Nattsession (nattchatten 2026-11-21). Gren natt/2026-11-21, ALDRIG main. Bara verktyg (scripts/) och en rapport. Ingen andring i startklart/, static/, tests/, data/, docs/regler, config/, hooken eller .claude/. Inga testandringar, inga nya testfiler. Ingen deploy, inga mejl, ingen server startas, HELA SVITEN KORS INTE, inget mot produktionen eller VPS, mot Neon ingenting. Deploy 575 kor fran main efter 07:00: lamna arbetskopian pa main, ren (APC).

## AOY — Gren
1. bash scripts/k.sh git status (ska vara ren; annars STOPP och redovisa). git fetch origin.
2. git checkout main && git pull --ff-only. Redovisa HEAD (vantat 314703b eller senare).
3. git checkout -b natt/2026-11-21 && git push -u origin natt/2026-11-21. Finns grenen redan: git checkout natt/2026-11-21. Hanger push: STOPP.
4. git branch --show-current fore varje commit (ska vara natt/2026-11-21).

## AOZ — scripts/e2e_prod.py --befintlig-hojd (manuellt, backlog prio 3)
Bakgrund: 564 (commit 08b28f3 pa origin/natt/2026-11-19) lade till flaggan --befintlig-hojd; cherry-pick 570 gav konflikt mot 567e. Ingen cherry-pick nu.
1. git show 08b28f3 -- scripts/e2e_prod.py (las diffen). git diff 08b28f3^ origin/main -- scripts/e2e_prod.py (vad main andrat sedan).
2. Har main redan en flagga som fyller befintlig_skorsten_hojd_over_tak_m: andra inget, redovisa fil:rad.
3. Annars: for in samma funktion for hand i nuvarande scripts/e2e_prod.py: valfri --befintlig-hojd (float, meter, standard None), fylls bara nar flaggan anges och faltet finns i steget; utan flaggan exakt som i dag. Selektorn ur static/ (grep -rn 'befintlig_skorsten_hojd_over_tak_m' static/), gissa inte. Hogst 60 rader per Edit.
4. python3 -m py_compile scripts/e2e_prod.py. python3 scripts/e2e_prod.py --help ska visa --befintlig-hojd (kor INGET mot produktionen, bara --help).
5. grep -ln 'e2e_prod' tests/: kor varje sadan fil med bash scripts/k.sh python3 -m pytest <fil> -q (ingen fil: redovisa).
6. git diff --stat: bara scripts/e2e_prod.py. Commit 'Natt: e2e_prod --befintlig-hojd manuellt (576, ersatter 564/570)' + push origin natt/2026-11-21.

## APA — scripts/svit.sh PID-las (backlog prio 2, 565e fick tre parallella sviter)
1. Las scripts/svit.sh hela. grep -rn 'svit.sh' tests/ scripts/ (redovisa beroenden).
2. Lagg till forst i skriptet, fore Neon-uppvarmning, server och pytest: lasfil /tmp/startklart_svit.pid. Finns den och processen lever (ps -p <pid> >/dev/null): skriv 'SVIT KOR REDAN pid=<pid>' till stderr och exit 3. Annars skriv $$ till filen och trap som tar bort filen pa EXIT (bara om filen innehaller $$). Ingen annan andring i svit.sh; STOPP-reglerna, faserna och loggarna oforandrade.
3. bash -n scripts/svit.sh.
4. Prov BARA vagran-grenen: printf '1\n' > /tmp/startklart_svit.pid; bash scripts/svit.sh 576 ; echo exit=$? -> ska ge exit=3 och 'SVIT KOR REDAN pid=1' utan att nagot annat startat (ps aux | grep -c pytest fore och efter, /tmp/svit_576.log ska inte finnas). Sedan rm /tmp/startklart_svit.pid. Startar nagot annat an vagran: STOPP och redovisa (doda inget).
5. Prova ALDRIG den gren som startar sviten.
6. Kor tester ur punkt 1 som namner svit.sh (bash scripts/k.sh python3 -m pytest <fil> -q). Commit 'Natt: PID-las i svit.sh (576)' + push origin natt/2026-11-21.

## APB — Kontroll login.grandid.com (bara lasning)
grep -n -i 'grandid' config/playwright_origins_bas.txt och grep -rn -i 'grandid' config/ scripts/ tests/ (fil:rad). Redovisa om den finns, med vilken kalla/kommentar och vilken commit som lade in den (git log -S 'grandid' --oneline -- config/). Andra ingenting.

## APC — Avslut
bash scripts/k.sh python3 -m pytest tests/test_docs_storlek.py -q. Rapport output/korningar/576/rapport.md med AOY-APB, varje fallet kommando med tid, Forslag sist. granska.py sist. Darefter git checkout main (ren, HEAD = origin/main). Sist i rapporten: HEAD natt/2026-11-21, origin/natt/2026-11-21, origin/main, git branch --show-current (main), ls /tmp/startklart_svit.pid (ska saknas), sedan raden 'SAMLAT: OK' eller 'SAMLAT: STOPP'.
