# Session 298 — Deploy av 290-297 (hooken, rivningens varning + lista ur zip, en pilotruta, Jotul F 100-texten) + uppdatering och omstart av VPS:en. Godkand av Max i chatten 2026-10-27 (se beslutsloggen).

Las om den har filen efter varje kontextsammanfattning. Rapportera under WX, WY, WZ, XA, XB, XC, exakt de och inga andra.

## Regler
- Som output/spec/287b_deploy_pilotkod.md ## Regler (las den), med dessa andringar: ingen pilotkod laggs in, inga kommandon mot Neon utom SELECT och migrate.py --dry-run pa servern. Mot servern bara kommandona i prompten, ordagrant, vid sin beteckning. Kommandot 'uptime ...' efter omstarten far upprepas hogst 6 ganger med 'bash scripts/k.sh python3 -c "import time; time.sleep(60)"' emellan tills ssh svarar.
- Deploy bara 07:00-22:59 svensk tid; ar klockan efter 22:59 nar WY ska borja: STOPP, inget mot servern, bara XC.
- /health svarar inte inom fem minuter efter omstarten (WY) eller inom tva minuter efter koddeployen (WZ): kor aterstallningen i prompten och STOPP.

## Bakgrund
Produktion kor kod 1d43dc5, serverns HEAD 7beda34. Det som deployas (lokal HEAD = origin/main): 290 (hooken, .gitignore — paverkar inte produkten), 292 (rivningens varning nar materialinventering saknas, en pilotruta pa startsidan), 293 (sista sidans lista bara med filer som finns i zip), 296 (bara skript + docs; datan finns redan i Neon), 297 (F 100 ECO.2: rokror_alternativ_mm ur datafil, texten 'Rökrörsdiameter 150 mm (125 mm går också enligt tillverkaren)'). Inga migrationer vantas; requirements.txt, Dockerfile, docker-compose.yml och migrations/ ska vara oforandrade sedan 7beda34 (andrat: STOPP).
Max godkande 2026-10-27 14:05 ocksa: apt-uppgradering (~55 paket) och omstart av VPS:en (reboot-required finns). Ordning: uppgradering och omstart FORE koddeployen, sa att ett fel vid omstarten syns med gammal kod.
Chrome i kon: samma ordning som 287b Bakgrund (preflight i WX, svit, deploy, preflight var 5:e min hogst 40 min, sedan XA). e2e_prod.py via omslag output/e2e_prod_298/kor.py som output/e2e_prod_288/kor.py med --rokkanal befintlig --takform sadeltak --vagghojd 2,7 --taklutning 27 --skorsten-over-nock 1,0; e2e-koden lases ur lokal_hemligt/pilotkod_e2e.txt och visas aldrig. 0115/0117 kan falla pa skriptets klick (kant): redovisa.

## WX — forkontroll
Baslinje enligt CLAUDE.md. git switch main, git pull --ff-only, HEAD = origin/main (visa). git log origin/main ska innehalla session290, session292, session293, session296 och session297, och output/ko/297/KLAR ska finnas; annars STOPP (bara XC). git diff --stat 7beda34..HEAD -- migrations/ requirements.txt Dockerfile .dockerignore docker-compose.yml (ska vara tom; annars STOPP). git diff --stat 7beda34..HEAD. python3 -m scripts.chrome_preflight en gang. Hela sviten (nohup + disown, sleep 500 + tail); faller ett test: kor det en gang till for sig; faller det igen: STOPP, bara XC.
Nyckelord: passed.

## WY — uppgradering och omstart
Kommandona under WY i prompten i ordning. Ar serverns HEAD i forsta kommandot inte 7beda34: STOPP, inget mer mot servern, bara XC. Redovisa serverloggens tre tal (sedan deploy 287), apt-utdatans sista rader, att reboot-kommandot bryter ssh (vantat), uptime efter omstarten (nagra minuter), reboot-required borta, containern uppe och GET https://startklart.ai/health 200 (Playwrights ctx.request eller requests, inte urllib).
Nyckelord: uptime.

## WZ — koddeploy
Kommandona under WZ i prompten i ordning. Visa serverns HEAD efter (= lokal HEAD), /health 200 med 'migrations: ok' inom tva minuter, migrate.py --dry-run (inga okorda), ERROR/Traceback sedan start.
Nyckelord: migrations.

## XA — kontroll i produktion (inget mejl)
Forst nar preflighten efter deploy ar OK. Filer i output/e2e_prod_298/extra/; bilder oppnas med Read och beskrivs.
1. Utan cookie: GET / 200, EN pilotruta med kodfalt och den aldre texten under (startsida_utan_kod_dator.png, _iphone.png 390x844). /api/generate/eldstad utan cookie 401.
2. Med e2e-kod via kodrutan: rutan visar bara den aldre texten (startsida_med_kod.png).
3. Eldstad steg 2 med e2e-kod: Jotul F 100 ECO.2 LL visar texten exakt enligt Bakgrund + Justera (f100.png); Jotul F 205 V2 visar 'Rökrörsdiameter 150 mm (tillverkarens uppgift)' (f205.png).
4. Rivning Danderyd (som 278) utan materialsteget: sista sidan visar varningen och ingen Materialinventering-rad; zip-antalet stammer med listan (rivning_utan_material.png).
5. e2e fem kommuner som i 287b VN (forhandsvisning: ok, fasadritning i zip, guide 1 sida, Danderyd hogst 2).
Nyckelord: e2e_prod_298.

## XB — dokumenten
STATUS.md: session 298 overst, 290-297 markeras deployade, VPS uppgraderad och omstartad (karna fore/efter), serverloggens tre tal (STATUS-rubrik och Senast uppdaterad i samma commit). CLAUDE.md: bara hashen pa raden 'Produktion kor commit ...'. Commit 'docs: uppdatera CLAUDE.md och STATUS.md' + push. Kor kommandot under XB i prompten.
Nyckelord: COMMITS.

## XC — avslut
python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py, python3 scripts/kontrollera_integritet.py, python3 scripts/spegla_docs.py, cat output/docs/git_log.txt, bash scripts/server.sh status (stoppad). Sist: python3 scripts/granska.py --session 298 --bas 7beda34. Skriv darefter rapporten.
Nyckelord: granska.
