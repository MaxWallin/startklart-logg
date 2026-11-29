AVSLUTSRAPPORT session 399 — Deploy av 395-398 + kontroll i produktion

## KE — förkontroll

Status: OK

Baslinje, HEAD, diff och sviten.

```
BASLINJE anvander HEAD 65d0133d2a57d50b783d6f4fbe43a98541ccff58
BASLINJE OK
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.
HEAD = origin/main = 65d0133d2a57d50b783d6f4fbe43a98541ccff58
```

Diff mot cc12ea1 — migration/docker-filer orörda:

```
$ git diff --stat cc12ea1..HEAD -- migrations/ requirements.txt .dockerignore docker-compose.yml Dockerfile
(tom)
```

Lokal server + svit via `scripts/svit.sh 399`:

```
SERVER OK
GET /health -> 200
...
SKIPPED [4] tests/test_pdf_layout_370.py:255: ingen innervagg
SKIPPED [1] tests/test_kundguide_r5.py:115: qrcode-paketet installerat men ska ej användas
SKIPPED [1] tests/test_rivning_karta_238.py:240: flygbildslaget provas bara med KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_karta_238.py:256: flygbildslaget provas bara med KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_pilot_laddning_257.py:112: laddning_syns_och_doljs provas bara med KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_karttext_260.py:35: session 268: HTML-default ar gratt; "gult"-texten satts dynamiskt av map.js vid KARTBAKGRUND=flygbild
3142 passed, 9 skipped, 51 warnings in 1210.57s (0:20:10)
SVIT RESULTAT: passed=3142 failed=0 skipped=9
```

3142 passed, 0 failed, 9 skipped (de kända från deploy 381). Över spec-krav 3138 passed.

## KF — deploy

Status: OK

Server HEAD före = cc12ea1 OK. Serverloggens tre tal, diskfritt, bygget, HEAD efter, Python, /health, migrate dry-run, ERROR/Traceback.

```
$ ssh root@89.167.47.25 'cd /opt/startklart && git rev-parse --short HEAD'
cc12ea1

$ ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c "discarding closed connection"'
0

$ ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c "DB-fel pa forsta forsok"'
0

$ ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs web | grep -c -E "/api/generate/eldstad.* 503"'
0

$ ssh root@89.167.47.25 'df -h /'
Filesystem      Size  Used Avail Use% Mounted on
/dev/sda1        38G   22G   15G  60% /

$ ssh root@89.167.47.25 'docker tag startklart-web:latest startklart-web:fore399'
(ok)

$ ssh root@89.167.47.25 'cd /opt/startklart && git pull && time docker compose up -d --build && git rev-parse --short HEAD'
Updating cc12ea1..65d0133
Fast-forward
 ... (15 filer, 667 insertions, 40 deletions)
#11 naming to docker.io/library/startklart-web:latest done
 web  Built
 Container startklart-web-1  Recreated
 Container startklart-web-1  Started
65d0133

real	0m7.474s

$ ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web python3 --version'
Python 3.12.16

$ curl -s https://startklart.ai/health
{"status":"ok","auth":"ok","migrations":"ok","storage":"r2"}

$ ssh root@89.167.47.25 'cd /opt/startklart && docker compose exec -T web python3 scripts/migrate.py --dry-run'
Inga okorda migrationer.

$ ssh root@89.167.47.25 'cd /opt/startklart && docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"'
0
```

Bygget 7.474s < 15 min. /health 200 med `migrations:ok` inom fem minuter (första försöket).

## KG — kontroll efter deploy

Status: AVVIKELSE (punkt 4 preflight; punkt 1-3 OK)

Punkt 1 — requests-sonder:

```
$ curl -s -o /dev/null -w 'GET /: %{http_code}\n' https://startklart.ai/
GET /: 200
$ curl -s https://startklart.ai/ | grep -o 'pilot' | head -1
pilot
$ curl -s -o /dev/null -w 'POST /api/pilot/kod fel kod: %{http_code}\n' -X POST https://startklart.ai/api/pilot/kod -H 'Content-Type: application/json' -d '{"kod":"PAHITTAT1234"}'
POST /api/pilot/kod fel kod: 401
$ curl -s -o /dev/null -w '/api/generate/eldstad utan cookie: %{http_code}\n' -X POST https://startklart.ai/api/generate/eldstad -H 'Content-Type: application/json' -d '{}'
/api/generate/eldstad utan cookie: 401
```

Punkt 2 — serverad ui.js/index.html:

