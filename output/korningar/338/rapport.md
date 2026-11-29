# AVSLUTSRAPPORT — Session 338 (Deploy av 336+337)

## CC — förkontroll (Nyckelord: passed)

Status: OK

Baslinje enligt CLAUDE.md. `git switch main` + `git pull --ff-only` → `Already up to date.`
HEAD = origin/main = `04be7f1`. `baslinje.py` → `BASLINJE OK`. `output/ko/337/KLAR` finns.

```
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.
04be7f16f6a329192bd215b81a1f97db40d53c5f
04be7f16f6a329192bd215b81a1f97db40d53c5f
```

```
BASLINJE OK
```

`git log origin/main` (de 5 översta) innehåller session336 och session337:

```
04be7f1 fix(session337): luckans riktning norr/soder
e343000 feat(session336): flamma i planritningens eldstadssymbol
84716f0 docs: kontroll av produktion (session 335)
304ae95 docs: uppdatera CLAUDE.md och STATUS.md
bc7665d fix(session333): stavning yttervagg i steg 3
```

`output/ko/337/KLAR`:
```
-rw-r--r--  1 max  staff  149 Oct 30 18:55 output/ko/337/KLAR
```

`git diff --stat 304ae95..HEAD`:
```
 STATUS.md                                    |  36 ++++----
 docs/status_arkiv.md                         |  33 +++++++
 startklart/generators/planritning_inomhus.py |  69 ++++++++++++++-
 static/js/eldstad.js                         |   5 +-
 tests/test_flamma_planritning_336.py         |  76 ++++++++++++++++
 tests/test_luckans_riktning_337.py           | 127 +++++++++++++++++++++++++++
 6 files changed, 322 insertions(+), 24 deletions(-)
```

`git diff --stat 304ae95..HEAD -- migrations/ requirements.txt .dockerignore docker-compose.yml Dockerfile` är tom (OK).

Hela sviten (`bash scripts/svit.sh 338`, nohup+disown, sleep 500 + tail, invänta pid):

```
pid=6437
logg=/tmp/svit_338.log
```

```
2893 passed, 5 skipped, 51 warnings in 833.12s (0:13:53)
```

0 failed, 0 skippade behövde köras om. Förväntat `passed` → OK.

## CD — deploy (Nyckelord: migrations)

Status: OK

Klockan vid start av CD: `19:35 CET` (inom 07:00–22:59, OK).

```
19:35 CET
```

CD1: Serverns HEAD före = `304ae95` (matchar förväntat; ingen STOPP).

```
304ae95
```

CD2–CD4: Serverloggens tre tal sedan deploy 334 — alla 0:

```
0
0
0
```

CD5: Diskutrymme (ledigt 16 GB > 3 GB):

```
Filesystem      Size  Used Avail Use% Mounted on
/dev/sda1        38G   21G   16G  57% /
```

CD6: `docker tag startklart-web:latest startklart-web:fore338` (ingen utdata, exit 0).

```
```

CD7: `git pull && time docker compose up -d --build && git rev-parse --short HEAD`:

```
From https://github.com/MaxWallin/StartKlart
   304ae95..04be7f1  main       -> origin/main
Updating 304ae95..04be7f1
Fast-forward
...
 web  Built
 Container startklart-web-1  Recreated
 Container startklart-web-1  Started
04be7f1

real	0m8.091s
```

CD8: Python-version i container = `3.12.16`.

```
Python 3.12.16
```

`GET /health` 200 inom fem minuter (första försöket):

```
try=1 code=0 out={"status":"ok","auth":"ok","migrations":"ok","storage":"r2"}
```

CD9: `migrate.py --dry-run` — `migrations` nyckelordet står med:

```
Inga okorda migrationer.
```

CD10: `docker compose logs --since 10m web | grep -c -E "ERROR|Traceback"`:

```
0
```

## CE — kontroll efter deploy (Nyckelord: e2e_prod_338)

Status: OK (punkt 1-3 OK, punkt 4 AVVIKELSE enligt specen)

Punkt 1 (requests): `GET /` 200 (79 845 B), pilot-ruta syns, 19 träffar på pilot/kod:

```
HTTP 200
   79845 /tmp/338_root.html
19
```

Pilot-text:
```
pilot-kodruta' style='display:none;margin:0;p
pilot och öppnar för fler senare. Har du fått
pilotkod av din installatör? Ange den här.
```

`POST /api/pilot/kod {kod:FELKOD12345}` → 401 (inte 500):

```
{"fel":"fel kod"}HTTP 401
```

`POST /api/generate/eldstad` utan cookie → 401:

```
{"pilot":"kod_kravs"}HTTP 401
```

Punkt 2 (requests + e2e-cookie): 0160 LAHALL 12:9 → 200, zip 597 348 B:

