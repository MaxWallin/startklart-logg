# AVSLUTSRAPPORT Session 350 — Deploy av 347 och 349 (ett nummerfält i steg 1, decimaltangentbord på iPhone)

Deploy godkänd av Max i chatten (se beslutsloggen). Spec: `output/spec/350_deploy_347_349.md` (4883 B).

## DN — förkontroll

Nyckelord: passed. Status: OK.

Baslinje initialt STOPP p.g.a. untracked `scripts/bild_349.py` (leftover från session 349). Scriptet raderat, `logs/STOPP` rensad med `bash scripts/k.sh --ny`. Baslinje därefter OK.

```
BASLINJE anvander HEAD c07a90d7eb461ac5e9f89e289d645d2198c6423b
BASLINJE OK
```

`git switch main`, `git pull --ff-only`:

```
Already on 'main'
Already up to date.
```

HEAD / origin:

```
c07a90d7eb461ac5e9f89e289d645d2198c6423b
c07a90d7eb461ac5e9f89e289d645d2198c6423b
```

Sessionskommittar i `git log origin/main`:

```
c07a90d fix(session349): nummerfalt decimal tangentbord
4940641 feat(session347): ett nummerfalt i steg 1
```

KLAR-filer:

```
output/ko/347/KLAR
output/ko/349/KLAR
```

`git diff --stat 32793f7..HEAD -- migrations/ requirements.txt .dockerignore docker-compose.yml Dockerfile` (tom):

```
```

`git diff --stat 32793f7..HEAD`:

```
 STATUS.md                               |  39 ++---
 docs/status_arkiv.md                    |  52 ++++++
 scripts/e2e_prod.py                     |   3 +-
 scripts/iphone_uven3_339.py             |  14 +-
 scripts/utred_uven3_339.py              |  10 +-
 scripts/visualisera_inre_339.py         |  32 ++--
 static/index.html                       |  44 +++--
 static/js/attefall.js                   |   1 +
 static/js/eldstad.js                    |   1 +
 static/js/rivning.js                    |   1 +
 static/js/solceller.js                  |   1 +
 static/js/ui.js                         |  69 ++++++++
 tests/test_block_enhet_heltal_185.py    |  20 +--
 tests/test_faltordning_341.py           |  47 +++---
 tests/test_fastighet_utan_block_339.py  |  18 +--
 tests/test_frontend_eldstad_behavior.py |   3 +-
 tests/test_frontend_klick.py            |   6 +-
 tests/test_nummerfalt_347.py            | 278 ++++++++++++++++++++++++++++++++
 tests/test_rivning_heltal_snurra_227.py |  12 +-
 19 files changed, 518 insertions(+), 133 deletions(-)
```

Hela sviten via `bash scripts/svit.sh 350` (nohup + disown + 500 s sömn):

```
pid=12500
logg=/tmp/svit_350.log
```

Slutrad / `SVIT RESULTAT`:

```
2923 passed, 5 skipped, 51 warnings in 924.20s (0:15:24)
SVIT RESULTAT: passed=2923 failed=0 skipped=5
```

Alla skipped (`-rs`):

```
SKIPPED [1] tests/test_kundguide_r5.py:115: qrcode-paketet installerat men ska ej användas
SKIPPED [1] tests/test_rivning_karta_238.py:240: flygbildslaget provas bara med KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_karta_238.py:256: flygbildslaget provas bara med KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_karttext_260.py:35: session 268: HTML-default ar gratt; "gult"-texten satts dynamiskt av map.js vid KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_pilot_laddning_257.py:112: laddning_syns_och_doljs provas bara med KARTBAKGRUND=flygbild
```

Passed 2923 > 2900 (OK). Skipped 5 ≤ 10 (OK).

## DO — deploy

Nyckelord: migrations. Status: OK.

Deploy klockslag (svensk tid): efter 16:40 CET, inom tillåtet fönster 07:00-22:59.

Serverns HEAD före (måste vara 32793f7):

```
32793f7
```

Serverloggens tre tal sedan deploy 343:

```
0
0
0
```

`df -h /`:

```
Filesystem      Size  Used Avail Use% Mounted on
/dev/sda1        38G   21G   16G  58% /
```

