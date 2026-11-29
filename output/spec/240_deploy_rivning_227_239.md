# Session 240 — Deploy av rivningen (227-239) till produktion, kontroll i fem kommuner. Godkänd av Max i chatten 2026-10-21 (08:25 deploy 227-230; 12:35 samlad deploy efter materialsteget; sista rad före start).

Läs om den här filen efter varje kontextsammanfattning. Rapportera under NY, NZ, OA, OB, OC, OD, exakt de och inga andra.

## Regler
- Läs CLAUDE.md, STATUS.md och docs/ref/ko.md först. All körning via bash scripts/k.sh. Rå utdata under varje beteckning, ordagrant ur logs/k.log.
- Ingen kod ändras. Bara STATUS.md, CLAUDE.md och docs/ under OC. CLAUDE.md: ändra bara hashen på raden 'Produktion kör commit ...', inget annat.
- Mot servern körs bara de kommandon som står ordagrant i prompten, vid sin beteckning. Tillåtet utöver dem: SELECT mot Neon, GET mot produktionssidan och scripts/e2e_prod.py utan --skicka.
- Inga mejl. Hemligheter skrivs aldrig ut; visa bara nyckelnamn.
- Fel under deploy eller kontroll: redovisa och föreslå, rätta inte, deploya inte om. /health svarar inte inom två minuter efter NZ: kör återställningen under NZ i prompten och STOPP.
- Varje fallet kommando redovisas med utdata. Orsak bara när utdata visar den, annars 'orsaken är inte fastställd'. Status OK bara när det prövats, exakt 'Status: OK'. Delvis gjort = AVVIKELSE. En skärmbild är bevis först när du öppnat den med Read och beskrivit den.
- Använd aldrig ScheduleWakeup eller Monitor; avsluta aldrig turen medan något kör. Döda aldrig processer utanför Playwrights egen Chromium. Opushade commits som inte är sessionens egna: STOPP.
- Commit och push utan fråga. Avsluta efter rapporten, utan frågor.

## Bakgrund
Produktion kör kod 968007b, serverns HEAD 97ce99a (deploy 226 + docs). Det som deployas (lokal HEAD = origin/main): 227-230 (rivning: pilotruta, heltal, snurra, avgiftstext, stavning, zip + nedladdningssida, foton som eget steg), 231-232 (docs/skript), 233 (testmiljö), 234 (skript/test; datan redan i Neon), 235 (Materialinventering.pdf), 236 (rivningskartan = Lantmäteriets ortofoto, OSM borta i rivning), 237 (steget Material i byggnaden), 238 (unik ortofotofil per förfrågan, en zoomkontroll, flygbild över hela kartan), 239 (eldstadens valrutor i materialsteget, zip-namn, överlapp i PDF). Inga nya miljövariabler eller migrationer väntas.

Testsviten (ca 35 min) körs i EN process: starta 'bash scripts/k.sh bash -c "python3 -m pytest tests/ -q > /tmp/svit_240.log 2>&1"' med Bash-verktygets run_in_background och vänta med upprepade förgrundskommandon 'bash scripts/k.sh python3 -c "import time; time.sleep(500)"' följt av tail på loggen tills slutraden finns.

Serverlogg (bara läsning): de första NZ-kommandona räknar i loggen sedan deploy 226 raderna 'discarding closed connection', 'DB-fel pa forsta forsok' och ' 503 ' på /api/generate/eldstad. Visa de tre talen.

