# AVSLUTSRAPPORT — Session 272

## SZ — baslinje

Nyckelord: BASLINJE

```
$ bash scripts/k.sh wc -c /Users/max/StartKlart/output/spec/272_byggval_rattning.md
    3079 /Users/max/StartKlart/output/spec/272_byggval_rattning.md
```

```
$ ls -la output/ko/267/
-rw-r--r--  1 max  staff   149 Oct 24 23:22 KLAR
```

```
$ git switch main && git pull --ff-only && git rev-parse HEAD && git rev-parse origin/main
Already on 'main'
Already up to date.
f3f344453c25508d88bf4b5eaa6d10b1292054a3
f3f344453c25508d88bf4b5eaa6d10b1292054a3
```

```
$ python3 scripts/baslinje.py
BASLINJE anvander HEAD f3f344453c25508d88bf4b5eaa6d10b1292054a3
BASLINJE OK
```

Status: OK.

## TA — klartext och karta på iPhone

Nyckelord: klartext

(1) `static/js/map.js:selectBuilding` använder nu `byggvalRubrik(b.andamal)` (med fallback till rå andamal om byggval.js inte laddat) — `#sbc-sub` visar därmed klartext som rutorna över kartan: 'Komplementbyggnad — Byggnadsarea (BYA): ca 39 m²' istället för 'Komplementbyggnad;Komplementbostadshus — ...'.

(2) `initMap` har en hjälpare `_rvFitta` som kallar `invalidateSize()` före `fitBounds(...)` och körs tre gånger (direkt, 150 ms, 450 ms). Det tvingar kartan att refitta sig när iPhone-layouten stabiliserats, i stället för tidigare `fitBounds` → sent `invalidateSize` som räknade zoom mot 0 px bredd och tog polygonerna utanför vyn.

```
$ bash scripts/k.sh python3 -m pytest tests/test_byggval_272.py -v
tests/test_byggval_272.py::test_map_js_anvander_byggvalrubrik_i_sbc_sub PASSED
tests/test_byggval_272.py::test_map_js_invalidatesize_fore_fitbounds PASSED
tests/test_byggval_272.py::test_klartext_i_vald_rutan_iphone PASSED
tests/test_byggval_272.py::test_kartan_har_polygoner_pa_iphone_390 PASSED
4 passed in 29.65s
```

Bilder (iPhone 390x844 + dator 1280x900) i `output/korningar/272/`:
- `fore_rivning_karta_iphone.png`, `fore_rivning_karta_dator.png` (267:s efter-bilder: tom grå karta + rå text 'Komplementbyggnad; — Byggnadsarea (BYA): ca 39 m²')
- `efter_rivning_karta_iphone.png`, `efter_rivning_karta_dator.png` (nya: fastighetsgräns (röd streckad) + Friliggande småhus (grå) + vald Komplementbyggnad (röd) i kartan; sbc-sub-rutan 'Komplementbyggnad — Byggnadsarea (BYA): ca 39 m²').

Status: OK.

## TB — avslut

Nyckelord: granska

```
$ bash scripts/k.sh python3 -m pytest tests/ -q
2628 passed, 5 skipped, 59 warnings in 1840.66s (0:30:40)
```

```
$ bash scripts/k.sh wc -c STATUS.md CLAUDE.md
   15857 STATUS.md
   29994 CLAUDE.md
```

```
$ bash scripts/k.sh git push
To https://github.com/MaxWallin/StartKlart.git
   f3f3444..dc6afa2  main -> main
```

```
$ bash scripts/k.sh python3 scripts/spegla_docs.py
Speglat 35 filer till /Users/max/StartKlart/output/docs
```

```
$ bash scripts/k.sh bash scripts/server.sh status
stoppad
```

```
$ bash scripts/k.sh python3 scripts/granska.py --session 272 --bas f3f3444
SKREV /Users/max/StartKlart/output/granskning/272.md
```

Fallna kommandon (ur `output/granskning/272.md`):

```
2026-10-24T21:53:14Z  exit=1  cmd: ls -la /Users/max/StartKlart/data/lantmateriet/
2026-10-24T22:08:07Z  exit=1  cmd: python3 -m pytest tests/ -q
2026-10-24T23:02:43Z  exit=1  cmd: lsof -i :8000
```

Kommentar: (a) `data/lantmateriet/` existerar inte — en skanning av katalogtyp som inte används; produktkoden berörs ej. (b) Första pytest-körningen föll `tests/test_frontend_sektioner.py::test_cache_busting_js_har_version` eftersom `map.js?v=20261025a` skilde sig från övriga `?v=20261024a`; samtliga `<script src='js/...'>` i `static/index.html` samkörda till `?v=20261025a` → andra körningen `2628 passed, 5 skipped`. (c) `lsof -i :8000` returnerade exit=1 när inget svar hittades (porten var fri) — vilket var det förväntade utfallet.

Status: OK.

## HEAD

```
$ git rev-parse HEAD
dc6afa2c5eeab649a799099164d03b0793b4a48d
$ git rev-parse origin/main
dc6afa2c5eeab649a799099164d03b0793b4a48d
```

VPS: ej kontrollerad.

## Förslag

1. Lägg Leaflet lokalt under `static/vendor/leaflet/` — Playwright-sessionen blockerar unpkg.com (`ERR_BLOCKED_BY_CLIENT.Inspector`), så kartbeteende kan i dag bara testas via mock. Lokal fallback skulle låta Playwright testa rå Leaflet-rendering.
2. Lägg `#rv-map` + `#kb-map` i en gemensam Leaflet-helper (nu två nästan identiska `invalidateSize/fitBounds`-mönster) så att rätt fitBounds-ordning är svår att få fel i framtiden.
3. Bevara iPhone 390x844-vyn som en reserverad testdimension i `tests/test_byggval_272.py`-stilen för framtida kartändringar — iPhone-specifika layoutproblem har nu återfunnits två gånger (267, 272).