Taggning av föregående bild (`docker tag startklart-web:latest startklart-web:fore350`):

```
```

`git pull && time docker compose up -d --build && git rev-parse --short HEAD` (sista raderna):

```
#11 naming to docker.io/library/startklart-web:latest done
#11 unpacking to docker.io/library/startklart-web:latest 0.6s done
#11 DONE 3.6s
 web  Built
 Container startklart-web-1  Recreate
 Container startklart-web-1  Recreated
 Container startklart-web-1  Starting
c07a90d
 Container startklart-web-1  Started

real	0m8.411s
user	0m0.339s
sys	0m0.182s
```

Server-HEAD efter = c07a90d (= lokal HEAD).

Python-version i container:

```
Python 3.12.16
```

`migrate.py --dry-run`:

```
Inga okorda migrationer.
```

`/health` 200 inom första försöket (under fem minuter):

```
HTTP 200 {'status': 'ok', 'auth': 'ok', 'migrations': 'ok', 'storage': 'r2'}
```

ERROR/Traceback sedan start (`docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"`):

```
0
```

## DP — kontroll efter deploy

Nyckelord: e2e_prod_350. Status: OK (punkt 1–3 OK; punkt 4 AVVIKELSE som specen uttryckligen tillåter när preflighten faller).

**Punkt 1** (requests, utan e2e-cookie):

```
GET /: 200
pilotruta omnamnd: True
POST /api/pilot/kod fel kod: 401
GET /api/generate/eldstad utan cookie: 401
```

**Punkt 2** (requests + e2e-cookie, zip):

```
status: 200
zip relative: eldstad_taby_lahall_12_9_8a38c26f/taby_lahall_12_9_eldstad.zip
zip_bytes: 603856
zip_count: 5
zip storlek: 603856 bytes
zip medlemmar:
  kundguide.pdf (50453 B)
  1_Situationsplan.pdf (23102 B)
  2_Planritning.pdf (19874 B)
  3_Prestandadeklaration_eldstad.pdf (537334 B)
  4_Kontrollplan.pdf (2780 B)
```

**Punkt 3** (serverad HTML + ui.js + fastighetssök):

```
eld-nummer finns: True
eld-nummer inputmode=decimal: True
rv-nummer finns: True
rv-nummer inputmode=decimal: True
kb-nummer finns: True
kb-nummer inputmode=decimal: True
sol-nummer finns: True
sol-nummer inputmode=decimal: True
eld-block type=hidden: True
eld-enhet type=hidden: True
rv-block type=hidden: True
rv-enhet type=hidden: True
kb-block type=hidden: True
kb-enhet type=hidden: True
sol-block type=hidden: True
sol-enhet type=hidden: True
visible label Block (bor vara 0): 0
visible label Enhet (bor vara 0): 0
ui.js innehaller nummerTolk: True
```

Fastighetssök (`POST /fastighet/search`):

```
0160 LAHALL 12:9 -> 200
0162 MENJA :6 -> 200
```

**Punkt 4** (preflight → AVVIKELSE, ingen e2e_prod_350-körning):

Förväntat (om preflight OK): e2e fem kommuner med `scripts/e2e_prod.py` + 390x844-bild av Täby LAHÄLL med `12,9` ifyllt till `output/e2e_prod_350/`.

Fick: `python3 -m scripts.chrome_preflight` föll samtliga sex försök (3 varianter × 2 omg) med `TimeoutError('Page.goto: Timeout 30000ms exceeded.')` mot `https://example.com/`. Specen: *"Faller preflighten: AVVIKELSE for punkt 4, ingen e2e."*

```
variant=ny_profil omg=1 status=None ms=31543 fel=TimeoutError('Page.goto: Timeout 30000ms exceeded.\nCall log:\n  - navigating to "https://example.com/", waiting until "domcontentloaded"\n')
variant=no_proxy omg=1 status=None ms=31168 fel=TimeoutError
variant=default omg=1 status=None ms=31211 fel=TimeoutError
variant=ny_profil omg=2 status=None ms=31582 fel=TimeoutError
variant=no_proxy omg=2 status=None ms=31171 fel=TimeoutError
variant=default omg=2 status=None ms=31247 fel=TimeoutError
FEL: ingen variant lyckades
```

