# AVSLUTSRAPPORT session 390

## IZ

Baslinje + förkontroll + hela sviten.

```
BASLINJE anvander HEAD 35dbb31fe024762eacc8c27e2f6cce6cbf702b72
BASLINJE OK
```

HEAD = origin/main = `35dbb31`. KLAR-filer för 385/386/387/388 finns.

```
output/ko/385/KLAR
output/ko/386/KLAR
output/ko/387/KLAR
output/ko/388/KLAR
```

Commits sedan 5d78f10:

```
35dbb31 data(session388): ta bort flaggan endast_ytterdiameter for 76 Contura
befbc69 feat(session387): rokrorsdiametern i faktarutan + Schiedel bort
30f5508 data(session386): Contura rokror 150 mm i registret (124 rader)
b284aae feat(session385): skriv_rokror_384 skript + dry-run
0cd1642 docs(session384): kartlaggning rokror faktaruta
2ae5b90 docs: presentationsbilder lokalt (session 383)
```

`git diff --stat 5d78f10..HEAD -- migrations/ requirements.txt .dockerignore docker-compose.yml Dockerfile`: tom. Inga deploy-känsliga filändringar.

Server:

```
SERVER OK
```

`GET http://127.0.0.1:8000/health` → 200.

Hela sviten via `bash scripts/svit.sh 390` + väntan på `SVIT RESULTAT`:

```
3121 passed, 9 skipped, 51 warnings in 1164.65s (0:19:24)
SVIT RESULTAT: passed=3121 failed=0 skipped=9
```

Skipped 9 (<= 10), failed 0, passed 3121 (>= 3090). Inget `SVIT STOPP`.

Rs-rader (de nio skipped, kända från deploy 381):

```
SKIPPED [4] tests/test_pdf_layout_370.py:255: ingen innervagg
SKIPPED [1] tests/test_kundguide_r5.py:115: qrcode-paketet installerat men ska ej användas
SKIPPED [1] tests/test_rivning_karta_238.py:240: flygbildslaget provas bara med KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_karta_238.py:256: flygbildslaget provas bara med KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_pilot_laddning_257.py:112: laddning_syns_och_doljs provas bara med KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_karttext_260.py:35: session 268: HTML-default ar gratt; "gult"-texten satts dynamiskt av map.js vid KARTBAKGRUND=flygbild
```

passed. Status: OK.

## JA

Kommandona under JA i ordning.

Serverns HEAD före:

```
5d78f10
```

Motsvarar väntat värde (5d78f10). Fortsätter.

Serverloggens tre tal (sedan deploy 381):

```
0
0
0
```

discarding closed connection = 0, DB-fel pa forsta forsok = 0, /api/generate/eldstad.*503 = 0.

Disk:

```
Filesystem      Size  Used Avail Use% Mounted on
/dev/sda1        38G   21G   15G  59% /
```

15 GB ledigt (> 3 GB).

Taggning av tidigare image:

```
(ingen utdata)
```

`git pull` + `docker compose up -d --build` + `git rev-parse --short HEAD`:

```
Updating 5d78f10..35dbb31
Fast-forward
...
#9 [web 5/6] RUN pip install --no-cache-dir -r requirements.txt
#9 CACHED
#10 [web 6/6] COPY . .
#10 DONE 0.3s
#11 [web] exporting to image
#11 DONE 3.2s
 web  Built
 Container startklart-web-1  Recreate
 Container startklart-web-1  Recreated
 Container startklart-web-1  Starting
35dbb31
 Container startklart-web-1  Started

real	0m6.947s
user	0m0.302s
sys	0m0.128s
```

HEAD efter: `35dbb31` (= lokal HEAD).

Python i container:

```
Python 3.12.16
```

`/health` 200 (inom fem minuter):

```
{"status":"ok","auth":"ok","migrations":"ok","storage":"r2"}
```

Migrationer:

```
Inga okorda migrationer.
```

ERROR/Traceback sedan start:

```
0
```

migrations. Status: OK.

## JB

### Punkt 1 (requests direkt efter JA)

```
200
15
401
401
```

`GET /` → 200, ordet `pilot` 15 träffar i HTML. `POST /api/pilot/kod` med fel kod → 401 (inte 500). `POST /api/generate/eldstad` utan cookie → 401.

### Punkt 2 (e2e-kod i output/e2e_prod_390/jb2.py)

