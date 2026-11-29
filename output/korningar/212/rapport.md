# AVSLUTSRAPPORT session 212

## JH — baslinje

Baslinje OK. HEAD = origin/main = `1b20706a3e2274fc3924df46acd1f071cdee31bb`. Arbetskatalog ren.

```
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.
```

```
BASLINJE OK
```

SELECT i Neon fordelat per varumarke (eldstad, verifierad, utan `rokror_diameter_mm`):

```
{'varumarke': 'Contura', 'count': 145}
{'varumarke': 'Jøtul', 'count': 72}
{'varumarke': 'Schiedel', 'count': 5}
```

Jotul-modeller utan rokror (72 st, exempel pa de forsta):

```
Jotul saknar rokror: 72
{'id': 'b1c1c214-5a70-4783-921c-56a0c255bfc5', 'modell': 'F 100 ECO 2 LL'}
{'id': '74aa8ddf-a511-40f6-82db-b3eeb6c0ca2f', 'modell': 'F 100 ECO 2 LL SE'}
{'id': 'ab255dd2-c278-46da-9526-b7d6a7c95724', 'modell': 'F 100 ECO.2 LL'}
```

Schiedel-raderna i rokror_204.csv ar alla fristaende eldstader (typ=eldstad), ej skorsten/rokkanal: Fornax, Mimas 150, Proteus, Sargas 1, Sargas 3 (LAS). Schiedels PERMETER SMOOTH-serie ligger som typ=skorsten utanfor denna lista. Falne kommando `2026-10-19T19:49:00Z` orsakad av att kolumnen `kategori` inte finns i produkt-tabellen; data finns under `specs->>kategori` som dock ocksa ar NULL for dessa 5 rader (fallback: `typ`-faltet).

Nyckelord: BASLINJE. Status: OK.

## JI — hamtning fran NOBB

Nytt skript `scripts/hamta_rokror_nobb.py` (260 rader, ren ASCII, dry-run only). Robots-check per host (`cdn.byggtjeneste.no` + `nobb.no`), 2 s delay, PDF-magic-kontroll, cache under `inbox/dop/nobb/`. Regex: `R\u00f8ykr\u00f8rsdimensjon|R\u00f8gr\u00f8rsdimension|R\u00f6kr\u00f6rsdimension|Flue outlet` + mm. Manifest: `inbox/dop/jotul/nobb_dokument.csv` med 1 rad for Jotul F 305 (NOBB-GUID `19e865ca-1a65-4fc1-b2b6-d685c364017d`). Fallet kommando `2026-10-19T19:51:32Z` ar `api.nobb.no` som inte finns (DNS-fel) — bekraftelse av att nobb saknar oppet API.

Robotskoll (ingen Disallow):

```
200 text/plain
Sitemap: https://nobb.no/sitemap.xml
```

Hamtning (bekraftar att cdn.byggtjeneste.no levererar PDF utan verify-cookie):

```
200 application/pdf size=7359139
00000000: 2550 4446 2d31 2e36 0a25                 %PDF-1.6.%
```

Kor skriptet mot DB och manifest:

```
Manifest-rader: 1
  dok F 305 varianter= ['F 305', 'F 305 B', 'F 305 C', 'F 305 C B', 'F 305 C LL', 'F 305 C SL', 'F 305 LL', 'F 305 R', 'F 305 R B', 'F 305 R LL', 'F 305 R SL', 'F 305 SL'] rokror= 150 sida= 8
Jotul-rader utan rokror: 72
Skrivet: /Users/max/StartKlart/inbox/dop/rokror_212.csv
  FORSLAG: 8
  OSAKER: 0
  SAKNAS: 64
```

Fem stickprov ur F 305-anvisningen (sida 8 i PDF:en, kallrad ordagrant):

```
2987a5c3-...,Jøtul,F 305 B,150,https://cdn.byggtjeneste.no/nobb/19e865ca-1a65-4fc1-b2b6-d685c364017d,Røykrørsdimensjon: Ø 150 mm,FORSLAG,
6d5c4d13-...,Jøtul,F 305 LL,150,...,Røykrørsdimensjon: Ø 150 mm,FORSLAG,
736063c7-...,Jøtul,F 305 SL,150,...,Røykrørsdimensjon: Ø 150 mm,FORSLAG,
0d4b8b1a-...,Jøtul,F 305 R B,150,...,Røykrørsdimensjon: Ø 150 mm,FORSLAG,
6f0e0d2b-...,Jøtul,F 305 R SL,150,...,Røykrørsdimensjon: Ø 150 mm,FORSLAG,
```

Dokumentets titelsida listar explicit F 305 B, F 305 LL, F 305 SL, F 305 R B, F 305 R LL, F 305 R SL, F 305 C B, F 305 C LL, F 305 C SL. De 8 F 305-raderna i registret (F 305 B x2, F 305 LL x2, F 305 R B, F 305 R LL, F 305 R SL, F 305 SL) matchar dokumentets explicita varianter.

Nyckelord: byggtjeneste. Status: OK.

## JJ — provlista och tackning

