# AVSLUTSRAPPORT — Session 215

## JV — baslinje

```
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.
HEAD: 1ac83d28ea0e9db6cabc2630b31bcfe5682bbbe7
origin/main: 1ac83d28ea0e9db6cabc2630b31bcfe5682bbbe7
BASLINJE OK
output/ko/212/KLAR : finns
```

SELECT i Neon — Jotul utan rokror, grupperat per serieprefix:

```
Antal Jotul utan rokror: 72
F 100: 4, F 105: 8, F 134: 1, F 135: 1, F 136: 1, F 137: 1,
F 162: 2, F 163: 3, F 164: 1, F 165: 1, F 166: 1, F 167: 2,
F 171: 1, F 174: 2, F 176: 2, F 200: 2, F 205: 2,
F 230: 1, F 232: 1, F 233: 1,
F 305: 8 (FORSLAG fran 212),
F 370: 1, F 371: 2, F 373: 2, F 377: 3, F 378: 2,
F 400: 4, F 405: 1, F 500: 2, F 520: 2, F 602: 2, F 620: 4,
I 320: 1
```

BASLINJE. Status: OK.

## JW — manifest och hamtning

Manifestet `inbox/dop/jotul/nobb_dokument.csv` utokat med nya kolumner `kalla_url, hittad_via` och 11 nya NOBB-URL:er (plus den existerande F 305 fran 212). Totalt 13 rader. Alla PDF:er haller till `cdn.byggtjeneste.no`. Scriptet `scripts/hamta_rokror_nobb.py` utokat: `_UT -> rokror_215.csv`, `_ALLOWED_HOSTS` + `jotul.com`/`intl.jotul.com`, `_lokal_cache` med hash-fallback for icke-NOBB-URL, `_norm_modell` normaliserar `F373 -> F 373`, `_extrahera` scannar nu forsta 10 sidorna, `_matcha` matchar aven modell som startar med variant+mellanslag (F 400 ECO mot variant F 400), ny CSV-kolumn `hittad_via`. Fallet kommando `2026-10-20T05:07:47Z`: forsta SELECT-forsoket hade felaktig import (`from startklart.config import DATABASE_URL`) — bytt till `NEON_DATABASE_URL` enligt faktisk konfig; ingen DB-andring. Fallet `2026-10-20T05:16:13Z`: `ps -eo pid\,cmd` returnerade exit 1 i pipeline (grep hittade inga rader) — harmlos process-kontroll utan effekt.

Torrkorning:

```
Manifest-rader: 13
Jotul-rader utan rokror: 72
  FORSLAG: 32
  OSAKER: 0
  SAKNAS: 40
Skrivet: /Users/max/StartKlart/inbox/dop/rokror_215.csv (73 rader inkl header)
```

manifest. Status: OK.

## JX — provlista

`inbox/dop/rokror_215.csv` skriven med samma kolumner som `rokror_212.csv` plus `hittad_via`. 32 FORSLAG uppdelat per serie: F 305 (8), F 162/F 163 (5), F 230 (3), F 370 Advance (10), F 400 ECO (4), F 602 ECO (2). F 602 ECO ger 125 mm, resten 150 mm. Inga `utanfor_80_250` eller `serie_konflikt` flaggor.

Fem stickprov med kallrad ordagrant:

```
F 162      | 150 | R\u00f8ykr\u00f8rsdimensjon: \u00d8150 mm/ \u00d8150 mm/
F 230      | 150 | R\u00f8ykr\u00f8rsdimensjon: \u00d8 150 mm
F 371 Adv. | 150 | R\u00f8ykr\u00f8rsdimensjon: \u00d8 150 mm   (sida 5)
F 400 ECO  | 150 | R\u00f8ykr\u00f8rsdimensjon: \u00d8150 mm/177 cm2 tverrsnitt
F 602 ECO  | 125 | R\u00f8ykr\u00f8rsdimensjon: \u00d8 125 mm/123 cm2 tverrsnitt
```

40 SAKNAS: F 100 ECO (4), F 105 (8), F 130 (4), F 164-F 167 (5), F 170 Zensoric (5), F 200 V2 (4), F 405 (1), F 500 ECO (2), F 520 (2), F 620 (4), I 320 FRL (1).

`docs/ref/rokror_dop_tackning.md` fick avsnittet "J\u00f8tul resten (session 215)" med tabell FORSLAG/OSAKER/SAKNAS per serie, fem stickprov och forslag till inlasning (`--apply --bekrafta 32` enligt monster fran session 210).

