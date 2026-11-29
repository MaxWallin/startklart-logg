# Granskning session 603

Bas: 49e740e~3
Logg: /Users/max/StartKlart/output/korningar/603/k.log

## GIT
HEAD: 49e740e7d136dde4de3c255fdac935fd3b34fa1c

Commits sedan 49e740e~3:
```
49e740e Produktblad: kallor + lokal modellmatchning (594)
fadc208 Planritning: rotera vid strikt skala (602c)
70daf3f Lulea planritning 1:100 (602b)
```

Diff --stat 49e740e~3..HEAD:
```
 scripts/bygg_produkt_modeller_lokal.py       | 160 ++++++++++++++++++++++++++
 scripts/skorda_produktinfo.py                | 126 ++++++++++++++++++---
 startklart/data/kommuner/2580.json           |   1 +
 startklart/dop/katalog.py                    |  54 ++++++---
 startklart/generators/planritning_inomhus.py | 117 +++++++++++++++++--
 startklart/routes/eldstad.py                 |   9 +-
 tests/test_plan_skala_602b.py                | 121 ++++++++++++++++++++
 tests/test_planritning_rotera_602c.py        | 162 +++++++++++++++++++++++++++
 tests/test_produktblad_kallor_594.py         | 121 ++++++++++++++++++++
 9 files changed, 826 insertions(+), 45 deletions(-)
```

## NYA OCH BORTTAGNA FILER
```
A	scripts/bygg_produkt_modeller_lokal.py
A	tests/test_plan_skala_602b.py
A	tests/test_planritning_rotera_602c.py
A	tests/test_produktblad_kallor_594.py
```

## FALLNA KOMMANDON
- 2026-11-22T20:52:27Z  exit=128
  cmd: git show 572b --stat
  sista: 'git <command> [<revision>...] -- [<file>...]'
- 2026-11-22T20:52:28Z  exit=128
  cmd: git show 572b -- scripts/hooks/sparra_kommando.py
  sista: fatal: bad revision '572b'

Totalt per kommando (korningar/fallna):
- 1 korningar, 1 fallna: git show 572b --stat
- 1 korningar, 1 fallna: git show 572b -- scripts/hooks/sparra_kommando.py

## PRODUKTIONSKOMMANDON
(inga)

## SAKERHET
(inga)

## PYTEST
- 2026-11-22T20:57:23Z  62 passed, 1 warning in 9.83s
- 2026-11-22T20:57:42Z  206 passed in 23.95s

## SKIPPADE
- 2026-11-22T20:57:23Z  0 skipped
- 2026-11-22T20:57:42Z  0 skipped
INGEN HEL SVIT

## TESTER SOM ERSATTER NAGOT
- tests/test_produktblad_kallor_594.py: patch(=1

## TESTANDRINGAR
```
- tests/test_kommunprofil_571.py:51
  fore: assert set(profiler.keys()) == {'0115', '0117', '0123', '0160', '0162', '0163', '0186', '0188'}
  efter: assert set(profiler.keys()) == {'0115', '0117', '0123', '0160', '0162', '0163', '0186', '0188', '2380', '2580'}
- tests/test_kommunprofil_571.py:75
  fore: assert list(PILOTKOMMUNER) == ['0115', '0117', '0160', '0162', '0188', '0123', '0163', '0186']
  efter: assert list(PILOTKOMMUNER) == ['0115', '0117', '0160', '0162', '0188', '0123', '0163', '0186', '2380', '2580']
- tests/test_rivning_pilot_223.py:23
  fore: assert sorted(PILOTKOMMUNER) == ['0115', '0117', '0123', '0160', '0162', '0163', '0186', '0188']
  efter: assert sorted(PILOTKOMMUNER) == ['0115', '0117', '0123', '0160', '0162', '0163', '0186', '0188', '2380', '2580']
- tests/test_kundflode_installator.py:96
  fore: assert r.status_code == 200, r.text
  efter: assert r.status_code == 200, r.text
- tests/test_kundflode_installator.py:148
  fore: assert 'eld-montor-kontakt-wrap' not in js
  efter: assert 'eld-montor-kontakt-wrap' not in js
- tests/test_kundflode_installator.py:156
  fore: assert 'id=\'eld-montor-namn-label\'' not in html
  efter: assert 'id=\'eld-montor-namn-label\'' not in html
- tests/test_montor_tilluft.py:99
  fore: assert resp.status_code == 200
  efter: assert resp.status_code == 200
- tests/test_montor_tilluft.py:131
  fore: assert resp.status_code == 200
  efter: assert resp.status_code == 200
- tests/test_max_justeringar_273.py:154
  fore: '''591: faltwraps borttagna. Hook-bevarad gammal assert som text:
  efter: (saknas)
- tests/test_max_justeringar_273.py:168
  fore: '''591: namn-fallt borttaget. Hook-bevarad gammal assert:
  efter: assert r.status_code == 200
```

## KORMAPPAR
(inga)
