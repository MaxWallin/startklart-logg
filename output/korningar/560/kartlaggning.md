# Kartlaggning 560 — OUTPUT_DIR och pool-timeout

## 1. OUTPUT_DIR i dag

### Kalla
- `startklart/config/__init__.py:26`
  ```
  _SRC = os.path.dirname(os.path.abspath(__file__))  # rad 24
  OUTPUT_DIR = os.environ.get('STARTKLART_OUTPUT_DIR') or os.path.join(_SRC, '..', 'output')
  ```
  - Lokalt utan env: `startklart/config/../output` = `startklart/output/`.
  - Container (Dockerfile `WORKDIR /app`): `/app/startklart/output/`.
  - Env `STARTKLART_OUTPUT_DIR` (om satt) tar over. Produktionen kor pa VPS utan env — behaller `/app/startklart/output`.

### Skrivningar till OUTPUT_DIR (startklart/)
Samtliga anvander konstanten `OUTPUT_DIR` fran `startklart/deps.py:3` (som re-exporterar fran `config`).

- `startklart/deps.py:14` — `os.makedirs(OUTPUT_DIR, exist_ok=True)` vid import.
- `startklart/server.py:93` — `StaticFiles(directory=OUTPUT_DIR)` monteras pa `/files`.
- `startklart/routes/fastighet.py:148` — ortofoto-cache under OUTPUT_DIR.
- `startklart/routes/eldstad.py:914, 1191, 1340, 1417, 1423, 1425` — eldstads-run_dir och relpath.
- `startklart/routes/rivning.py:79, 97, 136, 148, 160, 169, 182, 190, 269, 315, 316` — rivnings-run_dir.
- `startklart/routes/attefall.py:95, 164, 169, 199, 235` — attefall-run_dir.
- `startklart/routes/solceller.py:83, 129, 130` — solceller-run_dir.
- `startklart/routes/slutbesked.py:65, 147` — slutbesked under OUTPUT_DIR.
- `startklart/routes/mejl.py:23 (import), 342, 451, 649` — `_kund_lank_dir() = OUTPUT_DIR/kund_lankar`, relpath, `_hittа_run_dir` walkar OUTPUT_DIR.

Alla hamnar lokalt under `startklart/output/`, i containern under `/app/startklart/output/`.

### Skrivningar till repo-rotens `output/` (den andra mappen)
- `startklart/mejl/utskick.py:82-86` (fallback nar `MEJL_MOCK_DIR` saknas):
  ```
  base = os.path.join(
      os.path.dirname(os.path.abspath(__file__)), '..', '..',
      'output', 'mock_mejl',
  )
  ```
  - Lokalt: `startklart/mejl/../../output/mock_mejl` = **`output/mock_mejl/`** (repo-rot).
  - Container: `/app/output/mock_mejl/`.
  - Detta ar den enda hardkodade `'output'`-strangen utanfor `config/`.

### Scripts (utanfor startklart/, rors ej i AIZ)
- `scripts/gallra_output.py:16` — hardkodad `Path(__file__).parent.parent / 'output'`.
- `scripts/gallra_lokalt.py:17` — `os.path.join(_SRC, '..', 'output')`.
- `scripts/e2e_93e.py:18`, `e2e_93f.py:21`, `e2e_93g.py:22`, `e2e_95.py:22`, `e2e_95_curl.py:16`, `e2e_95c.py:21`, `e2e_97.py:17`, `e2e_97_curl.py:21` — alla hardkodar `scripts/../output`.
- `scripts/mejl_demo_541.py:23-25, 53-55` — satter MEJL_MOCK_DIR explicit och monkey-patchar `mejl_mod._OUTPUT_DIR` + `_KUND_LANK_DIR` (skriptet kors aldrig i sessionen).
- `tests/conftest.py:14-16` — satter `STARTKLART_OUTPUT_DIR=<tmp>` for alla pytest-korningar.
- `tests/test_amne_548.py:22` och `tests/test_mejl_kund_542.py:458` har forvantningen `_ROOT/output/mock_mejl` — den galler den gamla hardkodade mappen.

### Lokala filer som nu ligger "fel" efter AIZ
AIZ gor att mock-mejl-fallbacken anvander `config.OUTPUT_DIR` i stallet for den hardkodade sokvagen. Befintliga filer flyttas inte. Foljande ligger i repo-rotens `output/` och hor hadanefter till `startklart/output/`:

- `output/mock_mejl/` — 53 `.eml`-filer (kund_* och kopia_*).
- `output/kund_lankar/` — finns inte lokalt (ingen reservlank skapad).

Overriga mappar i `output/` (e2e_*, exempel_*, kartlaggning_*, korningar/, spec/, rivning_*, ko/, granskning*, mockups, etc.) har inget med mock-mejl eller kund_lankar att gora och lamnas orord.

## 2. DB_POOL_TIMEOUT i dag

- `startklart/db.py:16` — `_POOL_TIMEOUT = 8.0` (hardkodad).
- `startklart/db.py:17` — `_POOL_RETRY_WAIT = 1.5`.
- `startklart/db.py:46` — satts in i `ConnectionPool(..., timeout=_POOL_TIMEOUT, ...)`.
- `startklart/db.py:71` — `_pool_connection(timeout=None)` anvander `_POOL_TIMEOUT` nar ingen explicit timeout ges.
- `startklart/db.py:74-80` — vid `PoolTimeout` utan explicit timeout: sov `_POOL_RETRY_WAIT` och forsok igen.

Ingen miljovariabel las. Session 550 noterade kallstart ~40 s mot Neon, 8 s + en retry ar for kort.
