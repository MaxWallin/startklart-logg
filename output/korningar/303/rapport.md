# AVSLUTSRAPPORT Session 303
Rapportrad: XR, XS, XT

## XR — baslinje och matning

Status: OK. Nyckelord: BASLINJE.

Krav + baslinje:
```
output/ko/302/KLAR  (fanns)
HEAD    939882d4cf117a96b8701966ae14aedabc5dff74
origin  939882d4cf117a96b8701966ae14aedabc5dff74
BASLINJE anvander HEAD 939882d4cf117a96b8701966ae14aedabc5dff74
BASLINJE OK
```

Delade resurser som sviten anvander (grep-kartlagd):
```
lokal server port 8000 (scripts/server.sh)  - 52 testfiler laser http://localhost:8000 och _SKIP om nere
module-scope-fixtures med egna uvicorn.Server pa fasta portar:
  tests/test_pilotkod_285.py                        port=8766
  tests/test_pilotkod_ratt_286.py                   port=8767
  tests/test_rivning_varning_pilotruta_292.py       port=8792
  tests/test_rivning_lista_293.py                   port=8793
  tests/test_pilotruta_bara_startsidan_300.py       port=8795
tests/test_server_sh.py                             port=8765 (startar+stoppar sin egen server)
tests/conftest.py _PYTEST_OUTPUT_DIR = tempfile.mkdtemp(prefix='pytest_output_')  (per-process)
tests/conftest.py _blockera_neon_skrivningar (autouse)                            (per-process via monkeypatch)
startklart/data/, logs/, Neon-vakten, Playwright anvands via per-process-fixtures
```

Seriell svit (default-miljo, nohup + disown + sleep 500 x 6 + tail, bash scripts/k.sh):
```
2778 passed, 5 skipped, 57 warnings in 2471.18s (0:41:11)
```

## XS — parallellisering

Status: OK. Nyckelord: xdist.

Installation av pytest-xdist (foll tva ganger pa externally-managed-environment, raknas som fallna; se Fallna kommandon):
```
pip3 install --break-system-packages --user pytest-xdist
Successfully installed execnet-2.1.2 pytest-xdist-3.8.0
```
`pytest-xdist` ligger i `/Users/max/Library/Python/3.14/lib/python/site-packages/xdist/` (det importerbara paketnamnet ar `xdist`, inte `pytest_xdist` — darav de misslyckade `import pytest_xdist`-forsoken).

pytest ser plugin:
```
  -n, --numprocesses numprocesses
                        Shortcut for '--dist=load --tx=NUM*popen'.
  --dist=distmode       Set mode for distributing tests to exec environments.
```

requirements-dev.txt (ny, 1 rad):
```
pytest-xdist
```

requirements.txt oforandrat (Docker-bilden ororld).

Fixtures parallellsakra (tests/conftest.py, +15 rader):
```
def _port_for_worker(wid):
    if not wid or wid == 'master':
        return 8800
    try:
        n = int(''.join(c for c in wid if c.isdigit()))
    except Exception:
        n = 0
    return 8810 + n


@pytest.fixture
def ledig_port(worker_id):
    return _port_for_worker(worker_id)
```
Hjalparen anvands av ingen befintlig fixtur (inget test andras per spec); ar infrastruktur for framtida parallellsakra fixtures och verifieras av det nya testet i XT.
Ingen tagg `serial` behovdes: med `--dist=loadfile` haller xdist alla tester fran samma modul pa samma worker, sa module-scope-fixtures med fasta portar (8766, 8767, 8792, 8793, 8795) inte krockar inom en worker; portarna ar unika mellan filer sa olika workers kor olika filer utan portkrock. Ingen andring i befintliga tests.

Parallell svit `-n 4 --dist=loadfile` (bash scripts/k.sh bash scripts/svit.sh 303 + sleep 500 x 2 + sleep 300 + tail):
```
2779 passed, 5 skipped, 50 warnings in 725.55s (0:12:05)
```

Jamforelse serial vs parallell:
```
serial    2778 passed  5 skipped  0 failed  2471.18s
parallell 2779 passed  5 skipped  0 failed   725.55s   (nya tests/test_svit_parallell_303.py +1)
```
Lika gront: samma 5 skipped, 0 failures i bada; parallell passed = serial + 1 (nya testet). Tidsvinst: 41:11 -> 12:05 (3,4x snabbare).

