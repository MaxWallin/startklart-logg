# AVSLUTSRAPPORT — Session 422

Spec `output/spec/422_dockerignore_data_regler.md` (3362 B, enligt `wc -c`). Dagsession på main, ingen deploy.

## NQ — baslinje och kartläggning

Status: OK.

`output/ko/421/KLAR` finns. `git switch main`, `git pull --ff-only`, baslinje OK, HEAD = origin/main = `8e572cf7827480383f7e42cf1f5d73a97031be41`:

```
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.
8e572cf7827480383f7e42cf1f5d73a97031be41
8e572cf7827480383f7e42cf1f5d73a97031be41
BASLINJE anvander HEAD 8e572cf7827480383f7e42cf1f5d73a97031be41
BASLINJE OK
```

`.dockerignore` på HEAD (7 rader):

```
.git
.env
data/
output/
__pycache__
*.pyc
.venv
```

`Dockerfile` på HEAD:

```
FROM python:3.12-slim
RUN apt-get update && apt-get install -y --no-install-recommends gdal-bin libgdal-dev libgeos-dev libproj-dev && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
CMD ["python3", "-m", "uvicorn", "startklart.server:app", "--host", "0.0.0.0", "--port", "10000"]
```

`data/`-radens historik: `git log -S'data/' -- .dockerignore`:

```
3cdb429 deploy: render config
```

Lokalt under `data/` (sparade/spårade i git):

```
data/regler/kontrollplan_eldstad.json
data/regler/skorsten_genomforing.json
data/regler/skorstenshojd_nvi3000.json
```

`docs/regler/` spårade:

```
docs/regler/kontrollplan_akersberga_foto_2026-11-05.jpg
docs/regler/kontrollplan_eldstad_akersberga.md
docs/regler/nvi3000_skorstenshojd_foto_2026-11-05.jpg
docs/regler/skorsten_genomforing.md
docs/regler/skorstenshojd_nvi3000.md
```

Lokalt under `data/` finns även stora ospårade kataloger (stoppas av `.gitignore` `/data/*` + `!/data/regler/`): `byggnad_0115/0117/0160/0162/0188` (~12–43 MB var), `fi_0115/0117/0160/0162/0180/0188/9999` (upp till 162 MB), `topo50_*`, `storage`, `.DS_Store`. Endast `data/regler/` är spårat → det är det enda som ska in i bilden.

Grep efter `data/` i `startklart/`: bara kommentarer i `startklart/mejl/{innehall,upload}.py` som refererar `data/byggr/{kod}.json`. Faktisk sökväg är `__file__/../data/byggr`, dvs `startklart/data/byggr/` — spårat i git, oberört av `data/`-mönstret i `.dockerignore`.

Grep `regelregister` i `startklart/rules/`:

```
startklart/rules/nvi3000.py:4:from startklart import regelregister
startklart/rules/nvi3000.py:15:        _CACHE = regelregister.las(_REGEL_ID)
startklart/rules/skorsten_genomforing.py:5:from startklart import regelregister
startklart/rules/skorsten_genomforing.py:16:        _CACHE = regelregister.las(_REGEL_ID)
```

`startklart/regelregister.py:8`: `_DATA_DIR = _ROT/data/regler` — enda sökvägen produktion läser som `.dockerignore` utesluter.

Slutsats: `.dockerignore` är enda rättningen. Ingen produktkod ändras.

BASLINJE skrivs:

```
BASLINJE
```

## NR — rättning och test

Status: OK.

`.dockerignore` efter rättningen:

```
.git
.env
data/
!data/regler/
!data/regler/**
output/
__pycache__
*.pyc
.venv
```

Dockers tolkning: `!data/regler/` återinkluderar katalogen och `!data/regler/**` återinkluderar hela innehållet (`**` matchar vilken sekvens som helst inkl. `/`); sista matchande mönster avgör.