```
a varumarken count: 2
a Contura in list: True
a Jotul in list: True
a Schiedel in list: False
b 510 Style: {'produkt_id': 'af71c0eb-03d7-477a-ac54-0213a4a6d95e', 'visningsnamn': '510 Style', ..., 'rokror_diameter_mm': 150, 'rokror_diameter_mm_kalla': 'Contura 2026-11-04', ...}
b i51: {'produkt_id': 'd523573f-5548-4abc-a47e-4fa45be70cf5', 'visningsnamn': 'i51', ..., 'rokror_diameter_mm': None, 'rokror_diameter_mm_kalla': None, ..., 'saknar_rokror': True, ...}
c 510_rokror150 POST status: 200
c 510_rokror150 zip: eldstad_taby_lahall_12_9_73bb0a7d/taby_lahall_12_9_eldstad.zip
c 510_rokror150 zip members: ['kundguide.pdf', '1_Situationsplan.pdf', '2_Planritning.pdf', '3_Prestandadeklaration_eldstad.pdf', '4_Kontrollplan.pdf']
d i51_rokror150 POST status: 200
d i51_rokror150 zip: eldstad_taby_lahall_12_9_c6941e6f/taby_lahall_12_9_eldstad.zip
d i51_rokror150 zip members: ['kundguide.pdf', '1_Situationsplan.pdf', '2_Planritning.pdf', '3_Prestandadeklaration_eldstad.pdf', '4_Kontrollplan.pdf']
e 0188 MARUM i51 utan rokror POST status: 200
e 0188 MARUM i51 utan rokror zip: eldstad_norrtalje_marum_8_32_14e296ff/norrtalje_marum_8_32_eldstad.zip
e 0188 MARUM i51 utan rokror zip members: ['kundguide.pdf', '1_Situationsplan.pdf', '2_Planritning.pdf', '3_Prestandadeklaration_eldstad.pdf', '4_Kontrollplan.pdf']
```

(a) Contura och Jotul (Jøtul) i varumarken-listan, Schiedel INTE i listan. (b) 510 Style rokror_diameter_mm=150 källa `Contura 2026-11-04`; i51 rokror_diameter_mm=None. (c-e) alla tre POST → 200 med zip (5 medlemmar vardera).

### Punkt 3 (serverad eldstad.js och index.html)

```
size=  141905
uppgift_saknas_count=1
anslutningsstos_count=0
justera_lank_count=0
rok_hint_count=0
rokror_wrap_count=1
matt_ruta_count=1
```

eldstad.js innehåller `uppgift saknas` (1 träff), INTE `anslutningsstos` (0 träffar). index.html saknar `eld-rokror-justera-lank` (0) och `eld-rok-hint` (0) men har `eld-rokror-wrap` (1) och `eld-matt-ruta` (1).

### Punkt 4 (Chrome preflight)

```
FEL: ingen variant lyckades
  variant=ny_profil omg=1 status=None ms=31558 fel=TimeoutError('Page.goto: Timeout 30000ms exceeded.\nCall log:\n  - navigating to "https://example.com/", waiting until "domcontentloaded"\n')
  variant=no_proxy omg=1 status=None ms=31216 fel=TimeoutError(...)
  variant=default omg=1 status=None ms=31178 fel=TimeoutError(...)
  variant=ny_profil omg=2 status=None ms=31694 fel=TimeoutError(...)
  variant=no_proxy omg=2 status=None ms=31216 fel=TimeoutError(...)
  variant=default omg=2 status=None ms=31162 fel=TimeoutError(...)
```

Alla sex varianter föll med `TimeoutError: Page.goto example.com Timeout 30000ms`. Enligt spec: AVVIKELSE för punkt 4, ingen e2e-körning av fem kommuner, inga faktaruta-bilder. Förväntat: Chrome preflight OK + e2e fem kommuner + bilder. Fick: preflight föll + ingen e2e + inga bilder.

e2e_prod_390. Status: AVVIKELSE (preflight; punkt 1-3 OK, punkt 4 ej körd pga preflighten).

## JC

STATUS.md: session 390 överst med 384-388 markerade deployade (serverloggens tre tal 0/0/0, sviten 3121 passed 9 skipped). Session 386 flyttad till `docs/status_arkiv.md` (överst). `Senast uppdaterad: 2026-11-04 (session 390)`. CLAUDE.md: hashen på raden `Produktion kor commit` ändrad till `35dbb31` (sessionsreferens till 390).

Commit och push:

```
[main cc12ea1] docs: uppdatera CLAUDE.md och STATUS.md
 3 files changed, 21 insertions(+), 11 deletions(-)
To https://github.com/MaxWallin/StartKlart.git
   35dbb31..cc12ea1  main -> main
```

VPS git pull:

```
Updating 35dbb31..cc12ea1
Fast-forward
 CLAUDE.md            |  2 +-
 STATUS.md            | 22 ++++++++++++----------
 docs/status_arkiv.md |  8 ++++++++
 3 files changed, 21 insertions(+), 11 deletions(-)
```

COMMITS. Status: OK.

## JD

pilotklart:

```
Totalt: 5/5 PASS
```

sok_personnummer:

```
Inga personnummer hittade.
```

kontrollera_integritet:

```
RESULTAT: OK
```

spegla_docs:

```
Speglat 36 filer till /Users/max/StartKlart/output/docs
```

git_log:

```
cc12ea1 docs: uppdatera CLAUDE.md och STATUS.md
35dbb31 data(session388): ta bort flaggan endast_ytterdiameter for 76 Contura
befbc69 feat(session387): rokrorsdiametern i faktarutan + Schiedel bort
30f5508 data(session386): Contura rokror 150 mm i registret (124 rader)
b284aae feat(session385): skriv_rokror_384 skript + dry-run
```