Ny rad i docs/ref/ko.md sektionen "Vantan pa sviten":
```
bash scripts/svit.sh <NNN>
Hela sviten: python3 -m pytest tests/ -q -n 4 --dist=loadfile (via scripts/svit.sh <NNN>)
```
Ny rad i output/spec/252_specmall_regler_baslinje.md Regler-stycket (specmallen):
```
Hela sviten: python3 -m pytest tests/ -q -n 4 --dist=loadfile (via bash scripts/svit.sh <NNN>...)
```
scripts/svit.sh (nytt, 10 rader):
```
nohup python3 -m pytest tests/ -q -n 4 --dist=loadfile > "$LOGG" 2>&1 </dev/null &
disown
```

## XT — tester och avslut

Status: OK. Nyckelord: granska.

Nytt test tests/test_svit_parallell_303.py (1 test) — port-fixturen ger olika portar for olika worker_id:
```
def test_port_per_worker_id():
    assert len({_port_for_worker(x) for x in ('master','gw0','gw1','gw2','gw3')}) == 5
```
```
tests/test_svit_parallell_303.py .                                       [100%]
1 passed in 0.09s
```

STATUS.md: `## ⏳ Session 303` overst, `Senast uppdaterad: 2026-10-27 (session 303)`, session 300 flyttad till `docs/status_arkiv.md` overst. test_docs_storlek:
```
tests/test_docs_storlek.py .....  5 passed in 0.11s
STATUS.md 19598 byte  (grans 20000)
CLAUDE.md 29994 byte  (grans 30000)
```

Commit + push (en commit med STATUS.md + kod enligt spec):
```
[main 3ad79b2] feat(session303): testsviten parallellt med pytest-xdist
 7 files changed, 66 insertions(+), 13 deletions(-)
To https://github.com/MaxWallin/StartKlart.git
   939882d..3ad79b2  main -> main
```

spegla_docs.py:
```
Speglat 36 filer till /Users/max/StartKlart/output/docs
```

Server stoppad, port 8000 fri:
```
bash scripts/server.sh status   -> stoppad
lsof -ti:8000                   -> (tomt, exit 1)
```

granska.py:
```
SKREV /Users/max/StartKlart/output/granskning/303.md
```

Granska skrev dessa fallna kommandon under `## FALLNA KOMMANDON` — redovisas har ordagrant:
```
2026-10-27T21:52:13Z exit=1  cat pytest.ini pyproject.toml setup.cfg          (setup.cfg fanns inte; vantad)
2026-10-27T21:52:16Z exit=1  python3 -c "import pytest_xdist; ..."            (fore install; vantad)
2026-10-27T22:35:37Z exit=1  pip3 install pytest-xdist                        (PEP 668 externally-managed; vantad)
2026-10-27T22:35:42Z exit=1  pip3 install --user pytest-xdist                 (PEP 668 externally-managed; vantad)
2026-10-27T22:35:50Z exit=1  python3 -c "import pytest_xdist; ..."            (paketet heter xdist, inte pytest_xdist)
2026-10-27T22:35:57Z exit=1  ls /Users/max/Library/.../pytest_xdist           (bara dist-info-mappen fanns; inte paketet)
2026-10-27T22:36:05Z exit=1  bash -c "PYTHONPATH=... import pytest_xdist"     (samma anledning)
2026-10-27T22:37:04Z exit=1  ls requirements-dev.txt requirements_dev.txt     (fanns inte, vantat)
2026-10-27T22:51:34Z exit=1  ls output/spec/245... docs/ref/*mall*            (ingen mall i docs/ref, vantat)
2026-10-27T22:54:46Z exit=1  lsof -ti:8000                                    (tom utdata = port fri, vantat)
```
Inga produktionskommandon.

VPS: ej kontrollerad (ingen deploy, ingen ssh).

## Forslag

1. Kor sviten med `--dist=loadgroup` + markern `xdist_group` for tester som delar den lokala servern pa port 8000. Just nu kor 52 testfiler parallellt mot samma server; en nyare pytest-xdist-version eller en server-per-worker-fixtur kunde isolera dem — nytta: ytterligare snabbhet, risk: krav pa att varje worker startar egen uvicorn vilket drar RAM.
2. Lagg till `-n auto` i en env-variabel i CI eller ett alias i scripts/svit.sh — nytta: anpassar sig till antal karnor i olika miljoer, risk: `auto` kan kora fler worker an RAM racker till (16 Playwright-processer blir tungt).
3. Byt till `.venv/bin/python3` som default i `scripts/k.sh` (projekt-isolerad Python) — nytta: inga `--break-system-packages` igen; risk: krav pa att alla sessioner aktiverar venvet forst (byt till en wrapper som gor det automatiskt).

HEAD lokalt 3ad79b240739da5786deeed4ffe82dc65f371d9d / origin 3ad79b240739da5786deeed4ffe82dc65f371d9d / VPS ej kontrollerad.