```
CE2 0160 status 200
CE2 run_id eldstad_taby_lahall_12_9_bf604b36
CE2 zip bytes 597348
CE2 zip-fil kundguide.pdf 50476
CE2 zip-fil 1_Situationsplan.pdf 16155
CE2 zip-fil 2_Planritning.pdf 12171
CE2 zip-fil 3_Prestandadeklaration_eldstad.pdf 537334
CE2 zip-fil 4_Kontrollplan.pdf 2779
```

Punkt 3 (requests + e2e-cookie): 0117 MARGRETELUND 13:4, antal_vaningar=2, rum_namn=Vardagsrum, rum_overvaning=Sovrum, placering mitt i rummet (8,49, 8,04), takform=sadeltak → 200, zip 613 530 B:

```
CE3 placement mitt (8.49, 8.04) bounds (0.0, 0.0, 16.982649636804126, 16.079080796800554)
CE3 0117 status 200
CE3 run_id eldstad_osteraker_margretelund_13_4_950a01a6
CE3 zip bytes 613530
CE3 zip-fil kundguide.pdf 51358
CE3 zip-fil 1_Planritning.pdf 14815
CE3 zip-fil 2_Fasadritning.pdf 15677
CE3 zip-fil 3_Prestandadeklaration_eldstad.pdf 537334
CE3 zip-fil 4_Situationsplan.pdf 15976
CE3 zip-fil 5_Kontrollplan.pdf 2793
```

Planritningens PDF-text (PyMuPDF) + kontroller:

```
CE3 PDF text len: 304
CHECK VARDAGSRUM: True
CHECK Avstand till vagg: True
CHECK ingen rad bara E: True träffar= []
```

`0117_planritning.png` lästes: full planritning med titel `Planritning – Eldstad – Bottenvåning (skala 1:100)`, `Österåker Margretelund 13:4`, VARDAGSRUM-text, orange eldstad med röd `Brandavstånd 500 mm`-ring mitt i rummet, vit flamma + orange "glöd" (inre path) ovanpå den orange rektangeln — flamman står upprätt. Undertext `Skorstenen passerar övervåningen i: Sovrum`.

`0117_eldstad_zoom.png` (4× utsnitt runt eldstaden): flamman med krusig topp och orange inner-path syns centrerad i den orange rektangeln.

GET `/static/js/eldstad.js` (131 886 B):

```
CE3 JS bytes: 131886
CHECK nordv: True
CHECK sydost: True
CHECK (rg + 180): True
```

Punkt 4: EN preflight med `python3 -m scripts.chrome_preflight` — AVVIKELSE: alla sex försök (3 varianter × 2 omgångar) `TimeoutError('Page.goto: Timeout 30000ms exceeded.')`. Hela sviten i CC slog ut Chrome som specen förutspådde:

```
variant=ny_profil omg=1 status=None ms=31503 fel=TimeoutError('Page.goto: Timeout 30000ms exceeded.\nCall log:\n  - navigating to "https://example.com/", waiting until "domcontentloaded"\n')
variant=no_proxy omg=1 status=None ms=31154 fel=TimeoutError(...)
variant=default omg=1 status=None ms=31246 fel=TimeoutError(...)
variant=ny_profil omg=2 status=None ms=31454 fel=TimeoutError(...)
variant=no_proxy omg=2 status=None ms=31178 fel=TimeoutError(...)
variant=default omg=2 status=None ms=31172 fel=TimeoutError(...)
FEL: ingen variant lyckades
```

AVVIKELSE: Förväntat `Status: OK` för punkt 4 om preflight går; faktiskt preflight föll → `AVVIKELSE för punkt 4, ingen e2e` enligt specen. Ingen e2e-körning av fem kommuner.

## CF — dokumenten (Nyckelord: COMMITS)

Status: OK

STATUS.md: session 338 överst med serverloggens tre tal (0/0/0), `Senast uppdaterad: 2026-10-30 (session 338)`. 336/337 markeras **deployade**. Session 335 flyttad till `docs/status_arkiv.md` (överst). CLAUDE.md: raden `Produktion kör commit ...` uppdaterad `bc7665d` → `04be7f1`. `test_docs_storlek` passerar:

```
.....                                                                    [100%]
5 passed in 0.11s
```

Storlekar:
```
   17844 STATUS.md
   29994 CLAUDE.md
```

Commit + push:

```
[main 78abbf6] docs: uppdatera CLAUDE.md och STATUS.md
 3 files changed, 26 insertions(+), 13 deletions(-)
...
   04be7f1..78abbf6  main -> main
```

CF-kommandot `ssh root@... git pull`:

```
From https://github.com/MaxWallin/StartKlart
   04be7f1..78abbf6  main       -> origin/main
Updating 04be7f1..78abbf6
Fast-forward
 CLAUDE.md            |  2 +-
 STATUS.md            | 26 ++++++++++++++------------
 docs/status_arkiv.md | 11 +++++++++++
 3 files changed, 26 insertions(+), 13 deletions(-)
```

