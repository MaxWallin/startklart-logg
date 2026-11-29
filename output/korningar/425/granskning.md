# Granskning session 425

Bas: 6a1034c643e8958775efe53185bc082b4e5b72bd
Logg: /Users/max/StartKlart/logs/arkiv/k_20261106T153045Z.log, /Users/max/StartKlart/logs/k.log

## GIT
HEAD: 2e279321d2274bf123d7be3b6b36d768fc14921a

Commits sedan 6a1034c643e8958775efe53185bc082b4e5b72bd:
```
2e27932 425: kontrollplan rad 8 kontrollant blir Skorstensfejartekniker; bbox-test; riktigt flode for fasadsteg-bilder
```

Diff --stat 6a1034c643e8958775efe53185bc082b4e5b72bd..HEAD:
```
 STATUS.md                             |  18 +-
 data/regler/kontrollplan_eldstad.json |   2 +-
 tests/test_rattning_425.py            | 342 ++++++++++++++++++++++++++++++++++
 3 files changed, 354 insertions(+), 8 deletions(-)
```

## NYA OCH BORTTAGNA FILER
```
A	tests/test_rattning_425.py
```

## FALLNA KOMMANDON
- 2026-11-06T15:34:25Z  exit=1
  cmd: python3 -c $'\nfrom startklart.generators.kontrollplan_eldstad import generate_kontrollplan_eldstad\ngenerate_kontrollplan_eldstad(\n    trakt=\'LAHALL\', block=\'12\', enhet=\'9\',\n    beteckning=\'Taby Lahaell 12:9\',\n    rokkanal_typ=\'befintlig\',\n    output_path=\'output/e2e_425/kontrollplan
  sista: FileNotFoundError: [Errno 2] No such file or directory: 'output/e2e_425/kontrollplan_befintlig.pdf'
- 2026-11-06T15:38:23Z  exit=1
  cmd: python3 -m pytest tests/test_rattning_425.py::test_kontrollplan_bbox_inom_kolumngrans tests/test_rattning_425.py::test_kontrollplan_nya_raden_kontrollant_skorstensfejartekniker -q
  sista: <sys>:0: DeprecationWarning: builtin type swigvarlink has no __module__ attribute
- 2026-11-06T15:38:59Z  exit=1
  cmd: python3 -m pytest tests/test_rattning_425.py::test_steg_4_aktivt_via_riktigt_flode -q
  sista: <sys>:0: DeprecationWarning: builtin type swigvarlink has no __module__ attribute
- 2026-11-06T15:43:12Z  exit=1
  cmd: python3 -m pytest tests/test_rattning_425.py::test_steg_4_aktivt_via_riktigt_flode -q
  sista: <sys>:0: DeprecationWarning: builtin type swigvarlink has no __module__ attribute
- 2026-11-06T15:44:42Z  exit=1
  cmd: python3 -m pytest tests/test_rattning_425.py::test_steg_4_aktivt_via_riktigt_flode -q
  sista: <sys>:0: DeprecationWarning: builtin type swigvarlink has no __module__ attribute
- 2026-11-06T15:45:05Z  exit=1
  cmd: python3 -m pytest tests/test_rattning_425.py::test_steg_4_aktivt_via_riktigt_flode
  sista: <sys>:0: DeprecationWarning: builtin type swigvarlink has no __module__ attribute

Totalt per kommando (korningar/fallna):
- 3 korningar, 3 fallna: python3 -m pytest tests/test_rattning_425.py::test_steg_4_aktivt_via_riktigt_flode -q
- 1 korningar, 1 fallna: python3 -c $'\nfrom startklart.generators.kontrollplan_eldstad import generate_kontrollplan_eldstad\ngenerate_kontrollplan_eldstad(\n    trakt=\'LAHALL\', block=\'12\', enhet=\'9\',\n    beteckning=\'Taby Lahaell 12:9\',\n    rokkanal_typ=\'befintlig\',\n    output_path=\'output/e2e_425/kontrollplan
- 2 korningar, 1 fallna: python3 -m pytest tests/test_rattning_425.py::test_kontrollplan_bbox_inom_kolumngrans tests/test_rattning_425.py::test_kontrollplan_nya_raden_kontrollant_skorstensfejartekniker -q
- 1 korningar, 1 fallna: python3 -m pytest tests/test_rattning_425.py::test_steg_4_aktivt_via_riktigt_flode

## PRODUKTIONSKOMMANDON
(inga)

## SAKERHET
(inga)

## PYTEST
- 2026-11-06T15:32:48Z  14 passed, 6 warnings in 81.65s (0:01:21)
- 2026-11-06T15:38:23Z  1 failed, 2 passed, 5 warnings in 1.40s
- 2026-11-06T15:38:48Z  3 passed, 5 warnings in 1.13s
- 2026-11-06T15:38:59Z  1 failed, 5 warnings in 46.39s
- 2026-11-06T15:43:12Z  1 failed, 5 warnings in 32.16s
- 2026-11-06T15:44:42Z  1 failed, 5 warnings in 18.64s
- 2026-11-06T15:45:40Z  7 passed, 5 warnings in 73.21s (0:01:13)
- 2026-11-06T15:52:27Z  62 passed, 6 warnings in 154.36s (0:02:34)
- 2026-11-06T15:59:42Z  5 passed in 0.11s

## SKIPPADE
- 2026-11-06T15:32:48Z  0 skipped
- 2026-11-06T15:38:23Z  0 skipped
- 2026-11-06T15:38:48Z  0 skipped
- 2026-11-06T15:38:59Z  0 skipped
- 2026-11-06T15:43:12Z  0 skipped
- 2026-11-06T15:44:42Z  0 skipped
- 2026-11-06T15:45:40Z  0 skipped
- 2026-11-06T15:52:27Z  0 skipped
- 2026-11-06T15:59:42Z  0 skipped
INGEN HEL SVIT

## TESTER SOM ERSATTER NAGOT
- tests/test_rattning_425.py: .fulfill(=5

## KORMAPPAR

### output/e2e_425

#### output/e2e_425
```
        7169  bild_befintlig.py
      157465  fasadsteget_dator_befintlig_0_5.png
      144126  fasadsteget_dator_befintlig_1_5.png
      143497  fasadsteget_dator_befintlig_utan_varde.png
      128668  fasadsteget_iphone_befintlig_0_5.png
      118633  fasadsteget_iphone_befintlig_1_5.png
      117987  fasadsteget_iphone_befintlig_utan_varde.png
        4963  kontrollplan_befintlig.pdf
      188639  kontrollplan_befintlig_150dpi.png
        4742  kontrollplan_invandig.pdf
```
