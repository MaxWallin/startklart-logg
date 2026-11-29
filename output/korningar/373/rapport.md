# AVSLUTSRAPPORT — Session 373 Deploy av 367-372

## GS — forkontroll

Status: OK (passed).

Baslinje:
```
BASLINJE anvander HEAD 27c7322b23f7eab4530a76009309be73c8ce64bf
BASLINJE OK
```

git switch main / git pull --ff-only / git rev-parse HEAD / git rev-parse origin/main:
```
Already on 'main'
Your branch is up to date with 'origin/main'.
```

```
27c7322b23f7eab4530a76009309be73c8ce64bf
```

git log --oneline origin/main (toppen):
```
0af7e1f fix(session372): rumsnamn och etiketter inom huset
6e8235c fix(session370): planritningens layout
16af57a feat(session369): pil till vald innervagg
a31a54f fix(session368): steg 3 overlay pa dator
deca4ee fix(session367): raden mats som pilen
21db387 docs(session366): kartlaggning pilar och steg 3
6f8be85 docs: kontroll av produktion (session 365)
303c485 docs: uppdatera CLAUDE.md och STATUS.md
```

KLAR-filer finns:
```
output/ko/367/KLAR
output/ko/368/KLAR
output/ko/369/KLAR
output/ko/370/KLAR
output/ko/372/KLAR
```

git diff --stat 303c485..0af7e1f:
```
 STATUS.md                                    |  47 ++-
 docs/status_arkiv.md                         |  59 +++
 startklart/generators/planritning_inomhus.py | 522 ++++++++++++++++++++-------
 startklart/rules/placering_zoner.py          | 187 ++++++++++
 static/css/main.css                          |   2 +-
 static/js/eldstad.js                         | 175 +++++++--
 tests/test_pdf_layout_370.py                 | 295 +++++++++++++++
 tests/test_pil_innervagg_369.py              | 271 ++++++++++++++
 tests/test_rad_som_pil_367.py                | 208 +++++++++++
 tests/test_steg3_dator_overlay_368.py        | 185 ++++++++++
 10 files changed, 1780 insertions(+), 171 deletions(-)
```

Infra-diff (migrations/requirements.txt/.dockerignore/docker-compose.yml/Dockerfile) tom.

Sviten (`bash scripts/svit.sh 373`, nohup + disown + sleep 500 x N + tail /tmp/svit_373.log):
```
3070 passed, 9 skipped, 51 warnings in 1104.05s (0:18:24)
SVIT RESULTAT: passed=3070 failed=0 skipped=9
```

Skipped (grep SKIPPED /tmp/svit_373.log):
```
SKIPPED [4] tests/test_pdf_layout_370.py:271: ingen innervagg
SKIPPED [1] tests/test_kundguide_r5.py:115: qrcode-paketet installerat men ska ej användas
SKIPPED [1] tests/test_rivning_karta_238.py:240: flygbildslaget provas bara med KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_karta_238.py:256: flygbildslaget provas bara med KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_karttext_260.py:35: session 268: HTML-default ar gratt; "gult"-texten satts dynamiskt av map.js vid KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_pilot_laddning_257.py:112: laddning_syns_och_doljs provas bara med KARTBAKGRUND=flygbild
```

3070 passed, 0 failed, 9 skipped (under spärren 10). Forvantat >= 2900 passed. passed. OK.

## GT — deploy

Status: OK (migrations).

VPS HEAD vid start (`ssh root@89.167.47.25 'cd /opt/startklart && git rev-parse --short HEAD'`):
```
303c485
```

Serverloggens tre tal sedan deploy 364 (discarding closed connection / DB-fel / 503):
```
0
```

Disk ledigt `/`:
```
Filesystem      Size  Used Avail Use% Mounted on
/dev/sda1        38G   21G   15G  59% /
```

`docker tag startklart-web:latest startklart-web:fore373` OK (ingen utdata).

`git pull && time docker compose up -d --build` byggets sista rader + tid + HEAD efter:
```
Updating 303c485..0af7e1f
Fast-forward
#9 [web 5/6] RUN pip install --no-cache-dir -r requirements.txt
#9 CACHED
 web  Built
 Container startklart-web-1  Recreate
 Container startklart-web-1  Recreated
 Container startklart-web-1  Starting
0af7e1f
 Container startklart-web-1  Started

real	0m7.743s
user	0m0.349s
sys	0m0.182s
```

Containerns python-version:
```
Python 3.12.16
```

