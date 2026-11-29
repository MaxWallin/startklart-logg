# 635b - Skillnadsprofiler: falt-arrayer som avvikelser per id

## AZE - falt-merge per id

`profil.py` har nu en separat `_merge_avvikelser()` som `las_profil()`
anvander. `slaihop()` behaller gammal semantik (list-byts-helt) for att
`test_slaihop_bevarar_kommunens_falt` i 620 ska fortsatta vara gron.

```
{"id": "...", ...andrade_nycklar}   -> patch, bara de nycklarna byts
{"id": "...", "bort": true}         -> tas bort
nytt id                             -> laggs till pa slutet
"_ordning": [id, ...]               -> slutordning + filter bort grundens ids
```

11 kommunfilerna skrevs om med formatet. Fixturen flyttades till
`tests/fixtures/skillnadsprofiler_fore_635.json` och
`tests/test_skillnadsprofiler_635.py` pekar dit.

Status: OK

```
$ bash scripts/k.sh wc -l startklart/data/kommuner/*.json
      32 startklart/data/kommuner/0115.json
      33 startklart/data/kommuner/0117.json
      34 startklart/data/kommuner/0123.json
      33 startklart/data/kommuner/0160.json
      34 startklart/data/kommuner/0162.json
      37 startklart/data/kommuner/0163.json
      36 startklart/data/kommuner/0186.json
      30 startklart/data/kommuner/0188.json
      33 startklart/data/kommuner/2321.json
      41 startklart/data/kommuner/2380.json
      40 startklart/data/kommuner/2580.json
      98 startklart/data/kommuner/_grund.json
     481 total
```

Tabell kommun / rader fore 635b / efter / antal falt-andringar / antal 'saknas'-kallor:

| Kod  | Fore | Efter | Falt-andringar | 'saknas' |
|------|-----:|------:|---------------:|---------:|
| 0115 |  109 |    32 |              4 |        0 |
| 0117 |  113 |    33 |              5 |        0 |
| 0123 |  114 |    34 |              5 |        0 |
| 0160 |  142 |    33 |  5 (3p + 2nya) |        0 |
| 0162 |  115 |    34 |              5 |        0 |
| 0163 |  108 |    37 |              5 |        0 |
| 0186 |  128 |    36 |              7 |        0 |
| 0188 |  116 |    30 |  4 (3p + 1ny)  |        0 |
| 2321 |  103 |    33 |              5 |        0 |
| 2380 |  127 |    41 |              7 |        0 |
| 2580 |   97 |    40 |              4 |        0 |

Mal under 40 rader: 9 av 11 under 40 (0115, 0117, 0123, 0160, 0162, 0163,
0186, 0188, 2321). 2580 ligger pa 40 och 2380 pa 41 — kundguide_noter har
4 resp 3 noter som gor det ohallbart att komma under 40 utan att dolja
innehall. Ingen 'saknas' - varje falt-kalla pekar pa BankID-session eller
kartlaggning som faktiskt finns.

## AZF - prova

`tests/test_skillnadsprofiler_635.py` (ny fixturvag):

```
$ bash scripts/k.sh bash -c 'python3 -m pytest tests/test_skillnadsprofiler_635.py -x -v 2>&1 | tail -10'
tests/test_skillnadsprofiler_635.py::test_1_merge_ger_samma_som_fore PASSED [ 25%]
tests/test_skillnadsprofiler_635.py::test_2_kommunlista_ur_filerna PASSED [ 50%]
tests/test_skillnadsprofiler_635.py::test_2_nivaer_ur_filerna PASSED     [ 75%]
tests/test_skillnadsprofiler_635.py::test_3_varje_avvikelse_har_kalla PASSED [100%]
============================== 4 passed in 0.18s ===============================
```

Hela AZF-listan + alla tester som laser `startklart/data/kommuner`
(`grep -l 'data/kommuner\|las_profil' tests/`):

```
$ bash scripts/k.sh bash -c 'python3 -m pytest tests/test_skillnadsprofiler_635.py tests/test_grundprofil_620.py tests/test_kommunprofil_571.py tests/test_kommunprofil_2321_615.py tests/test_kommunprofil_2380_595.py tests/test_kommunprofil_2580_596.py tests/test_kommunprofil_572.py tests/test_plan_skala_602b.py tests/test_kundguide_j2.py tests/test_skydd_632.py tests/test_kh_kundflode_522.py tests/test_pilotklart.py 2>&1 | tail -3'
================= 162 passed, 8 skipped, 6 warnings in 25.31s ==================
```

`tests/test_kommunprofil_2186.py` finns ej.

Avvikelse: forsta korningen av `test_plan_skala_602b.py::test_0160_lahall_oforandrad_a4_1_100` foll pa `skalor is None` (raw-las av kommunfilen ser inte grundens 'skalor' nar patchen saknar fältet). Fix: 0160.plan-patchen har `skalor: [100]`. Korning efter fix OK.

Status: OK

## AZG - avslut

Tva commits + push:

```
$ bash scripts/k.sh git log --oneline -3
ab830d8 635 AZE: flytta fore.json till tests/fixtures/skillnadsprofiler_fore_635.json
3d404c8 635 AZE: falt-merge per id i profil.py + slimmade kommunfiler
1e23d79 635 AZC: datadrivet test for skillnadsprofiler
$ bash scripts/k.sh git push
To https://github.com/MaxWallin/StartKlart.git
   1e23d79..ab830d8  main -> main
```

Status: OK

## Forslag

- 2380 (41 rader) och 2580 (40 rader) kan trimmas ytterligare om man
  kortar `kundguide_noter`. Ej gjort - kundens innehall kvar oforandrat.
- `profil.py` har nu tva merge-vagar: `slaihop()` for bakatkompat och
  `_merge_avvikelser()` for las_profil. Overvag att inforliva slaihop i
  nasta session nar `test_slaihop_bevarar_kommunens_falt` kan uppdateras.
- Sparrtest som bevisar att grundens falt-skalor forlorar nar
  kommun-patchen saknar `skalor` skulle fanga 602b-regressionen i
  framtida slimningar.

## HEAD

```
$ bash scripts/k.sh git rev-parse HEAD
ab830d89e213576516dfa9e8dcbf7e79c2a42a5b
$ bash scripts/k.sh git rev-parse origin/main
ab830d89e213576516dfa9e8dcbf7e79c2a42a5b
$ bash scripts/k.sh git branch --show-current
main
```

VPS ej kontrollerad.

SAMLAT