Extra kontroller i OA (skärmbilder i output/e2e_prod_240/extra/, öppna alla med Read och beskriv):
1. Jøtul F 602 ECO: steg 2 visar 'Rökrörsdiameter 125 mm (enligt installationsanvisningen)'; rokror_f602.png.
2. Två av de 29 från 234: Jøtul F 105 B visar 125 mm och Jøtul F 620 B visar 150 mm, båda '(enligt installationsanvisningen)'; rokror_f105.png, rokror_f620.png.
3. Contura 510 Style oförändrad (150 mm enligt installationsanvisningen, ingen stosledtext); rokror_510.png.
4. Rivning 0117 MARGRETELUND 13:4, hela flödet: kartsteget visar Lantmäteriets flygbild över hela kartytan med exakt en zoomkontroll (rivning_karta.png); steget Material i byggnaden med eldstadens valrutor (rivning_material.png, även mobil 390x844 rivning_material_mobil.png); svar Asbest Ja 'Eternitplattor på fasad', Bly Vet ej, övriga Nej; zip laddas ner — lista medlemmarna och zip-namnet; sida 1 av Materialinventering som PNG (rivning_materialinv.png).
5. Rivning 0162 MENJA 6 (anmälan): zip-namn utan avslutande '_', medlemmar listas.
6. Produktionens HTML och JS (GET /, GET av alla script-src i index.html) innehåller inte 'openstreetmap' i rivningens filer; visa grep-resultatet per fil (attefallets kbInitMap får finnas kvar, redovisa).
7. Två GET /ortofoto för olika fastigheter (0117 MARGRETELUND 13:4 och 0162 MENJA 6) ger olika 'image'-sökvägar.
8. Startsidan oförändrad (Eldstad och Rivning stora kort, övriga 'Kommer snart').
POST /api/generate/eldstad: mät tiden en gång före e2e och en gång efter, med samma giltiga body som e2e_prod.py skickar.

## NY — förkontroll
Baslinje enligt CLAUDE.md. git switch main, git pull --ff-only. git status och git log --oneline -15 (HEAD = origin/main, annars STOPP; visa hashen). output/ko/239/KLAR ska finnas och git log origin/main ska innehålla 'feat(session239'; annars STOPP (inget mot servern, bara OD). git diff --stat 97ce99a..HEAD -- migrations/ requirements.txt Dockerfile .dockerignore docker-compose.yml startklart/config.py. Ny migration eller ny miljövariabel i config.py: STOPP. Nya paket: visa raderna. Starta servern i standardmiljö och kör hela sviten enligt Bakgrund; faller ett test: kör just det testet en gång till för sig; faller det igen: STOPP, bara OD. Ett test som går vid omkörningen redovisas som AVVIKELSE (instabilt) och stoppar inte. Visa git diff --stat 97ce99a..HEAD.

## NZ — deploy
Kör kommandona under NZ i prompten i ordning. Är serverns HEAD i första kommandot inte 97ce99a: STOPP, kör inget mer mot servern, bara OD. Visa serverloggens tre tal, serverns HEAD före (97ce99a) och efter (= lokal HEAD från NY), /health (200 med 'migrations: ok' inom två minuter), migrate.py --dry-run, GET /api/mejl/status (kundflode true), antal rader med ERROR eller Traceback i loggen sedan starten.

## OA — kontroll i fem kommuner (inget mejl)
Som IK i output/spec/203_deploy_201.md (läs den delen där), med utdata till output/e2e_prod_240/{kod}/ och mobil till output/e2e_prod_240/mobil/, plus de åtta extra kontrollerna ovan. Ändra inte e2e_prod.py; faller det, redovisa och rätta inte.
Godkänt per kommun: pilotrutan finns, fasadritningen i zip, guiden 1 sida (Danderyd högst 2 sidor), de fyra guidetexterna finns (Täby 0160 saknar Fakturamottagare/Medsökande enligt 154, godkänt), forhandsvisning: ok, sista sidan visar handlingarna.

## OB — montörsflödet stängt
GET / laddar kundflödet (pilotrutans text finns). POST /api/mejl/forhandsvisa med samma giltiga body som i 158 BA och 162 BS ger 404 (utan data ger 422, godkänt).

## OC — dokumenten
Dokumentregler i CLAUDE.md. STATUS.md: session 240 överst, 227-239 markeras deployade, serverloggens tre tal under 240 (STATUS-rubrik och Senast uppdaterad i samma commit). CLAUDE.md: bara hashen på raden 'Produktion kör commit ...'. Commit 'docs: uppdatera CLAUDE.md och STATUS.md' + push. Kör kommandot under OC i prompten (git pull på servern, ingen ombyggnad).

## OD — avslut
python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py, python3 scripts/kontrollera_integritet.py, python3 scripts/spegla_docs.py, cat output/docs/git_log.txt, bash scripts/server.sh status (stoppad). Sist: python3 scripts/granska.py --session 240 --bas 97ce99a. Skriv därefter rapporten.