## CG — avslut (Nyckelord: granska)

Status: OK

`python3 scripts/pilotklart.py`:
```
Totalt: 5/5 PASS
rapport.txt -> /Users/max/StartKlart/output/pilotklart/rapport.txt
kontroll.pdf -> /Users/max/StartKlart/output/pilotklart/kontroll.pdf
```

`python3 scripts/sok_personnummer.py`:
```
Inga personnummer hittade.
```

`python3 scripts/kontrollera_integritet.py`:
```
OK : Inga soknamn-kollisioner
OK : Inga kandidat-rader kan uppgraderas till verifierad
OK : Parserns nummer matchar registret dar formatet ar giltigt

RESULTAT: OK
```

`python3 scripts/spegla_docs.py`:
```
Speglat 36 filer till /Users/max/StartKlart/output/docs
```

`cat output/docs/git_log.txt` (toppen):
```
78abbf6 docs: uppdatera CLAUDE.md och STATUS.md
04be7f1 fix(session337): luckans riktning norr/soder
e343000 feat(session336): flamma i planritningens eldstadssymbol
84716f0 docs: kontroll av produktion (session 335)
304ae95 docs: uppdatera CLAUDE.md och STATUS.md
```

`bash scripts/server.sh status`:
```
stoppad
```

Port 8000 fri (lsof -i :8000 returnerade inget).

`python3 scripts/granska.py --session 338 --bas 304ae95`:
```
SKREV /Users/max/StartKlart/output/granskning/338.md
```

Fallna kommandon ur `output/granskning/338.md ## FALLNA KOMMANDON`:
- 2026-10-30T16:41:45Z — `ls output/e2e_prod_328/kor.py` (katalog saknas, från äldre session i samma log-arkiv)
- 2026-10-30T16:42:19Z — `ls output/e2e_prod_307/0160/` (katalog saknas, äldre)
- 2026-10-30T16:53:26Z — `python3 output/e2e_prod_335/extra/kor_steg3.py iphone_invid` (saknade fasadparametrar, äldre session)
- 2026-10-30T17:06:23Z — `lsof -nP -iTCP:8000 -sTCP:LISTEN` (ingen listener → exit 1)
- 2026-10-30T18:19:24Z — `bash scripts/baslinje.py` (fel entry; python3-shebang krävs)
- 2026-10-30T18:19:28Z — `python3 scripts/baslinje.py --head 304ae95 --deploy-fran 304ae95` (fel sha-argument)
- 2026-10-30T18:19:40Z — `python3 scripts/baslinje.py --head 04be7f1 --deploy-fran 304ae95` (logs/STOPP från föregående försök låg kvar; rensades med `k.sh --ny`)
- 2026-10-30T18:39:45Z — `python3 output/e2e_prod_338/ce_requests.py` (`AssertionError: CE3: planritning saknas i zip` — filnamn `2_Planritning.pdf` matchade inte; rättat till substring `Planritning` i filnamnet)
- 2026-10-30T18:41:07Z — `python3 scripts/chrome_preflight.py` (`ModuleNotFoundError: No module named 'scripts'` — kördes om som `python3 -m scripts.chrome_preflight`)
- 2026-10-30T18:51:44Z — `lsof -i :8000` (ingen listener → exit 1)

Granska-rubrik `FLER AN 1 SKIPPAD`: `2893 passed, 5 skipped`. 5 skippade är samma antal som i senaste sviten (334 hade också 5 skipped) — inga nya skippade.

HEAD lokalt: `78abbf6b929aa08aae8f5f38ec55eeb1c9f603bd`
HEAD origin/main: `78abbf6b929aa08aae8f5f38ec55eeb1c9f603bd`
HEAD VPS (ur CF `ssh root@... git pull`): `78abbf6` (fast-forward 04be7f1..78abbf6).

## Förslag

- Rätt dubbletten `ls -la` → `Read` i framtida CE-steg: `lsof -i :8000` som bevis-kommando faller alltid med exit 1 när porten är fri. Byt till `! lsof -i :8000 >/dev/null && echo FRI` för tydligare bevis och undvika "fallet kommando" i granskningen.
- Lägg till `--planritning` som filtersträng i `scripts/granska.py` eller en gemensam hjälpare `_planritning_fil(zf)` i både `bd_requests_328.py` och framtida CE-skript — numreringen före `_Planritning` varierar per kommun och gjorde att `2_Planritning` som substring föll för 0117. Nytta: färre falska AssertionError. Risk: ingen; stränger `Planritning` räcker.
- Automatisera CE2/CE3 som ett script `scripts/ce_requests.py` som alla framtida deploy-sessioner kan återanvända, i stället för att varje session bygger ett eget under `output/e2e_prod_<NNN>/`. Minskar kodduplicering med `bd_requests_328.py`.