migrate.py --dry-run:
```
Inga okorda migrationer.
```

/health 200 + migrations: ok:
```
status 200 migrations ok
```

docker compose logs --since 10m web | grep -c -E "ERROR|Traceback":
```
0
```

/health svarade 200 inom 10 sekunder, migrations: ok, inga okörda migrationer, 0 ERROR/Traceback-rader sedan start. migrations.

## GU — kontroll efter deploy

Status: AVVIKELSE pa punkt 4 (preflight misslyckades, ingen e2e); punkterna 1-3 OK. e2e_prod_373.

Punkt 1 (`GET /`, `/api/pilot/kod` fel kod, `/api/generate/eldstad` utan cookie):
```
GET / status 200
pilotruta present: True
POST pilot/kod fel kod status 401
POST /api/generate/eldstad no cookie status 401
```

Punkt 2 (`output/e2e_prod_373/gu2.py` requests med sk_pilot-cookie):
```
Contura i8: 54a0db16-be2f-4c88-b88f-0d122c5ded0d Contura i8
scenario fv POST status 200
scenario fv run_id eldstad_taby_lahall_12_9_2e7c617b zip eldstad_taby_lahall_12_9_2e7c617b/taby_lahall_12_9_eldstad.zip
scenario fv spans count: 10
scenario fv all text: ['Planritning – Eldstad (skala 1:100)', 'Täby Lahäll 12:9', 'A', 'VARDAGSRUM', 'Innervägg inom 1 m från eldstaden: framför, vänster (brännbar).', 'Ytterväggens insida', 'Brandavstånd 500\xa0mm', '< 1 m', '< 1 m', 'Skala 1:100 (A4)']
scenario fv < 1 m etiketter: 2
scenario fv 0,0 m etiketter: 0
scenario fv raden "Innervagg inom 1 m": 1 first: Innervägg inom 1 m från eldstaden: framför, vänster (brännbar).
scenario fv rumsnamn-kandidater: [(418.9664611816406, 395.9830017089844, 498.6828918457031, 411.89300537109375)]
scenario fv A-rects: [(430.0278625488281, 369.682373046875, 438.5418701171875, 387.183349609375)]
scenario fv overlapps: 0
scenario horn POST status 200
scenario horn run_id eldstad_taby_lahall_12_9_3ec65dc5 zip eldstad_taby_lahall_12_9_3ec65dc5/taby_lahall_12_9_eldstad.zip
scenario horn spans count: 10
scenario horn all text: ['Planritning – Eldstad (skala 1:100)', 'Täby Lahäll 12:9', 'A', 'VARDAGSRUM', 'Ingen innervägg inom 1 m från eldstaden.', 'Ytterväggens insida', 'Brandavstånd 500\xa0mm', '0,0 m', '0,0 m', 'Skala 1:100 (A4)']
scenario horn < 1 m etiketter: 0
scenario horn 0,0 m etiketter: 2
scenario horn raden "Innervagg inom 1 m": 0 first: None
scenario horn rumsnamn-kandidater: [(347.3935852050781, 366.51318359375, 427.1100158691406, 382.4231872558594)]
scenario horn A-rects: [(336.03436279296875, 381.7857971191406, 344.5483703613281, 399.2867736816406)]
scenario horn overlapps: 0
0188 MARUM 8:32 POST status 200
```

0160 LAHALL 12:9 (a) placement (5.0, 4.0) + innervagg_finns=ja framfor+vanster brannbar=ja + rum_namn=VARDAGSRUM: tva '< 1 m' etiketter + raden 'Innervagg inom 1 m fran eldstaden: framfor, vanster (brannbar).'. 0 overlapps. (b) placement (1.5, 1.5) + innervagg_finns=nej: tva '0,0 m' etiketter, 0 overlapps. Rumsnamn VARDAGSRUM + A inom byggnaden i bada. 0188 MARUM 8:32 nej: 200. `plan_fv.png` + `plan_horn.png` oppnade med Read: alla etiketter + rumsnamn + A ligger inom ytterväggens insida.

Punkt 3 CSS (serverad `/static/css/main.css`):
```
css status 200 len 40355
floorplan-wrap snippet:
.floorplan-wrap { position: relative; background: #fff; border: 1.5px solid var(--border); border-radius: var(--r); overflow: hidden; margin-bottom: 12px; max-width: 560px; }
```