```
$ curl -s https://startklart.ai/static/js/ui.js | grep -n 'bygga_nytt' | head
177:  { id:'bygga_nytt', label:'Bygga nytt',
253:  CATS.filter(function(cat) { return cat.id !== 'riva' && cat.id !== 'bygga_nytt'; }).forEach(function(cat) {

$ grep -nE 'rokkanal.*invandig|Kommer snart' /tmp/idx.html | head
678:          <input type='radio' name='rokkanal' value='invandig' disabled>
682:            <span class='cat-soon'>Kommer snart</span>

$ sed -n '955,975p' /tmp/idx.html
        <div class='ruta-grid ruta-grid-rad' style='--rad-kolumner:4' id='eld-rum-seg'>
          <button type='button' class='seg-btn active' data-value='Vardagsrum' aria-pressed='true'>Vardagsrum</button>
          <button type='button' class='seg-btn' data-value='Kök' aria-pressed='false'>Kök</button>
          <button type='button' class='seg-btn' data-value='Sovrum' aria-pressed='false'>Sovrum</button>
          <button type='button' class='seg-btn' data-value='Annat' aria-pressed='false'>Annat</button>
...
        <div class='ruta-grid ruta-grid-rad' style='--rad-kolumner:4' id='eld-rum-ov-seg'>
          <button type='button' class='seg-btn active' data-value='Sovrum' aria-pressed='true'>Sovrum</button>
          <button type='button' class='seg-btn' data-value='Vardagsrum' aria-pressed='false'>Vardagsrum</button>
          <button type='button' class='seg-btn' data-value='Kök' aria-pressed='false'>Kök</button>
          <button type='button' class='seg-btn' data-value='Annat' aria-pressed='false'>Annat</button>
...
        <input type='hidden' id='eld-rum-ov' value='Sovrum'>

$ grep -c Hall /tmp/idx.html
0
```

Punkt 3 — e2e med pilotkod via `output/e2e_prod_399/kg3.py`:

```
510 Style produkt_id: af71c0eb-03d7-477a-ac54-0213a4a6d95e
A LAHALL 510 Style befintlig +ov Sovrum status: 200
zip: eldstad_taby_lahall_12_9_8513f781/taby_lahall_12_9_eldstad.zip
zip members: ['kundguide.pdf', '1_Situationsplan.pdf', '2_Planritning.pdf', '3_Prestandadeklaration_eldstad.pdf', '4_Kontrollplan.pdf']
Planritning innehaller Sovrum: True
B MARUM 8:32 status: 200
```

Punkt 4 — Chrome preflight föll. AVVIKELSE: Förväntat preflight OK + e2e fem kommuner; fick preflight-fel i tre varianter × två omgångar (`TimeoutError: Page.goto: Timeout 30000ms exceeded. navigating to "https://example.com/" waiting until "domcontentloaded"`). Enligt spec: ingen e2e vid preflight-fel.

```
variant=ny_profil omg=1 status=None ms=31609 fel=TimeoutError('Page.goto: Timeout 30000ms exceeded.\nCall log:\n  - navigating to "https://example.com/", waiting until "domcontentloaded"\n')
variant=no_proxy omg=1 status=None ms=31184 fel=TimeoutError(...)
variant=default omg=1 status=None ms=31213 fel=TimeoutError(...)
variant=ny_profil omg=2 status=None ms=31897 fel=TimeoutError(...)
variant=no_proxy omg=2 status=None ms=31538 fel=TimeoutError(...)
variant=default omg=2 status=None ms=31209 fel=TimeoutError(...)
FEL: ingen variant lyckades
```

Inga bilder tagna (preflight föll). e2e_prod_399.

## KH — dokumenten

Status: OK

STATUS.md: session 399 överst med KE/KF/KG/KH/KI, session 395 flyttad till `docs/status_arkiv.md` (överst), 395-398 markerade deployade i Nästa, `Senast uppdaterad: 2026-11-04 (session 399)`. CLAUDE.md: `Produktion kor commit` hash `35dbb31` -> `65d0133` (rad 211).

COMMITS:

```
$ git add STATUS.md docs/status_arkiv.md CLAUDE.md
$ git commit -m 'docs: uppdatera CLAUDE.md och STATUS.md'
[main 0732215] docs: uppdatera CLAUDE.md och STATUS.md
 3 files changed, 20 insertions(+), 10 deletions(-)

$ git push origin main
   65d0133..0732215  main -> main

$ ssh root@89.167.47.25 'cd /opt/startklart && git pull'
Updating 65d0133..0732215
Fast-forward
 CLAUDE.md            |  2 +-
 STATUS.md            | 21 ++++++++++++---------
 docs/status_arkiv.md |  7 +++++++
 3 files changed, 20 insertions(+), 10 deletions(-)
   65d0133..0732215  main       -> origin/main
```

