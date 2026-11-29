# Session 287 — Deploy av 285 + 286 (pilotkod: startklart.ai kräver pilotkod; startsidan med korten syns, kodruta överst; adminsida /pilotkoder) till produktion + första pilotkoderna i databasen. Godkänd av Max i chatten 2026-10-26 (se beslutsloggen).

Läs om den här filen efter varje kontextsammanfattning. Rapportera under VL, VM, VN, VO, VP, VQ, exakt de och inga andra.

## Regler
- Läs CLAUDE.md, STATUS.md och docs/ref/ko.md först. All körning via bash scripts/k.sh. Rå utdata under varje beteckning, ordagrant ur logs/k.log.
- Ingen kod ändras. Bara STATUS.md, CLAUDE.md och docs/ under VP. CLAUDE.md: ändra bara hashen på raden 'Produktion kör commit ...', inget annat.
- Mot servern körs bara de kommandon som står ordagrant i prompten, vid sin beteckning. Tillåtet utöver dem: SELECT mot Neon, GET mot produktionssidan, POST /api/pilot/kod med e2e-koden (ur fil), scripts/e2e_prod.py utan --skicka och Playwright (channel='chrome') genom webbgränssnittet. Inga direkta POST-anrop mot produktionens API utöver det som står här. Stäng ALDRIG av TLS-verifiering (ingen CERT_NONE, ingen verify=False, inget -k).
- Inga mejl. Hemligheter och pilotkoder skrivs aldrig ut (inte heller i rapporten); visa bara nyckelnamn och kodernas namn. Koden eldanorrtälje får nämnas (Max har gett den).
- Deploy bara 07:00-22:59 svensk tid; är klockan efter 22:59 när VM ska börja: STOPP, inget mot servern, bara VQ.
- Fel under deploy eller kontroll: redovisa och föreslå, rätta inte, deploya inte om. /health svarar inte inom två minuter efter VM: kör återställningen under VM i prompten och STOPP.
- Varje fallet kommando redovisas med utdata. Orsak bara när utdata visar den, annars 'orsaken är inte fastställd'. Status OK bara när det prövats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. En skärmbild eller PDF-bild är bevis först när du öppnat den med Read och beskrivit den.
- Använd aldrig ScheduleWakeup eller Monitor; avsluta aldrig turen medan något kör. Döda aldrig processer utanför Playwrights egen Chromium. Opushade commits som inte är sessionens egna: STOPP. Playwright mot produktion: page.goto med wait_until='domcontentloaded'.
- Commit och push utan fråga. Avsluta efter rapporten, utan frågor.

