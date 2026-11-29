# Granskning session 396

Bas: e7bb0c36fa82742f8ab7062c6158822dad824f46
Logg: /Users/max/StartKlart/logs/k.log

## GIT
HEAD: 96eda7f947d888564e9332dd34956c96904f329a

Commits sedan e7bb0c36fa82742f8ab7062c6158822dad824f46:
```
96eda7f docs: uppdatera CLAUDE.md och STATUS.md
```

Diff --stat e7bb0c36fa82742f8ab7062c6158822dad824f46..HEAD:
```
 STATUS.md                        |  21 ++--
 docs/status_arkiv.md             |   8 ++
 scripts/e2e_prod.py              |   4 +-
 static/index.html                |  22 ++--
 static/js/eldstad.js             |   4 +-
 static/js/ui.js                  |   2 +-
 tests/test_frontend_klick.py     |   4 +-
 tests/test_fyra_andringar_396.py | 220 +++++++++++++++++++++++++++++++++++++++
 8 files changed, 258 insertions(+), 27 deletions(-)
```

## NYA OCH BORTTAGNA FILER
```
A	tests/test_fyra_andringar_396.py
```

## FALLNA KOMMANDON
- 2026-11-04T17:47:12Z  exit=1
  cmd: ls data/byggr/
  sista: ls: data/byggr/: No such file or directory
- 2026-11-04T17:47:13Z  exit=1
  cmd: ls data/byggr/0160\*
  sista: ls: data/byggr/0160*: No such file or directory
- 2026-11-04T17:47:22Z  exit=1
  cmd: ls output/e2e_396/
  sista: ls: output/e2e_396/: No such file or directory
- 2026-11-04T17:48:00Z  exit=1
  cmd: python3 output/e2e_396/generera_sovrum.py
  sista: {"detail":"tillverkare och modell kravs nar produkt_id saknas"}
- 2026-11-04T17:48:07Z  exit=1
  cmd: python3 output/e2e_396/generera_sovrum.py
  sista: {"detail":"DoP eldstad kravs nar produkt_id saknas eller DoP saknas i registret"}
- 2026-11-04T17:48:12Z  exit=2
  cmd: grep -rn produkt_id\\\|verifierad startklart/data/produktregister.py startklart/routes/produkter.py
  sista: startklart/routes/produkter.py:173:        " WHERE varumarke = %s AND typ = 'skorsten' AND status = 'verifierad'"