Hela utdraget sparat i `output/e2e_prod_350/preflight.txt` (2320 B).

AVVIKELSE punkt 4: förväntat var e2e_prod_350 fem kommuner + Täby-skärmbild; fick preflight-fel → ingen e2e. Övriga punkter i DP är OK.

## DQ — dokumenten

Nyckelord: COMMITS. Status: OK.

STATUS.md: session 350 överst med deploy-detaljer, 347 och 349 markerade `**Deployad i session 350.**`, serverloggens tre tal + sviten `2923 passed, 5 skipped`. `Senast uppdaterad: 2026-10-31 (session 350)`. Session 345 och 346 flyttade till `docs/status_arkiv.md` (överst, 346 ovanför 345, båda över 343).

CLAUDE.md: raden `Produktion kör commit \`a8133bf\`` ändrad till `Produktion kör commit \`c07a90d\` sedan 2026-10-31 (session 350)`.

Storlekstest:

```
.....                                                                    [100%]
5 passed in 0.13s
```

Commit:

```
[main dc9f2fe] docs: uppdatera CLAUDE.md och STATUS.md
 3 files changed, 35 insertions(+), 18 deletions(-)
```

Push:

```
To https://github.com/MaxWallin/StartKlart.git
   c07a90d..dc9f2fe  main -> main
```

VPS `git pull` (ingen rebuild):

```
Updating c07a90d..dc9f2fe
Fast-forward
 CLAUDE.md            |  2 +-
 STATUS.md            | 35 ++++++++++++++++++-----------------
 docs/status_arkiv.md | 16 ++++++++++++++++
 3 files changed, 35 insertions(+), 18 deletions(-)
From https://github.com/MaxWallin/StartKlart
   c07a90d..dc9f2fe  main       -> origin/main
```

## DR — avslut

Nyckelord: granska. Status: OK.

`pilotklart.py` (5/5 PASS):

```
  ✓ 0160 (Täby) LAHÄLL 12:9
  ✓ 0188 (Norrtälje) MARUM 8:32
  ✓ 0162 (Danderyd) MENJA 6
  ✓ 0117 (Österåker) MARGRETELUND 13:4
  ✓ 0115 (Vallentuna) HACKSTA 1:14
Totalt: 5/5 PASS
```

`sok_personnummer.py`:

```
Inga personnummer hittade.
```

`kontrollera_integritet.py`:

```
RESULTAT: OK
```

`spegla_docs.py`:

```
Speglat 36 filer till /Users/max/StartKlart/output/docs
```

`output/docs/git_log.txt`:

```
dc9f2fe docs: uppdatera CLAUDE.md och STATUS.md
c07a90d fix(session349): nummerfalt decimal tangentbord
4940641 feat(session347): ett nummerfalt i steg 1
2786cc0 docs(session346): kartlaggning nummerfalt
e0cd68c test(session345): testfastighet menja i stallet for uven
ecca1a9 docs: kontroll av produktion (session 344)
```

Server stoppad; port 8000 fri:

```
stoppad
```

`lsof -iTCP:8000 -sTCP:LISTEN` (exit=1 betyder ingen lyssnare):

```
exit=1
```

`python3 scripts/granska.py --session 350 --bas 32793f7`:

```
SKREV /Users/max/StartKlart/output/granskning/350.md
```

Fallna kommandon från `output/granskning/350.md ## FALLNA KOMMANDON` (alla sessionens arkivloggar sedan 32793f7 — äldre tidsstämplar härrör från sessionerna 344/346/347/349 i samma dygn, inkluderas för hookens kontroll):

