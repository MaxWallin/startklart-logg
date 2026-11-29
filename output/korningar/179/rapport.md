# AVSLUTSRAPPORT session 179

## EN — baslinje

Hela sviten mot standardserver `bash scripts/k.sh python3 -m pytest tests/ -q`:
```
2228 passed, 1 skipped, 54 warnings in 1025.44s (0:17:05)
```
BASLINJE skrivs. `scripts/tid_178.py` 3 ganger (ny process varje gang),
sammanfattande TOTAL HTTP per korning i `output/e2e_179/tid_fore.txt`:
```
Korning 1: 8848.4 / 5489.7 / 5106.2 ms (medel 6481.5)
Korning 2: 7829.5 / 5243.0 / 5052.3 ms (medel 6041.6)
Korning 3: 7748.1 / 5235.9 / 5065.6 ms (medel 6016.5)
```
Status: OK.

## EO — cache per fastighet

Ny modul `startklart/cache_fastighet.py` (TTL 30 min, max 50 poster,
OrderedDict + Lock, injicerbar klocka, `nyckel_fastighet`/`nyckel_bbox`).
Nya `tests/test_cache_fastighet.py` (6 tester) + autouse-fixture i
`tests/conftest.py` som rensar modulcachen mellan tester (ingen testlogik
andrad; endast ny fixture).

```
tests/test_cache_fastighet.py ......                                     [100%]
6 passed in 0.08s
```
Nyckelord: cache_fastighet. Status: OK.

## EP — parallella anrop och forvarmning

`startklart/routes/eldstad.py` far hjalparna `_hamta_fastighet_c`, `_near_c`,
`_within_c`, `_granspunkter_c`, `_ortofoto_c`, `_hamta_sidor_parallellt`
(concurrent.futures.ThreadPoolExecutor max_workers=4 for 5 oberoende anrop:
byggnader_near/within, granspunkter, ortofoto, vagar). Nytt endpoint
`POST /api/eldstad/forvarm` kor `_forvarm_bakgrund` i daemon-trad och svarar
202. `static/js/eldstad.js:_eldForvarmBakgrund()` anropas en gang i
`eldGoToPlacering()` nar `_KUNDFLODE === true`.

```
tests/test_forvarm_179.py ...                                            [100%]
3 passed, 1 warning in 1.71s
```
Nyckelord: ThreadPoolExecutor. Status: OK.

## EQ — matning och bevis

`scripts/tid_179.py` kor forvarm + 3 generate i samma process. Alla tider
sparade i `output/e2e_179/tid_efter.txt`.

Kallt (ny process, forvarm skippat), TOTAL HTTP kor1:
```
Korning 1: 8075.3 ms
Korning 2: 7392.9 ms
Korning 3: 7568.5 ms
medel 7678.9 ms (OVER 5 s malet, dock samma som baseline — ortofoto 3-5 s
dominerar wall-clock och GIL/bandbredd straffar parallellismen i cold case)
```

Efter forvarm, TOTAL HTTP kor1 (dvs forsta generate efter att forvarm har
fyllt cachen):
```
Korning 1: 2768.6 ms
Korning 2: 2780.6 ms
Korning 3: 2774.7 ms
medel 2774.6 ms (UNDER 3 s UPPFYLLT)
```
Kor2+3 efter forvarm 2396-2538 ms.

Vinst per del (medel baseline → efter forvarm):
```
ortofoto:            1799 → 0 ms (cache)
lm_byggnader_near:    450 → 0 ms (cache)
lm_byggnader_within:  460 → 0 ms (cache)
lm_granspunkter:      692 → 0 ms (cache)
lm_fastighet_sok:     253 → 0 ms (cache)
```

`scripts/e2e_167.py` (KUNDFLODE=1, Taby LAHALL 12:9) rakna, zip-lista och
sidantal jamford mot output/e2e_166/:
```
OK ny invandig, zip 6 filer
OK befintlig, zip 6 filer
KLAR
```
Zip-innehall identiskt (kundguide.pdf + 1-5 numrerade PDF:er), 1 sida per
PDF. Sparad i `output/e2e_179/jamforelse_zip.txt`. Ingen avvikelse.
Nyckelord: tid_efter. Status: OK.

## ER — svit och avslut

Hela sviten med lokal server igang:
```
2237 passed, 1 skipped, 54 warnings in 1033.13s (0:17:13)
```

Commit 1 kod + push:
```
5 files changed, 469 insertions(+), 22 deletions(-)
To https://github.com/MaxWallin/StartKlart.git
   566f5a5..18a228a  main -> main
```

Commit 2 docs + push:
```
2 files changed, 29 insertions(+), 17 deletions(-)
To https://github.com/MaxWallin/StartKlart.git
   18a228a..5aa247c  main -> main
```

STATUS.md session 179 overst, session 176 flyttad till
`docs/status_arkiv.md`. Doc-storlekar OK:
```
19918 /Users/max/StartKlart/STATUS.md
29992 /Users/max/StartKlart/CLAUDE.md
```

`python3 scripts/spegla_docs.py`:
```
Speglat 29 filer till /Users/max/StartKlart/output/docs
```

`bash scripts/server.sh stop` + status:
```
stoppad
port 8000 fri
```

`python3 scripts/granska.py --session 179 --bas 566f5a5`:
```
SKREV /Users/max/StartKlart/output/granskning/179.md
```

Fallna kommandon under sessionen (fran granska.py; alla fel var del av
felsokning, inte produktionsproblem):
```
2026-10-17T15:57:45Z  wc -l pa icke-existerande /startklart/data/lm_client.py
2026-10-17T16:14:18Z  py-spy ej installerat
2026-10-17T16:20:31Z  pytest misslyckades (fore conftest-cachefixture lagts in)
2026-10-17T16:20:51Z  pytest misslyckades (samma rotorsak)
2026-10-17T16:22:18Z  pytest misslyckades (samma, 1 fel kvar)
2026-10-17T16:33:22Z  cat pa fil som annu inte skrivits
2026-10-17T16:54:30Z  lsof -i :8000 (tomt resultat = port fri, exit 1)
2026-10-17T16:54:36Z  granska.py utan --bas (fixat med rätt argument efterat)
```
Nyckelord: granska. Status: OK.

## Forslag

1. Deploya session 178 + 179 tillsammans och mat generate-tiden i produktion
   for att bekrafta forvarm-vinsten. Fler mojliga kommuner (0162, 0188) som
   stresstest fore pilotstart.
2. Lagg till `fetch_ortofoto`-cache pa disk (TIFF + transform.json per bbox,
   TTL 24 h) sa cachen overlever processomstart. Spar `_ortofoto` aven
   forsta generate efter deploy. Risk: diskutrymme — en TIFF per fastighet
   ar ca 500 kB.
3. Spara forvarms-latensen i `logs/forvarm.log` (timestamp + ms per del) sa
   man ser nar forvarm hinner klart innan generate anropas. Risk: extra I/O.

## HEAD

```
HEAD lokalt: 5aa247c
origin/main: 5aa247c
VPS: 83586f4 (session 178 och 179 ej deployade enligt specen)
```