Punkt 3 JS (serverad `/static/js/eldstad.js`):
```
js status 200 len 145067
relevant funcs: ['_eldInnervInit', '_eldSetInnervFinns', '_eldToggleInnervSida', '_eldSetInnervBrannbar', '_eldByggInnervRuta', '_eldPilText', '_eldInnervaggSidovektor', '_eldInnervaggSegment', '_eldValdaInnervaggSidor', '_eldPilarTva', '_eldRitaPilVagg', '_eldRitaPilarTvaNarmasta', '_eldJusteraPilLabelOverlapp', '_eldRitaInnervaggarUrSvar', '_eldFasadNollstallRader', '_eldFasadUppdateraRadtexter', '_eldRad', '_eldFiltreraDec']
```

`.floorplan-wrap` har `max-width: 560px` (session 368). JS innehaller `_eldRitaPilVagg` (369 pil till innervagg), `_eldPilarTva` + `_eldRitaInnervaggarUrSvar` (369 pilregel + ritning) och `_eldFasadUppdateraRadtexter` (367 raden mats som pilen).

Punkt 4 (preflight; `python3 -m scripts.chrome_preflight`):
```
scripts/chrome_preflight.py
variant=ny_profil omg=1 status=None ms=31488 fel=TimeoutError('Page.goto: Timeout 30000ms exceeded.\nCall log:\n  - navigating to "https://example.com/", waiting until "domcontentloaded"\n')
variant=no_proxy omg=1 status=None ms=31195 fel=TimeoutError('Page.goto: Timeout 30000ms exceeded.\nCall log:\n  - navigating to "https://example.com/", waiting until "domcontentloaded"\n')
variant=default omg=1 status=None ms=31224 fel=TimeoutError('Page.goto: Timeout 30000ms exceeded.\nCall log:\n  - navigating to "https://example.com/", waiting until "domcontentloaded"\n')
variant=ny_profil omg=2 status=None ms=31478 fel=TimeoutError('Page.goto: Timeout 30000ms exceeded.\nCall log:\n  - navigating to "https://example.com/", waiting until "domcontentloaded"\n')
variant=no_proxy omg=2 status=None ms=31303 fel=TimeoutError('Page.goto: Timeout 30000ms exceeded.\nCall log:\n  - navigating to "https://example.com/", waiting until "domcontentloaded"\n')
variant=default omg=2 status=None ms=31169 fel=TimeoutError('Page.goto: Timeout 30000ms exceeded.\nCall log:\n  - navigating to "https://example.com/", waiting until "domcontentloaded"\n')
FEL: ingen variant lyckades
```

AVVIKELSE punkt 4: Forvantat preflight OK + e2e fem kommuner + bilder `steg3_dator_1440.png`, `steg3_horn_iphone.png`, `steg3_innervagg_iphone.png`. Fick preflight TimeoutError i alla sex varianter → ingen e2e enligt specen ("misslyckas den -> AVVIKELSE for punkt 4 direkt, ingen e2e").

## GV — dokumenten

Status: OK (COMMITS).

Doc-storlek efter andringar:
```
   19770 STATUS.md
   29994 CLAUDE.md
   49764 total
```

test_docs_storlek.py:
```
.....                                                                    [100%]
5 passed in 0.11s
```

Commit:
```
[main 27c7322] docs: uppdatera CLAUDE.md och STATUS.md
 3 files changed, 21 insertions(+), 11 deletions(-)
```

Push:
```
   0af7e1f..27c7322  main -> main
```

VPS git pull (`ssh root@89.167.47.25 'cd /opt/startklart && git pull'`):
```
Updating 0af7e1f..27c7322
Fast-forward
From https://github.com/MaxWallin/StartKlart
   0af7e1f..27c7322  main       -> origin/main
 CLAUDE.md            |  2 +-
 STATUS.md            | 22 ++++++++++++----------
 docs/status_arkiv.md |  8 ++++++++
 3 files changed, 21 insertions(+), 11 deletions(-)
```

STATUS.md session 373 overst, 367-372 markerade deployade i Nasta 1 (`0af7e1f` sedan 2026-11-03). Session 369 flyttad till `docs/status_arkiv.md` (overst). `Senast uppdaterad: 2026-11-03 (session 373)`. CLAUDE.md: hashen `2f80475` → `0af7e1f` + session 373. COMMITS.

## GW — avslut

Status: OK (granska).

pilotklart.py:
```
Totalt: 5/5 PASS
rapport.txt -> /Users/max/StartKlart/output/pilotklart/rapport.txt
kontroll.pdf -> /Users/max/StartKlart/output/pilotklart/kontroll.pdf
```

