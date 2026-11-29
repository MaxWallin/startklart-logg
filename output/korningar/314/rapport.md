# AVSLUTSRAPPORT session 314

Nyckelord: BASLINJE, fast-forward, granska.

## ZC — forkontroll
Status: OK.

`output/ko/312/KLAR` och `output/ko/313/KLAR` finns. Specfilens storlek 3038 byte matchar prompten. `git fetch` tyst. `git log --oneline -5` for `main`, `origin/main` och `origin/natt/2026-10-28`:

```
3a8d720 feat(session311): kartlaggning av planritningskrav for eldstad i fem pilotkommuner
1609807 docs: uppdatera CLAUDE.md och STATUS.md
ac81f17 feat(session309): prov med --disable-quic + sok systempaverkan
27ef9f7 feat(session308): natdiagnos.py for att undersoka Chrome-nat efter sviten
1d18368 docs: uppdatera CLAUDE.md och STATUS.md
```

```
b19a210 feat(session313): utredning + skisser for planritning med namngivet rum, ytterv 0,3 m
c9b7c46 feat(session312): sparren fangar mv, absoluta sokvagar och python -m mot tests/
3a8d720 feat(session311): kartlaggning av planritningskrav for eldstad i fem pilotkommuner
1609807 docs: uppdatera CLAUDE.md och STATUS.md
ac81f17 feat(session309): prov med --disable-quic + sok systempaverkan
```

`git merge-base main origin/natt/2026-10-28` = main HEAD; fast-forward mojlig:

```
3a8d720199e69366fa7049f5e2572fd0d2d40204
```

```
3a8d720199e69366fa7049f5e2572fd0d2d40204
3a8d720199e69366fa7049f5e2572fd0d2d40204
3a8d720199e69366fa7049f5e2572fd0d2d40204
```

BASLINJE kordes med `--head 3a8d720...` efter `scripts/k.sh --ny` (en gammal `logs/STOPP` fran forsta provet pa fel gren blockerade annars):

```
BASLINJE OK
```

Nyckelord: BASLINJE.

## ZD — ihopslagning
Status: OK.

`git merge --ff-only origin/natt/2026-10-28`:

```
Updating 3a8d720..b19a210
Fast-forward
```

Berorda tester (samma som 312):

```
148 passed in 14.47s
```

`git diff --stat 3a8d720 HEAD -- startklart/ data/byggr/` tomt (ingen produktkod andrad).

`git push origin main`:

```
   3a8d720..b19a210  main -> main
```

HEAD = origin/main efter push:

```
b19a2107ff9252738379521e48119315414f6b37
b19a2107ff9252738379521e48119315414f6b37
```

Nyckelord: fast-forward.

## ZE — avslut
Status: OK.

STATUS.md: session 314 lagd overst, `Senast uppdaterad: 2026-10-29 (session 314)`, session 311 flyttad till `docs/status_arkiv.md`. Storlekar:

```
   17366 STATUS.md
   29994 CLAUDE.md
```

`test_docs_storlek`:

```
5 passed in 0.09s
```

Commit och push:

```
[main 4b5e060] docs: ihopslagning natt/2026-10-28 (session 314)
 2 files changed, 22 insertions(+), 10 deletions(-)
```

```
   b19a210..4b5e060  main -> main
```

Spegla docs:

```
Speglat 36 filer till /Users/max/StartKlart/output/docs
```

Server stoppad; port 8000 fri (lsof returnerar exit 1 nar porten ar fri):

```
stoppad
```

Grenen `natt/2026-10-28` raderas INTE. VPS: ej kontrollerad.

Granskning:

```
SKREV /Users/max/StartKlart/output/granskning/314.md
```

Fallna kommandon (ur `output/granskning/314.md`; de med `20:xx:xxZ`/`21:xx:xxZ` kommer fran 312/313 via arkivloggarna, de med `05:xx:xxZ` fran 314:s egen session):

- 2026-10-28T20:44:06Z `lsof -iTCP:8000 -sTCP:LISTEN -n -P` exit=1 (port fri; 312).
- 2026-10-28T21:22:28Z `ls output/utredning_313/` exit=1 (mappen fanns inte an; 313).
- 2026-10-28T21:23:54Z `python3 -c <geopandas>` exit=1 (MultiPolygon-geometri; 313).
- 2026-10-28T21:25:32Z `python3 output/utredning_313/skiss.py` exit=1 (ModuleNotFoundError; 313).
- 2026-10-28T21:27:29Z `grep -n id="eld- static/eldstad.html` exit=2 (fel sokvag; 313).
- 2026-10-28T21:34:08Z `git push origin natt/2026-10-28` exit=1 (`Everything up-to-date`-glitch; 313).
- 2026-10-28T21:34:13Z `git push origin natt/2026-10-28` exit=1 (samma glitch; 313).
- 2026-10-28T21:36:15Z `lsof -i :8000` exit=1 (port fri; 313).
- 2026-10-29T05:34:46Z `python3 scripts/baslinje.py --head 3a8d720...` exit=1 (var pa gren natt/2026-10-28, HEAD matchade inte --head; bytte till main sen).
- 2026-10-29T05:34:53Z `python3 scripts/baslinje.py --head 3a8d720...` exit=1 (`logs/STOPP` fran forra forsoket gjorde arbetskatalogen smutsig; rensades med `--ny`).
- 2026-10-29T05:35:04Z `bash scripts/baslinje.py --head ...` exit=2 (fel kommando: bash istallet for python3; kordes om med python3).
- 2026-10-29T05:38:14Z `lsof -iTCP:8000 -sTCP:LISTEN -n -P` exit=1 (port fri; vantat).

Nyckelord: granska.

## HEAD lokalt / origin / VPS
- HEAD lokalt (main): `4b5e06025c61819de110d43d088bbf0bbeb83b17`
- origin/main: `4b5e06025c61819de110d43d088bbf0bbeb83b17`
- origin/natt/2026-10-28: `b19a2107ff9252738379521e48119315414f6b37` (orord; grenen raderas INTE)
- VPS: ej kontrollerad.

## Forslag
- `scripts/baslinje.py` kraver att HEAD matchar `--head`-SHA exakt; vid gren-lage (HEAD = merge-base + egna commits) kan `--head` tolkas som "forvantat main-SHA" med `git merge-base --is-ancestor` istallet. Nytta: ihopslagningssessioner slipper byta gren fore BASLINJE. Risk: subtil regelandring kraver fler tester.
- Lagg en kort instruktion i `docs/ref/ko.md` for ihopslagningssessioner: forst `git switch main`, sedan `python3 scripts/baslinje.py --head <main-HEAD>`, sedan `--ny` bara om `logs/STOPP` finns. Nytta: inga tappade minuter pa fel kommando. Risk: dokument att halla uppdaterat.
- `scripts/k.sh --ny` arkiverar `logs/k.log` tyst; en logg-rad `# ny k.log; forra arkiverad till <fil>` i borjan skulle gora Loggkrav lattare att forsta nar en session startat om pa halva vagen. Nytta: tydligare felmeddelande vid Loggkrav-fel. Risk: ingen (enbart kommentar).