Server stoppad, port 8000 fri:

```
stoppad
port 8000 fri
```

granska:

```
SKREV /Users/max/StartKlart/output/granskning/390.md
```

granska. Status: OK.

## Fallna kommandon (ur output/granskning/390.md ## FALLNA KOMMANDON)

Tidsstämplarna är från tidigare sessioner (384-388) i loggarkivet. De dyker upp eftersom `granska.py` läser alla arkivloggar nyare än basen 5d78f10.

- 2026-11-04T08:06:33Z `ls output/e2e_377/ output/e2e_380/`
- 2026-11-04T08:10:52Z `python3 output/pres_383/bilder.py`
- 2026-11-04T08:13:07Z `python3 output/pres_383/bilder.py`
- 2026-11-04T08:14:20Z `python3 output/pres_383/bilder.py`
- 2026-11-04T08:15:40Z `python3 output/pres_383/bilder.py`
- 2026-11-04T08:16:48Z `python3 output/pres_383/bilder.py`
- 2026-11-04T08:18:14Z `python3 output/pres_383/bilder.py`
- 2026-11-04T08:28:22Z `lsof -ti :8000`
- 2026-11-04T08:33:24Z `lsof -ti :8000`
- 2026-11-04T08:48:06Z `ls output/kartlaggning_384/`
- 2026-11-04T08:49:58Z `python3 output/kartlaggning_384/select_rokror.py`
- 2026-11-04T08:50:02Z `grep -E load_dotenv\|dotenv startklart/config/__init__.py startklart/config.py`
- 2026-11-04T08:53:36Z `grep -lE rokror\|rökrör data/byggr/`
- 2026-11-04T08:53:44Z `grep -lE rokror\|rökrör\|anslutningsstos startklart/data/byggr/`
- 2026-11-04T08:54:11Z `grep -lE rokror_diameter_mm scripts/`
- 2026-11-04T08:54:59Z `python3 -c import sys,os ... J\u00f8tul ... 305 ...`
- 2026-11-04T09:05:03Z `lsof -i :8000`
- 2026-11-04T09:21:11Z `ls output/kartlaggning_385/`
- 2026-11-04T09:21:35Z `python3 output/kartlaggning_385/urval.py`
- 2026-11-04T09:30:14Z `lsof -i :8000`
- 2026-11-04T09:49:38Z `python3 output/korningar/386/dumpa_fore.py`
- 2026-11-04T09:54:50Z `pytest ... 3 failed, 64 passed (session 386)`
- 2026-11-04T09:59:15Z `git ls-files --error-unmatch logs/server.pid`
- 2026-11-04T09:59:54Z `lsof -i :8000`
- 2026-11-04T10:15:07Z `grep -n endast_ytterdiameter startklart/`
- 2026-11-04T10:17:24Z `grep -n ... eld-rokror-justera static/`
- 2026-11-04T10:22:10Z `pytest ... 15 failed, 94 passed (session 387 iteration)`
- 2026-11-04T10:29:19Z `pytest tests/test_frontend_eldstad_behavior.py::test_c3_...`
- 2026-11-04T10:30:15Z `pytest tests/test_faktaruta_rokror_387.py -v (2 failed, 8 passed)`
- 2026-11-04T10:46:49Z `lsof -i :8000`
- 2026-11-04T10:47:08Z `git push origin main`
- 2026-11-04T11:02:02Z `git push origin main`
- 2026-11-04T12:20:22Z `lsof -i :8000 -t`
- 2026-11-04T12:21:22Z `lsof -i :8000`
- 2026-11-04T12:57:00Z `python3 output/e2e_prod_390/jb2.py` (session 390: AttributeError 'str' has no attribute 'get' i a_varumarken; rättat till `list(data.get('varumarken', []))` eftersom API:t returnerar strängar direkt; andra körningen OK)

## HEAD

- Lokalt: `cc12ea1`
- origin/main: `cc12ea1`
- VPS: `cc12ea1` (utdata ur JC `ssh root@... git pull`)

## Förslag

- `scripts/chrome_preflight` föll på example.com (nätverk/proxy). E2E fem kommuner är tränat beroende av en stabil Chrome-start — en separat preflight som pingar `127.0.0.1:8000/health` ger snabbare felbild och undviker att hela JB4 fastnar på example.com.
- `output/e2e_prod_381/gu2.py` använde `data.get('varumarken', [])` som dict-lista. API:t returnerar strängar. En kort kommentar i rutt-dokumentationen (eller en typad TypedDict i `startklart/routes/produkter.py`) skulle undvika samma miss i framtida e2e-skript.
- Granskningens `FALLNA KOMMANDON` innehåller 35 poster mest från 384-388. En rad per granska-rapport som skiljer "fallna i aktuell session" från "fallna i arkivloggar som ligger mellan basen och k.log" skulle förenkla rapportering.