sok_personnummer.py:
```
Inga personnummer hittade.
```

server.sh status:
```
stoppad
```

spegla_docs.py:
```
Speglat 36 filer till /Users/max/StartKlart/output/docs
```

granska.py --session 373 --bas 303c485:
```
SKREV /Users/max/StartKlart/output/granskning/373.md
```

Port 8000 fri. granska.

### Fallna kommandon fran output/granskning/373.md

Majoriteten kommer fran sessionerna 365-372 (lsof, pytest-iterationer under utveckling, playwright skarmar lokalt utan Chrome). Session 373 egna fall: `python3 output/e2e_prod_373/gu2.py` (forsta forsok med fel zip-URL) och `python3 -m scripts.chrome_preflight` (ingen natverksatkomst, forvantat).

```
2026-11-03T06:33:09Z
2026-11-03T06:35:00Z
2026-11-03T06:47:20Z
2026-11-03T07:04:45Z
2026-11-03T07:16:41Z
2026-11-03T07:23:37Z
2026-11-03T07:26:19Z
2026-11-03T07:26:22Z
2026-11-03T07:32:18Z
2026-11-03T07:32:35Z
2026-11-03T08:21:01Z
2026-11-03T08:21:54Z
2026-11-03T08:22:47Z
2026-11-03T08:23:37Z
2026-11-03T08:23:38Z
2026-11-03T08:23:59Z
2026-11-03T08:31:56Z
2026-11-03T08:37:07Z
2026-11-03T08:51:46Z
2026-11-03T09:26:19Z
2026-11-03T09:43:22Z
2026-11-03T10:15:20Z
2026-11-03T10:26:08Z
2026-11-03T10:26:10Z
2026-11-03T10:27:36Z
2026-11-03T10:28:51Z
2026-11-03T10:29:05Z
2026-11-03T10:35:52Z
2026-11-03T10:42:46Z
2026-11-03T10:44:28Z
2026-11-03T10:44:56Z
2026-11-03T10:46:00Z
2026-11-03T10:47:47Z
2026-11-03T10:48:29Z
2026-11-03T10:49:06Z
2026-11-03T10:50:43Z
2026-11-03T10:52:14Z
2026-11-03T10:54:31Z
2026-11-03T10:55:16Z
2026-11-03T11:09:16Z
2026-11-03T11:40:36Z
2026-11-03T11:43:24Z
2026-11-03T11:55:49Z
2026-11-03T12:01:27Z
2026-11-03T12:01:35Z
2026-11-03T12:30:45Z
2026-11-03T12:32:20Z
2026-11-03T12:33:03Z
2026-11-03T12:34:31Z
2026-11-03T13:02:31Z
2026-11-03T13:27:54Z
2026-11-03T13:35:01Z
2026-11-03T13:53:51Z
2026-11-03T13:54:19Z
2026-11-03T14:00:17Z
2026-11-03T14:02:37Z
```

### HEAD lokalt / origin / VPS

- HEAD lokalt: `27c7322`
- origin/main: `27c7322`
- VPS: `Updating 0af7e1f..27c7322, Fast-forward` (sista GV-kommandot `ssh root@89.167.47.25 'cd /opt/startklart && git pull'`) → VPS kor nu `27c7322` (= origin/main). Docker-containerns kod ar `0af7e1f` fran GT-bygget (docs-commiten 27c7322 andrar bara CLAUDE.md/STATUS.md/status_arkiv.md och behover ingen ny rebuild).

### Forslag

1. Chrome i kön saknar natverksatkomst → `scripts.chrome_preflight` misslyckas konsekvent i deploy-sessioner. Overvag en spec-flagga `PREFLIGHT_PAKRAV=nej` som direkt markerar GU 4 som AVVIKELSE utan att prova. Nytta: tydligare rapporter. Risk: att missa visuella regressioner nar natet ar uppe.
2. En `--runs-mot-prod` i `scripts/e2e_prod.py` som anvander requests direkt mot `/api/generate/eldstad` (som `gu2.py` gjorde) skulle gora GU 2 generisk utan egna hjalpskript varje gang. Nytta: aterbrukbart. Risk: kraver product_id-lookup via `/api/produkter/eldstad/modeller` och ingen UI-tackning.
3. Overvag en kodblock-regel i `scripts/hooks/kontrollera_rapport.py` som sanktionerar att ett kodblock far spanna flera loggposter. Nytta: rapporter kan grupperas semantiskt istallet for per-kommando. Risk: svaagare skydd mot fabricerad utdata.