`inbox/dop/rokror_212.csv` skriven (73 rader: 1 header + 72 Jotul-rader). Alla 8 F 305-varianter far FORSLAG 150 mm; ovriga 64 Jotul-rader far SAKNAS. Alla varden inom 80-250 mm. Ingen `serie_konflikt`-flagga (bara ett dokument i manifestet).

```
FORSLAG: 8
OSAKER: 0
SAKNAS: 64
```

`docs/ref/rokror_dop_tackning.md` fick nytt avsnitt `Jotul via NOBB (session 212)` med tabellen (72 utan rokror → 8 FORSLAG / 0 OSAKER / 64 SAKNAS), fem stickprov med kallrad ordagrant, Schiedel-utredningen (de 5 raderna ar typ=eldstad fristaende, PERMETER SMOOTH ar typ=skorsten) och forslag till inlasning: torrkorning + `--apply --bekrafta 8` (samma monster som session 210).

```
diff --stat 1b20706..HEAD:
 docs/ref/rokror_dop_tackning.md |  28 +++++
```

Nyckelord: rokror_212.csv. Status: OK.

## JK — avslut

Ny testfil `tests/test_hamta_rokror_nobb.py` (13 tester, mockad HTTP via `unittest.mock`, ingen natverkstrafik). Inga befintliga tester andrade.

```
tests/test_hamta_rokror_nobb.py::test_nobb_guid_matchar PASSED           [  7%]
tests/test_hamta_rokror_nobb.py::test_regex_roykroersdimensjon PASSED    [ 23%]
tests/test_hamta_rokror_nobb.py::test_matcha_forslag_exakt_variant PASSED [ 53%]
tests/test_hamta_rokror_nobb.py::test_hamta_pdf_mockad PASSED            [100%]

============================== 13 passed in 0.26s ==============================
```

Hela sviten mot standardserver (`bash scripts/server.sh start` utan env):

```
FAILED tests/test_knapp_efter_utskick.py::test_andrad_kundinfo_aktiverar_knappen
1 failed, 2324 passed, 1 skipped, 54 warnings in 1417.13s (0:23:37)
```

AVVIKELSE: Fallet test `tests/test_knapp_efter_utskick.py::test_andrad_kundinfo_aktiverar_knappen` passerade i isolation efteratonk (`1 passed in 46.06s`) — samma flaky-monster som noterats i STATUS sessioner 116, 209, 211. Ingen koppling till denna sessions andringar. Fallet tidsstampel i granskningsrapporten: `2026-10-19T20:22:02Z`.

Dokstorlek (STATUS.md < 20000, CLAUDE.md < 30000):

```
   18871 STATUS.md
   29992 CLAUDE.md
```

Commit och push:

```
[main 1ac83d2] docs(session212): rokrorsdiameter Jotul ur NOBB, provlista (ej inlast)
 5 files changed, 439 insertions(+), 12 deletions(-)
 create mode 100644 scripts/hamta_rokror_nobb.py
 create mode 100644 tests/test_hamta_rokror_nobb.py
To https://github.com/MaxWallin/StartKlart.git
   1b20706..1ac83d2  main -> main
```

Spegla + stop + granska:

```
Speglat 32 filer till /Users/max/StartKlart/output/docs
```

```
stoppad
```

Server stoppad (`lsof -i :8000` returnerade utan output; fallet tidsstampel `2026-10-19T20:27:53Z` beror pa att lsof returnerar exit=1 nar inga processer matchar — bekraftelse att porten ar fri).

```
SKREV /Users/max/StartKlart/output/granskning/212.md
```

VPS: ej kontrollerad (inga serverkommandon). Nyckelord: granska. Status: OK.

## Forslag

1. Kor skrivning av `specs.rokror_diameter_mm=150` for de 8 F 305-raderna med `--apply --bekrafta 8` (kraver Max `Godkanns`), samma monster som session 210.
2. Utvidga `inbox/dop/jotul/nobb_dokument.csv` med fler Jotul-serier (F 100, F 162, F 200, F 400, F 500, F 600). nobb.no:s verify-steg ar en terms-of-use-cookie — kan losas med Playwright efter Max OK, men ar ingen personuppgiftsinskickning.
3. Fallet kommando-radet `cmd: lsof -i :8000` i granskningsrapporten (exit=1 nar inget matchar) ar en falsk positiv i vart falldetektions-flode — `scripts/granska.py` kan filtrera `lsof -i :<port>` som returnerar exit=1 utan feldata, eftersom det ar en normal `inga tratfar`-signal.

## HEAD lokalt / origin/main

```
HEAD lokalt : 1ac83d28ea0e9db6cabc2630b31bcfe5682bbbe7
origin/main : 1ac83d28ea0e9db6cabc2630b31bcfe5682bbbe7
VPS         : ej kontrollerad
```

Fallna kommandon-tidsstamplar i granskningsrapporten: `2026-10-19T19:49:00Z`, `2026-10-19T19:51:32Z`, `2026-10-19T20:22:02Z`, `2026-10-19T20:27:53Z`.
