# Granskning session 267

Bas: b9a34e3
Logg: /Users/max/StartKlart/logs/k.log

## GIT
HEAD: f3f344453c25508d88bf4b5eaa6d10b1292054a3

Commits sedan b9a34e3:
```
f3f3444 feat(session267): val av byggnad som rutor med symbol och byggnadsarea i rivning + eldstad (punkt 9)
```

Diff --stat b9a34e3..HEAD:
```
 STATUS.md            | 15 +++++-----
 docs/status_arkiv.md | 11 +++++++
 static/css/main.css  | 17 ++++++++++-
 static/index.html    | 29 ++++++++++---------
 static/js/byggval.js | 81 ++++++++++++++++++++++++++++++++++++++++++++++++++++
 static/js/eldstad.js | 16 +++++++++--
 static/js/map.js     |  1 +
 static/js/rivning.js | 51 ++++++++++++++++++++++++++++++++-
 8 files changed, 196 insertions(+), 25 deletions(-)
```

## NYA OCH BORTTAGNA FILER
```
A	static/js/byggval.js
```

## FALLNA KOMMANDON
- 2026-10-24T19:58:49Z  exit=120
  cmd: python3 -c $'\nimport requests\nr=requests.post(\'http://localhost:8000/fastighet/search\',json={\'kommun_kod\':\'0162\',\'trakt\':\'MENJA\',\'block\':\'6\',\'enhet\':\'\'}, timeout=10)\nprint(r.status_code)\nimport json\nd=r.json()\nfor i,b in enumerate(d.get(\'byggnader\',[])):\n    print(i, b.get
  sista:     )
- 2026-10-24T19:59:16Z  exit=1
  cmd: python3 -c $'\nimport geopandas as gpd\nimport os\n# Try to find 0162 fastighet file\nfor d in os.listdir(\'data\'):\n  if d.startswith(\'fi_0162\'):\n    for f in os.listdir(os.path.join(\'data\',d)):\n      print(d, f)\n      p=os.path.join(\'data\',d,f)\n      if f.endswith(\'.gpkg\'):\n        g
  sista: ['objektidentitet', 'senastandrad', 'granspunktsomrade', 'granspunktsnummer', 'riksrosebeteckning', 'objekttyp', 'markeringstyp', 'etikett', 'markeringslage', 'kvalitetsforbattrad', 'lagesosakerhetplan', 'matmetodplan', 'flyghojd', 'skaladigitaliseringsunderlag', 'inpassad', 'ursprungskoordinatsystem', 'geometry']
- 2026-10-24T20:42:49Z  exit=1
  cmd: python3 -m pytest tests/test_frontend_sektioner.py::test_cache_busting_js_har_version -q
  sista: 1 failed in 0.15s
- 2026-10-24T21:20:01Z  exit=1
  cmd: lsof -nP -iTCP:8000 -sTCP:LISTEN
  sista: 

Totalt per kommando (korningar/fallna):
- 1 korningar, 1 fallna: python3 -c $'\nimport requests\nr=requests.post(\'http://localhost:8000/fastighet/search\',json={\'kommun_kod\':\'0162\',\'trakt\':\'MENJA\',\'block\':\'6\',\'enhet\':\'\'}, timeout=10)\nprint(r.status_code)\nimport json\nd=r.json()\nfor i,b in enumerate(d.get(\'byggnader\',[])):\n    print(i, b.get
- 1 korningar, 1 fallna: python3 -c $'\nimport geopandas as gpd\nimport os\n# Try to find 0162 fastighet file\nfor d in os.listdir(\'data\'):\n  if d.startswith(\'fi_0162\'):\n    for f in os.listdir(os.path.join(\'data\',d)):\n      print(d, f)\n      p=os.path.join(\'data\',d,f)\n      if f.endswith(\'.gpkg\'):\n        g
- 1 korningar, 1 fallna: python3 -m pytest tests/test_frontend_sektioner.py::test_cache_busting_js_har_version -q
- 1 korningar, 1 fallna: lsof -nP -iTCP:8000 -sTCP:LISTEN

## PRODUKTIONSKOMMANDON
(inga)

## PYTEST
- 2026-10-24T20:42:44Z  1 failed, 2623 passed, 5 skipped, 59 warnings in 1783.41s (0:29:43)
- 2026-10-24T20:42:49Z  1 failed in 0.15s
- 2026-10-24T20:43:14Z  36 passed in 0.14s
- 2026-10-24T21:17:18Z  2624 passed, 5 skipped, 59 warnings in 1809.59s (0:30:09)
- 2026-10-24T21:19:47Z  5 passed in 0.13s

## SKIPPADE
- 2026-10-24T20:42:44Z  5 skipped (hel svit)
- 2026-10-24T20:42:49Z  0 skipped
- 2026-10-24T20:43:14Z  0 skipped
- 2026-10-24T21:17:18Z  5 skipped (hel svit)
- 2026-10-24T21:19:47Z  0 skipped
FLER AN 1 SKIPPAD

## TESTER SOM ERSATTER NAGOT
(inga)

## KORMAPPAR
(inga)