## KI — avslut

Status: OK

```
$ python3 scripts/pilotklart.py
...
Totalt: 5/5 PASS
rapport.txt -> /Users/max/StartKlart/output/pilotklart/rapport.txt
kontroll.pdf -> /Users/max/StartKlart/output/pilotklart/kontroll.pdf

$ python3 scripts/sok_personnummer.py
Inga personnummer hittade.

$ python3 scripts/kontrollera_integritet.py
OK : Inga soknamn-kollisioner
OK : Inga kandidat-rader kan uppgraderas till verifierad
OK : Parserns nummer matchar registret dar formatet ar giltigt
RESULTAT: OK

$ python3 scripts/spegla_docs.py
Speglat 36 filer till /Users/max/StartKlart/output/docs

$ tail -5 output/docs/git_log.txt
0cd1642 docs(session384): kartlaggning rokror faktaruta
2ae5b90 docs: presentationsbilder lokalt (session 383)
5d78f10 docs: uppdatera CLAUDE.md och STATUS.md

git status --short

$ bash scripts/server.sh status
stoppad

$ lsof -ti:8000
port 8000 fri

$ python3 scripts/granska.py --session 399 --bas cc12ea1
SKREV /Users/max/StartKlart/output/granskning/399.md
```

granska. Fallna kommandon (från arkivloggar sedan cc12ea1 — alla tidigare sessioner 391-398):

- 2026-11-04T13:18:57Z
- 2026-11-04T13:19:32Z
- 2026-11-04T13:23:00Z
- 2026-11-04T14:10:42Z
- 2026-11-04T15:54:31Z
- 2026-11-04T16:12:09Z
- 2026-11-04T16:12:27Z
- 2026-11-04T16:12:55Z
- 2026-11-04T16:14:09Z
- 2026-11-04T16:26:31Z
- 2026-11-04T17:11:14Z
- 2026-11-04T17:28:34Z
- 2026-11-04T17:47:12Z
- 2026-11-04T17:47:13Z
- 2026-11-04T17:47:22Z
- 2026-11-04T17:48:00Z
- 2026-11-04T17:48:07Z
- 2026-11-04T17:48:12Z
- 2026-11-04T17:48:14Z
- 2026-11-04T17:48:20Z
- 2026-11-04T17:48:39Z
- 2026-11-04T17:48:46Z
- 2026-11-04T17:49:18Z
- 2026-11-04T17:51:47Z
- 2026-11-04T17:52:38Z
- 2026-11-04T17:53:46Z
- 2026-11-04T17:54:42Z
- 2026-11-04T17:55:34Z
- 2026-11-04T17:59:43Z
- 2026-11-04T18:03:22Z
- 2026-11-04T18:07:55Z
- 2026-11-04T18:07:56Z

## Förslag

- Chrome-preflight mot `https://example.com/` föll alla sex försök — eldstadens e2e-del (punkt 4) blev AVVIKELSE. Preflighten har fallit i session 394 initialt och i session 396 (`networkidle`/`load`-timeouts). Lägg till en alternativ probe (`https://startklart.ai/health`) i `scripts/chrome_preflight.py` som fallback när `example.com` inte svarar. Nytta: gör KG-punkt 4 körbar även när example.com strular. Risk: låg.
- `docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"` returnerade exit 1 när träffar = 0 (grep-beteendet när inget hittas). Ett `|| true` eller `|| echo 0` i deploy-kommandona skulle ge tydligare rapporter. Nytta: mindre brus i rapport. Risk: ingen.
- Loggvolymen för granska är stor (13 arkivloggar + k.log ingick). Sedan session 394 har arkivloggarna växt. Överväg att i `granska.py` begränsa till arkivloggar som ändrats sedan `--bas` commit-tiden (inte sedan första raden). Nytta: snabbare och fokuserad granska. Risk: kan missa relevanta kommandon.

## HEAD

- HEAD lokalt: 0732215a0dfc0caaf96858952eec14413de36449
- origin/main: 0732215a0dfc0caaf96858952eec14413de36449
- VPS: `Updating 65d0133..0732215 Fast-forward` (git pull-utdata ovan)