- 2026-11-04T17:48:14Z  exit=1
  cmd: python3 -c import urllib.request\,json\; r=urllib.request.urlopen\(\'http://localhost:8000/api/produkter\?typ=braskamin\&verifierad=true\'\,timeout=3\)\; d=json.loads\(r.read\(\)\)\; print\(len\(d.get\(\'resultat\'\,\[\]\)\)\)\; print\(json.dumps\(d.get\(\'resultat\'\,\[\]\)\[:1\]\,indent=2\)\)
  sista: urllib.error.HTTPError: HTTP Error 404: Not Found
- 2026-11-04T17:48:20Z  exit=1
  cmd: python3 -c import urllib.request\,json\; r=urllib.request.urlopen\(\'http://localhost:8000/api/eldstad/varumarken\'\,timeout=3\)\; print\(r.read\(\)\[:500\]\)
  sista: urllib.error.HTTPError: HTTP Error 404: Not Found
- 2026-11-04T17:48:39Z  exit=1
  cmd: python3 output/e2e_396/generera_sovrum.py
  sista: {"detail":"rokror_diameter_mm saknas i registret och i formularet"}
- 2026-11-04T17:48:46Z  exit=1
  cmd: python3 output/e2e_396/generera_sovrum.py
  sista: {"detail":"Okand atgard: nyinstallation"}
- 2026-11-04T17:49:18Z  exit=1
  cmd: python3 output/e2e_396/generera_sovrum.py
  sista: zip url saknas: {"run_id": "eldstad_taby_lahall_12_9_de7ba7a0", "files": ["eldstad_taby_lahall_12_9_de7ba7a0/situationsplan.pdf", "eldstad_taby_lahall_12_9_de7ba7a0/kontrollplan_eldstad.pdf", "eldstad_taby_lahall_12_9_de7ba7a0/planritning_inomhus.pdf", "eldstad_taby_lahall_12_9_de7ba7a0/prestandadeklaration_eldstad.pdf"], "zip": "eldstad_taby_lahall_12_9_de7ba7a0/taby_lahall_12_9_eldstad.zip", "zip_bytes": 604772, "zip_count": 5, "warnings": ["Byggnadstyp saknas \u2014 obligatoriskt i e-tj\u00e4nsten", "Fasadritning saknas \u2014 fasadritning som redovisar skorstenen"], "saknade": [{"nyckel": "fasad", "etikett": "Fasadritning", "niva": "kravs", "text": "Fasadritning saknas \u2014 fasadritning som redovisar skorstenen"}], "etjanst": {"falt": [{"etikett": "Vad vill du g\u00f6ra?", "varde": "Installation av eldstad eller r\u00f6kkanal", "falt_id": "TAB-BYGG-PBL_409_field"}, {"etikett": "M\u00e4rke och modell p\u00e5 eldstaden eller r\u00f6kkanalen", "varde": "Contura 110", "falt_id": "TAB-BYGG-PBL_482_fi
- 2026-11-04T17:51:47Z  exit=1
  cmd: python3 output/e2e_396/bilder.py
  sista:   - navigating to "http://localhost:8000/", waiting until "networkidle"
- 2026-11-04T17:52:38Z  exit=1
  cmd: python3 output/e2e_396/bilder.py
  sista:   - navigating to "http://localhost:8000/", waiting until "load"
- 2026-11-04T17:53:46Z  exit=1
  cmd: python3 output/e2e_396/bilder.py
  sista:   - navigating to "http://localhost:8000/", waiting until "domcontentloaded"
- 2026-11-04T17:54:42Z  exit=1
  cmd: python3 -c $'\nfrom playwright.sync_api import sync_playwright\nwith sync_playwright() as pw:\n  br = pw.chromium.launch(channel=\'chrome\', headless=True)\n  ctx = br.new_context()\n  p = ctx.new_page()\n  p.set_default_navigation_timeout(60000)\n  print(\'go\')\n  p.goto(\'http://localhost:8000/\'
  sista: committed
- 2026-11-04T17:55:34Z  exit=1
  cmd: python3 -c $'\nfrom playwright.sync_api import sync_playwright\nwith sync_playwright() as pw:\n  br = pw.chromium.launch(channel=\'chrome\', headless=True)\n  ctx = br.new_context()\n  p = ctx.new_page()\n  print(\'go\')\n  p.goto(\'http://localhost:8000/\', wait_until=\'commit\', timeout=10000)\n  
  sista: committed
- 2026-11-04T17:59:43Z  exit=1
  cmd: lsof -i :8000
  sista: 
- 2026-11-04T18:03:22Z  exit=1
  cmd: lsof -i :8000
  sista: 

Totalt per kommando (korningar/fallna):
- 6 korningar, 5 fallna: python3 output/e2e_396/generera_sovrum.py
- 5 korningar, 3 fallna: python3 output/e2e_396/bilder.py
- 2 korningar, 2 fallna: lsof -i :8000
- 1 korningar, 1 fallna: ls data/byggr/
- 1 korningar, 1 fallna: ls data/byggr/0160\*
- 1 korningar, 1 fallna: ls output/e2e_396/
- 1 korningar, 1 fallna: grep -rn produkt_id\\\|verifierad startklart/data/produktregister.py startklart/routes/produkter.py
- 1 korningar, 1 fallna: python3 -c import urllib.request\,json\; r=urllib.request.urlopen\(\'http://localhost:8000/api/produkter\?typ=braskamin\&verifierad=true\'\,timeout=3\)\; d=json.loads\(r.read\(\)\)\; print\(len\(d.get\(\'resultat\'\,\[\]\)\)\)\; print\(json.dumps\(d.get\(\'resultat\'\,\[\]\)\[:1\]\,indent=2\)\)
- 1 korningar, 1 fallna: python3 -c import urllib.request\,json\; r=urllib.request.urlopen\(\'http://localhost:8000/api/eldstad/varumarken\'\,timeout=3\)\; print\(r.read\(\)\[:500\]\)
- 1 korningar, 1 fallna: python3 -c $'\nfrom playwright.sync_api import sync_playwright\nwith sync_playwright() as pw:\n  br = pw.chromium.launch(channel=\'chrome\', headless=True)\n  ctx = br.new_context()\n  p = ctx.new_page()\n  p.set_default_navigation_timeout(60000)\n  print(\'go\')\n  p.goto(\'http://localhost:8000/\'
- 1 korningar, 1 fallna: python3 -c $'\nfrom playwright.sync_api import sync_playwright\nwith sync_playwright() as pw:\n  br = pw.chromium.launch(channel=\'chrome\', headless=True)\n  ctx = br.new_context()\n  p = ctx.new_page()\n  print(\'go\')\n  p.goto(\'http://localhost:8000/\', wait_until=\'commit\', timeout=10000)\n  

## PRODUKTIONSKOMMANDON
(inga)

## PYTEST
- 2026-11-04T17:46:17Z  99 passed in 294.05s (0:04:54)
- 2026-11-04T17:47:07Z  99 passed in 294.05s (0:04:54)
- 2026-11-04T18:02:47Z  5 passed in 0.12s

## SKIPPADE
- 2026-11-04T17:46:17Z  0 skipped
- 2026-11-04T17:47:07Z  0 skipped
- 2026-11-04T18:02:47Z  0 skipped
INGEN HEL SVIT

## TESTER SOM ERSATTER NAGOT
- tests/test_fyra_andringar_396.py: .fulfill(=1

## KORMAPPAR

### output/e2e_396

#### output/e2e_396
```
        2335  bilder.py
        2971  generera_sovrum.py
      604771  paket.zip
       23740  planritning.pdf
         213  planritning_text.txt
      175052  startsida_1440.png
      234169  startsida_390.png
      284762  steg2_rokkanal_1440.png
      382285  steg2_rokkanal_390.png
      165326  steg3_rumsval_1440.png
      212938  steg3_rumsval_390.png
```