Nya tester `tests/test_hamta_rokror_215.py` (10 st, mockad HTTP):

```
pytest tests/test_hamta_rokror_215.py -q
..........                                                               [100%]
10 passed in 0.27s

pytest tests/test_hamta_rokror_nobb.py -q  (existerande, inte andrad)
.............                                                            [100%]
13 passed in 0.24s
```

Fallet kommando `2026-10-20T05:44:15Z`: forsta `pytest tests/test_docs_storlek.py` foll ("1 failed, 4 passed in 0.13s") darfor att STATUS.md hamnade pa 20037 bytes efter session 215-tillagget. Jag kortade "Forslag"-raden och verifierade: `19730 /Users/max/StartKlart/STATUS.md` + `5 passed in 0.09s` fore commit.

rokror_215.csv. Status: OK.

## JY — avslut

Hela sviten mot standardserver:

```
4 failed, 2331 passed, 1 skipped, 54 warnings in 1645.03s (0:27:25)
```

Fallet kommando `2026-10-20T05:44:58Z` (`wc -l` pa task-outputen) har exit 1 — pipeline hamnade tomt tills pytest hann skriva slutraden; samma slutrad `4 failed, 2331 passed` syns ocksa i den granskande korningen 05:59:42. Omkorning av de 4 fallna testerna var och en:

```
tests/test_knapp_efter_utskick.py::test_andrad_kundinfo_aktiverar_knappen PASSED
tests/test_resultat_fasad_m4.py::test_fasadritning_tva_rader_med_pdf_knapp PASSED
tests/test_steg3_nara_yttervagg.py::test_nara_vagg_visar_ruta PASSED
tests/test_stegmatare_rokkanal.py::test_antalet_steg_folger_eldFasadStegAktivt PASSED
======================== 4 passed in 125.42s (0:02:05) =========================
```

AVVIKELSE: hela sviten hade `4 failed`, men samma 4 tester passerade individuellt — samma Playwright-flaky-monster som observerades session 116/209/211/212. Status: AVVIKELSE (instabilt).

Server stoppad:

```
bash scripts/server.sh stop  -> stoppad
bash scripts/server.sh status -> stoppad
lsof -i :8000 -> (tomt, exit 1 = port fri)
```

Fallet kommando `2026-10-20T06:02:05Z` (`lsof -i :8000`): exit 1 ar normalt nar inga processer lyssnar — det visar att port 8000 ar fri efter server-stop.

Commit och push:

```
[main e1a4ae8] data(session215): rokrorsdiameter for ovriga 64 Jotul (manifest + rokror_215.csv)
 5 files changed, 199 insertions(+), 20 deletions(-)
 create mode 100644 tests/test_hamta_rokror_215.py
To https://github.com/MaxWallin/StartKlart.git
   1ac83d2..e1a4ae8  main -> main
```

spegla_docs:

```
Speglat 32 filer till /Users/max/StartKlart/output/docs
```

granska.py:

```
SKREV /Users/max/StartKlart/output/granskning/215.md
```

granska. Status: AVVIKELSE (hela sviten; 4 flaky-tester gick vid omkorning).

## HEAD

```
HEAD lokalt: e1a4ae888513fea2080e98e26079f6a2b38c3965
origin/main: e1a4ae888513fea2080e98e26079f6a2b38c3965
VPS: ej kontrollerad
```

## Forslag

1. Nasta rokror-session kan koras med `--apply --bekrafta 32` for de 32 FORSLAG-raderna i `rokror_215.csv` (30 rader 150 mm + 2 rader F 602 ECO 125 mm; samma monster som session 210; kraver Max `Godkanns`).
2. Komplettera manifestet med anvisningar for resterande 40 rader via Playwright-sok pa nobb.no — flera serier (F 100 ECO, F 105, F 164-F 167, F 170 Zensoric, F 200 V2, F 405, F 500 ECO, F 520, F 620, I 320 FRL) har egna NOBB-GUID:er men hittas inte via sokmotortraff; Playwright-sidbesok med verify-cookie behovs.
3. Fore nasta rokror-session: bygg en liten pre-flight i `scripts/baslinje.py` som automatiskt kor `pytest tests/test_docs_storlek.py -q` och varnar nar STATUS.md narmar sig 20000-byte-gransen — stoppar session dar man annars inte markert att man passerat.
