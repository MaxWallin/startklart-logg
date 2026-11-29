# AVSLUTSRAPPORT Session 192 — STATUS PER BETECKNING for bokstavsbeteckningar

Gren: `natt/2026-10-19`. Ingen commit, merge eller push pa main.

## GT — baslinje pa grenen

Baslinje enligt specifikationen: HEAD = `636fa9f` = `origin/natt/2026-10-19`, `origin/main` = `28137cb`, arbetskatalog ren, aktiv gren `natt/2026-10-19`. `python3 scripts/baslinje.py --head 636fa9f` faller forvantat eftersom skriptet jamfor HEAD med `origin/main` (spec: grencheck gors manuellt). Fallna kommandon (ur `output/granskning/192.md`): `2026-10-19T06:20:41Z` (`bash scripts/baslinje.py` — tolkat som shell, ratat med `python3`), `2026-10-19T06:20:44Z` (`python3 scripts/baslinje.py --head 636fa9f` — forvantat STOPP pa grenen, grencheck gjord manuellt). BASLINJE.

```
636fa9f677a4ded4116e3968ac8da97ea1b30c9c
636fa9f677a4ded4116e3968ac8da97ea1b30c9c
28137cbcc341270fa4a771e2782c4f7c41cbdead
natt/2026-10-19
```

Status: OK.

## GU — rubrikmatchning for bokstavsbeteckningar

`scripts/granska_kort.py:_rubrik_status` regex andrad: `([A-Z]+\d+)` -> `([A-Z]{1,3}\d*)`. Fangar nu `GN`, `GO`, `AQ1`, `X1`; `HEAD` (4 bokstaver), `FALLNA KOMMANDON` (6 bokstaver), `F\u00f6rslag` (F fljs av icke-ASCII) exkluderas via `{1,3}` + `\b`. Ny `tests/test_granska_kort_192.py` (2 tester): bokstavsbeteckningar + X1 + exklusion av HEAD/FALLNA/F\u00f6rslag, rubriker i kodblock ignoreras. Alla befintliga 17 granska_kort-tester (test_granska_kort.py + test_granska_kort_191.py) oforandrade och grona. Nyckelord: _rubrik_status.

```
...................                                                      [100%]
19 passed in 7.22s
```

Korning av `granska_kort.py --session 191 --head-fore 28137cb --head-efter 636fa9f` listar nu `GN`-`GS` under STATUS PER BETECKNING (fore andringen `(inga)`):

```
## STATUS PER BETECKNING
## GN — baslinje och gren
Status: OK.
## GO — produktionskommando-hooken delar upp sammansatta kommandon
## GP — Neon-vakten skriver till egen loggfil
## GQ — ospårade filer som fäller baslinjen
## GR — granska_kort pålitlig
## GS — svit och avslut
```

Status: OK.

## GV — svit och avslut

Hela sviten mot standardserver (`bash scripts/k.sh bash scripts/server.sh start`): `2281 passed, 1 skipped, 54 warnings in 1122.38s (0:18:42)` = baseline 2279 + 2 nya (GU). Commit `fix(session192,GU): STATUS PER BETECKNING for bokstavsbeteckningar` + push av grenen. STATUS.md session 192 overst (`⏳ Session 192 (2026-10-19) — STATUS PER BETECKNING for bokstavsbeteckningar (gren natt/2026-10-19, ej ihopslagen)`), 189 flyttad till `docs/status_arkiv.md`, `Senast uppdaterad: 2026-10-19 (session 192)`, `test_docs_storlek` passerar. Commit `docs: uppdatera STATUS.md` + push av grenen. `scripts/spegla_docs.py` kord. Server stoppad. `scripts/granska.py --session 192 --bas 636fa9f` sist. VPS: ej kontrollerad (inga serverkommandon). Nyckelord: granska.

```
2281 passed, 1 skipped, 54 warnings in 1122.38s (0:18:42)
Speglat 30 filer till /Users/max/StartKlart/output/docs
stoppad
SKREV /Users/max/StartKlart/output/granskning/192.md
```

Status: OK.

## FALLNA KOMMANDON

Ur `output/granskning/192.md`:
- 2026-10-19T06:20:41Z (`bash scripts/baslinje.py` — tolkat som shell; ratat med `python3`)
- 2026-10-19T06:20:44Z (`python3 scripts/baslinje.py --head 636fa9f` — faller eftersom HEAD jamfors med `origin/main`; grencheck gjord manuellt enligt spec)

```
- 2026-10-19T06:20:41Z  exit=2
- 2026-10-19T06:20:44Z  exit=1
```

## HEAD

```
HEAD lokalt:            cc15d5865a481d349b9ffadad99d3cac0112ab0f
origin/natt/2026-10-19: cc15d5865a481d349b9ffadad99d3cac0112ab0f
origin/main:            28137cbcc341270fa4a771e2782c4f7c41cbdead
VPS: ej kontrollerad (inga serverkommandon)
```

## F\u00f6rslag

1. `scripts/baslinje.py` kan ta en `--jamfor-med <ref>`-flagga (default `origin/main`) sa att grenbaslinjer kan kontrolleras utan att skriva `logs/STOPP`.
2. `_rubrik_status` kan ocksa plocka upp statusraden nar den star inline med `Nyckelord: ... Status: OK.` (det ar fallet for GO-GR i 191-rapporten) — just nu matchar den bara standalone `Status:`-rader.
3. `granska_kort.py` kan skriva `--head-fore`/`--head-efter`-sha i rubriken `COMMITS` sa att manuella korningar efterat kan verifieras mot samma intervall.