`pathspec`-paketet finns inte i `requirements.txt`:

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pathspec; print(pathspec.__version__)
ModuleNotFoundError: No module named 'pathspec'
```

`tests/test_dockerbild_422.py` har därför en egen glob-till-regex-parser som dokumenterar reglerna: tomma rader och `#`-kommentarer hoppas över; `!` negerar; `**` → `.*`; `*` → `[^/]*`; en katalog matchar sig själv och allt under; sista matchande mönster avgör. 7 tester kontrollerar att `data/regler/`, `docs/regler/` och `startklart/data/` kommer med i bilden, att varje regel i `data/regler/*.json` har sitt `dokument` + `foton` med, och att en påhittad `.dockerignore` med bara `data/` stänger ute `data/regler/kontrollplan_eldstad.json` men släpper igenom `startklart/data/byggr/0115.json`.

Server startad via `bash scripts/k.sh bash scripts/server.sh start`:

```
SERVER OK
```

Körning av nya testet plus `tests/test_regelregister.py` och `tests/test_docs_storlek.py`:

```
...........................                                              [100%]
27 passed in 0.36s
```

Rerun 1:

```
...........................                                              [100%]
27 passed in 0.34s
```

Rerun 2:

```
...........................                                              [100%]
27 passed in 0.35s
```

0 failed, 0 skipped i alla tre körningarna. Nyckelord: dockerignore.

## NS — avslut

Status: OK.

`docs/ref/ko.md` fick raden `Ny katalog som produktionen laser: kontrollera .dockerignore (test_dockerbild_422).` ovanför `## Processer`. `CLAUDE.md` fick samma rad (med `läser`) sist under `## Regler i produkten som inte får brytas`.

STATUS.md uppdaterad: `Senast uppdaterad: 2026-11-06 (session 422)`, session 422 överst, session 417 flyttad till `docs/status_arkiv.md`.

Doc-storlekar efter uppdatering:

```
   29661 CLAUDE.md
   17444 STATUS.md
 1108635 docs/status_arkiv.md
```

CLAUDE.md < 30 000, STATUS.md < 20 000.

Commit (ett steg; docs + .dockerignore + test i samma commit):

```
[main 0f910b8] 422: data/regler med i Docker-bilden (.dockerignore) + test
 6 files changed, 179 insertions(+), 9 deletions(-)
 create mode 100644 tests/test_dockerbild_422.py
```

Push:

```
To https://github.com/MaxWallin/StartKlart.git
   8e572cf..0f910b8  main -> main
```

Server stoppad, port 8000 fri:

```
stoppad
port 8000 fri
```

`spegla_docs.py`:

```
Speglat 37 filer till /Users/max/StartKlart/output/docs
```

`granska.py --session 422 --bas 8e572cf7827480383f7e42cf1f5d73a97031be41`:

```
SKREV /Users/max/StartKlart/output/granskning/422.md
```

FALLNA KOMMANDON ur granskningen: 2026-11-06T10:16:31Z (`python3 -c "import pathspec"` — paketet saknas, förväntat; styrde valet att skriva egen parser i testet), 2026-11-06T10:21:16Z (`lsof -i :8000` — exit 1 betyder "inga träffar", dvs porten är fri; omedelbart följt av `|| echo port 8000 fri`). Inga produktionskommandon, ingen SAKERHET-träff. Nyckelord: granska.

VPS: ej kontrollerad.

## Förslag

- Fånga rotorsaken till 421-STOPP i hooken: lägg till test som kör `docker build --dry-run` lokalt när `.dockerignore`, `Dockerfile` eller `requirements.txt` ändras (nytta: deploy stoppas inte först i produktion; risk: långsamt lokalt bygge).
- Lägg till `pathspec` i `requirements-dev.txt` så framtida `.dockerignore`-tester kan använda den etablerade parsern istället för egen tolkning (nytta: färre buggar i glob-tolkningen; risk: extra dev-dep).
- Ersätt `COPY . .` i `Dockerfile` med explicita `COPY`-rader för `startklart/`, `data/regler/`, `docs/regler/`, `scripts/`, `migrations/`, `static/`, `requirements.txt` (nytta: bild blir mindre och beroendet av `.dockerignore` försvinner; risk: en ny katalog måste läggas till explicit, vilket `test_dockerbild_422` inte fångar — testet antar `COPY . .`).

HEAD lokalt: `0f910b8c5eb6f54c6a9ce0a2a7b76015f808e398`
origin/main: `0f910b8c5eb6f54c6a9ce0a2a7b76015f808e398`
VPS: ej kontrollerad