## Bakgrund
Produktion kör kod 00b7a34, serverns HEAD 9fba4b1 (deploy 283 + docs). Det som deployas (lokal HEAD = origin/main): 285 (2b9a9e9: middleware _pilot_gate — /api/* utom /health och /api/pilot/* kräver giltig cookie sk_pilot när PILOTSPARR saknas eller är 1; migrations/005_pilotkod.sql; routes/pilotkod.py; startklart/config/ (config.py flyttad till config/__init__.py) + pilotadmin.json; scripts/pilotkod.py) och 286 (startsidan med korten synlig utan kod, kodrutan överst; Kod-kolumn på /pilotkoder; ev. migrationsändring). Produktionen får inga nya miljövariabler: spärren är PÅ direkt efter deploy. Ny migration väntas (005 och ev. 006); containern kör den vid start (/health migrations: ok), migrate.py --dry-run efter deploy ska säga att inga är okörda.

Efter deploy (VM) läggs koderna in i produktionens databas med scripts/pilotkod.py — kommandona står ordagrant i prompten under VM och körs lokalt på Macen mot Neon (inte via ssh), med koden för e2e läst ur lokal_hemligt/pilotkod_e2e.txt (skrivs aldrig ut). Kör först utan --skriv (torrkörning), visa utdata, sedan med --skriv. Därefter pilotkod.py lista (namn/aktiv/antal, inga koder).

Chrome i kön saknar internet ca 31 min efter hela sviten. Ordning: (1) python3 -m scripts.chrome_preflight en gång först i VL (redovisa, stoppar inte). (2) Svit. (3) Deploy + koder (VM). (4) Stoppa lokala servern, avsluta Playwrights egna Chromium-processer, kör python3 -m scripts.chrome_preflight var 5:e minut ('bash scripts/k.sh python3 -c "import time; time.sleep(300)"' mellan) tills OK, högst 40 min. (5) Först då VN. Faller preflighten i 40 min: AVVIKELSE, hoppa över VN:s Playwright-delar men gör GET/POST-kontrollerna (punkt 1-3 nedan går med Playwrights ctx.request eller requests, inte urllib), fortsätt med VO-VQ. Chrome args=['--no-proxy-server'] i ALLA Playwright-körningar mot produktion (scripts/pw_prod.py). e2e_prod.py via omslag output/e2e_prod_287/kor.py som output/e2e_prod_283/kor.py (e2e_prod/pw_prod läser koden ur lokal_hemligt/ sedan 285), med --rokkanal befintlig --takform sadeltak --vagghojd 2,7 --taklutning 27 --skorsten-over-nock 1,0. 0115/0117 kan falla på e2e-skriptets klick (känt): redovisa, rätta inte.

Testsviten (ca 35 min) i EN process: 'bash scripts/k.sh bash -c "python3 -m pytest tests/ -q > /tmp/svit_287.log 2>&1"' med nohup ... & disown och upprepade förgrundskommandon 'bash scripts/k.sh python3 -c "import time; time.sleep(500)"' + tail tills slutraden finns.

Serverlogg (bara läsning): de första VM-kommandona räknar i loggen sedan deploy 283 raderna 'discarding closed connection', 'DB-fel pa forsta forsok' och ' 503 ' på /api/generate/eldstad.

Kontroller i VN (filer i output/e2e_prod_287/extra/; bilder öppnas med Read och beskrivs):
1. Utan cookie: GET / 200 och sidan innehåller pilotrutan och korten (startsida_utan_kod_dator.png, _iphone.png 390x844).
2. Utan cookie: POST /api/generate/eldstad (tom body räcker) ger 401 med {pilot: 'kod_kravs'}; GET /api/actions/kommunkrav/0160 ger 401. /health 200.
3. Fel kod via kodrutan: 'Koden stämmer inte.' (fel_kod.png). Rätt kod: e2e-koden ur filen via kodrutan i Playwright → rutan försvinner, Eldstad-kortet öppnar flödet (ratt_kod.png).
4. Svarshuvuden från GET /: finns cf-ray (sajten bakom Cloudflare-proxy)? Redovisa ja/nej ordagrant (bara rubriknamnen).
5. /pilotkoder utan cookie visar kodrutan, inte listan (pilotkoder_utan_kod.png).
6. e2e fem kommuner med kod enligt Godkänt nedan.

## VL — förkontroll
Baslinje enligt CLAUDE.md. git switch main, git pull --ff-only. Ospårade mappar startklart/data/byggnad_*/ och startklart/data/fi_*/ (kända, från lokal server, 286) stoppar inte: redovisa dem och fortsätt; allt annat ospårat eller ändrat: STOPP. git status och git log --oneline -8 (HEAD = origin/main, annars STOPP; visa hashen). output/ko/286/KLAR ska finnas och git log origin/main ska innehålla 'session285' och 'session286'; annars STOPP (inget mot servern, bara VQ). git diff --stat 9fba4b1..HEAD -- migrations/ requirements.txt Dockerfile .dockerignore docker-compose.yml startklart/config.py startklart/config/ (visa; väntat: migrations/005 (+ ev. 006) och config-flytten; requirements/Dockerfile/docker-compose ändrade: STOPP). Kontrollera att lokal_hemligt/pilotkod_e2e.txt finns (wc -c; innehållet visas aldrig) och att git check-ignore träffar den. Starta servern i standardmiljö och kör hela sviten enligt Bakgrund; faller ett test: kör just det testet en gång till för sig; faller det igen: STOPP, bara VQ. Ett test som går vid omkörningen redovisas som AVVIKELSE (instabilt) och stoppar inte. Visa git diff --stat 9fba4b1..HEAD.

## VM — deploy och första koderna
Kör kommandona under VM i prompten i ordning. Är serverns HEAD i första kommandot inte 9fba4b1: STOPP, kör inget mer mot servern, bara VQ. Visa serverloggens tre tal, serverns HEAD före (9fba4b1) och efter (= lokal HEAD från VL), /health (200 med 'migrations: ok' inom två minuter), migrate.py --dry-run EFTER (inga okörda), GET /api/mejl/status med e2e-cookie (kundflode true; utan cookie väntas 401 — redovisa båda), antal rader med ERROR eller Traceback i loggen sedan starten.

Sist under VM: pilotkod.py-kommandona ur prompten (torrkörning, skriv, lista).

## VN — kontroll med och utan kod (inget mejl)
Först när preflighten efter deploy är OK (Bakgrund punkt 4). Kontrollerna 1-5 i Bakgrund, sedan e2e som IK i output/spec/203_deploy_201.md (läs den delen där), med utdata till output/e2e_prod_287/{kod}/. Rapporten nämner aldrig e2e-koden. Ändra inte e2e_prod.py; faller det, redovisa och rätta inte.
Godkänt per kommun: pilotrutan finns, fasadritningen i zip, guiden 1 sida (Danderyd högst 2 sidor), forhandsvisning: ok, sista sidan visar handlingarna.

## VO — montörsflödet stängt
GET / laddar kundflödet (pilotrutans text finns). Med e2e-cookie: POST /api/mejl/forhandsvisa med samma giltiga body som i 158 BA och 162 BS ger 404.

## VP — dokumenten
Dokumentregler i CLAUDE.md. STATUS.md: session 287 överst, 285 och 286 markeras deployade, pilotkodernas namn (inte koder), serverloggens tre tal under 287 (STATUS-rubrik och Senast uppdaterad i samma commit). CLAUDE.md: bara hashen på raden 'Produktion kör commit ...'. Commit 'docs: uppdatera CLAUDE.md och STATUS.md' + push. Kör kommandot under VP i prompten (git pull på servern, ingen ombyggnad).

## VQ — avslut
python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py, python3 scripts/kontrollera_integritet.py, python3 scripts/spegla_docs.py, cat output/docs/git_log.txt, bash scripts/server.sh status (stoppad). Sist: python3 scripts/granska.py --session 287 --bas 9fba4b1. Skriv därefter rapporten.