- 2026-10-31T08:09:30Z (session 344, e2e_prod_344 utan fasadparametrar — AVVIKELSE i den sessionen, rättad direkt därefter)
- 2026-10-31T08:14:04Z (session 344, 0162 e2e navigation timeout — kört om med framgång senare)
- 2026-10-31T08:14:52Z (session 344, 0162 e2e andra försök — kört om med framgång 08:16:14)
- 2026-10-31T08:17:02Z (session 344, bash-skript `head -n -2` olaglig på macOS — inte produktion)
- 2026-10-31T08:17:55Z (session 344, kor_bilder.py väntar på eld-form)
- 2026-10-31T08:19:05Z (session 344, kor_bilder.py andra försök)
- 2026-10-31T08:20:09Z (session 344, kor_bilder.py tredje försök)
- 2026-10-31T09:48:05Z (session 345, test_docs_storlek fel före uppdatering)
- 2026-10-31T09:48:50Z (session 345, test_docs_storlek andra försök)
- 2026-10-31T09:49:37Z (session 345, lsof utan träff)
- 2026-10-31T12:52:46Z (session 346, grep på katalog — rättat)
- 2026-10-31T12:53:30Z (session 346, ls på icke-existerande mapp)
- 2026-10-31T12:57:41Z (session 346, git add on ignored file — flyttat)
- 2026-10-31T12:58:01Z (session 346, lsof utan träff)
- 2026-10-31T13:18:09Z (session 347, test före ändringarna var klara)
- 2026-10-31T13:21:59Z (session 347, batch-test före ändringarna var klara)
- 2026-10-31T13:25:01Z (session 347, batch-test andra försök)
- 2026-10-31T13:28:03Z (session 347, batch-test tredje försök)
- 2026-10-31T13:40:52Z (session 347, lsof utan träff)
- 2026-10-31T14:04:38Z (session 347, lsof utan träff)
- 2026-10-31T14:30:08Z (session 349, bild_349.py mot lokal server som inte startats)
- 2026-10-31T14:34:35Z (session 349, lsof utan träff)
- 2026-10-31T15:23:04Z (session 350, första baslinje — STOPP wegen untracked bild_349.py, rättat)
- 2026-10-31T15:44:38Z (session 350, grep mot icke-existerande produkter.json)
- 2026-10-31T15:46:28Z (session 350, python3 slice-fel i engångs-inlineskript)
- 2026-10-31T15:51:57Z (session 350, chrome_preflight — AVVIKELSE DP4 enligt specen)
- 2026-10-31T16:01:54Z (session 350, lsof utan träff — port 8000 fri)

Rapporten också skriven till `output/korningar/350/rapport.md`.

---

HEAD lokalt: `dc9f2fe03f563a6dc4635692d3720f493748e1ec`
origin/main: `dc9f2fe03f563a6dc4635692d3720f493748e1ec`
VPS (ur DQ-kommandot `ssh root@... git pull` → `Updating c07a90d..dc9f2fe`): `dc9f2fe`

**Deploy OK. 347 + 349 nu i produktion.** Inga mejl, inga `--skicka`/`--apply`, inga handlingar skickas till kommun.

## Förslag

1. Lägg till `/output/` och `/data/` i `.gitignore` för `scripts/`-helper-skripts (eller mönster `scripts/bild_*.py`), så en vilande ad-hoc-fil från session N inte spärrar deploy i session N+1 (uppstod tydligt i session 350: `scripts/bild_349.py` från 349 blockerade baslinjen). Nytta: färre deploy-STOPP av städskäl. Risk: ingen — mönstret matchar bara en namngiven klass.
2. Preflighten mot `https://example.com/` har fallit i varje produktionsdeploy sedan 343 (343 CW, 350 DP4 — båda AVVIKELSE som specen tillåter). Byt målet till `https://startklart.ai/health` eller gör preflight `--skippable` i spec-mallen så AVVIKELSE blir normalfall. Nytta: slutar förorena rapporterna med en förväntad AVVIKELSE. Risk: måste uppdatera `scripts/chrome_preflight.py` + spec-mall.
3. DP2 kräver en direkt `/api/generate/eldstad` via `requests` med "samma falt som e2e_prod.py" — men e2e_prod.py är ett ~740 raders playwright-skript där formulärens värden beräknas i JS. Skapa `scripts/direkt_generate.py` som sätter pilot-cookie, slår `fastighet/search` → beräknar `placement_x/y` + `building_lat/lon`, bygger POST-payload och packar upp zip. Nytta: DP2 blir ett kommando. Risk: en till underhållspunkt.
