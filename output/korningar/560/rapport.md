# Session 560 — Rapport

En utdatamapp (OUTPUT_DIR) + DB_POOL_TIMEOUT 30 s. Ingen deploy.
Nyckelord: kartlaggning.md, config.OUTPUT_DIR, DB_POOL_TIMEOUT, rapport.md.

Specfil: `output/spec/560_output_dir_pool_timeout.md` (`wc -c`):
```
    2400 /Users/max/StartKlart/output/spec/560_output_dir_pool_timeout.md
```

Git status vid start:
```
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

Nyckelordskvittens: kartlaggning.md, config.OUTPUT_DIR, DB_POOL_TIMEOUT, rapport.md.

## AIY — kartlaggning
Status: OK.
`output/korningar/560/kartlaggning.md` skapad. Sammanfattning:

**OUTPUT_DIR i dag:** `startklart/config/__init__.py:26` ger
`_SRC = startklart/config`, `OUTPUT_DIR = STARTKLART_OUTPUT_DIR` eller
`startklart/output/`. I container (Dockerfile `WORKDIR /app`):
`/app/startklart/output/`.

Skrivningar till OUTPUT_DIR i `startklart/`: `deps.py:14` makedirs,
`server.py:93` StaticFiles `/files`, `routes/fastighet.py:148`, 12 platser i
`routes/rivning.py`, 5 i `routes/attefall.py`, 3 i `routes/solceller.py`,
2 i `routes/slutbesked.py`, 6 i `routes/eldstad.py`, 4 i `routes/mejl.py`
(inkl. `_kund_lank_dir() = OUTPUT_DIR/kund_lankar` pa rad 342 och
`_hittа_run_dir` pa rad 649).

Den hardkodade "andra mappen": `startklart/mejl/utskick.py:82-86` — fallback
nar `MEJL_MOCK_DIR` saknas bygger `startklart/mejl/../../output/mock_mejl`
= **repo-rotens `output/mock_mejl/`** (lokalt) resp. `/app/output/mock_mejl/`
(container). Enda hardkodade `'output'`-strangen utanfor `config/`.

Scripts (rors ej i AIZ): `scripts/gallra_output.py:16`,
`scripts/gallra_lokalt.py:17`, `scripts/e2e_*.py` (8 st) hardkodar alla
`<repo>/output`. `scripts/mejl_demo_541.py` monkey-patchar och sa.tter
`MEJL_MOCK_DIR` explicit.

**Pool-timeout i dag:** `startklart/db.py:16` `_POOL_TIMEOUT = 8.0`
(hardkodat), satts in i ConnectionPool pa rad 46 och `_pool_connection`
pa rad 71. Ingen miljovariabel.

Kodblock (grep som ritar "andra mappen"):
```
startklart/mejl/utskick.py:85:            'output', 'mock_mejl',
startklart/config/__init__.py:26:OUTPUT_DIR = os.environ.get('STARTKLART_OUTPUT_DIR') or os.path.join(_SRC, '..', 'output')
```

Nyckelord: kartlaggning.md.

## AIZ — en mapp
Status: OK.

Andring (fore/efter), `startklart/mejl/utskick.py`:

Fore (rad 75, 83-86):
```
    Katalog: MEJL_MOCK_DIR om satt, annars output/mock_mejl/. Returnerar ett
    ...
        base = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), '..', '..',
            'output', 'mock_mejl',
        )
```

Efter (rad 75-76, 81-83):
```
    Katalog: MEJL_MOCK_DIR om satt, annars config.OUTPUT_DIR/mock_mejl/.
    Returnerar ett svar i samma form som skicka_mejl_smtp. Testerna laser filen.
    ...
    from startklart.config import OUTPUT_DIR
    base = os.environ.get('MEJL_MOCK_DIR')
    if not base:
        base = os.path.join(OUTPUT_DIR, 'mock_mejl')
```

`kund_lankar`: `startklart/routes/mejl.py:342` `_kund_lank_dir() =
OUTPUT_DIR/kund_lankar` — redan en kalla (konstanten `OUTPUT_DIR` fran
`startklart.deps` -> `config`). Ingen andring.

`STARTKLART_OUTPUT_DIR`-env ar kvar som enda overstyrning
(`startklart/config/__init__.py:26`). Standardvardet
`startklart/../output` = `startklart/output/` orort.

Testandringar (fore/efter), forvantningar som pekade ut den gamla andra
mappen `output/` for mock-mejl:

`tests/test_amne_548.py:22`:
- Fore: `_MOCK_DIR = os.path.join(_ROOT, 'output', 'mock_mejl')`
- Efter: `_MOCK_DIR = os.path.join(_SERVER_OUT, 'mock_mejl')`

`tests/test_mejl_kund_542.py:458`:
- Fore: `mock_dir = os.path.join(_ROOT, 'output', 'mock_mejl')`
- Efter: `mock_dir = os.path.join(_ROOT, 'startklart', 'output', 'mock_mejl')`

Nytt test `tests/test_output_dir_560.py`: 4 fall (mock-mejl under
OUTPUT_DIR, MEJL_MOCK_DIR overskuggar, `_kund_lank_dir()` = OUTPUT_DIR/
kund_lankar, kallkodssparr: ingen hardkodad `"output"`/`'output'` i
`startklart/` utanfor `config/__init__.py`).

Befintliga filer som nu ligger "fel" (ej flyttade): `output/mock_mejl/` 53
`.eml`-filer. `output/kund_lankar/` finns inte lokalt.

Kodblock (testkorning):
```
tests/test_output_dir_560.py ....                                        [100%]
4 passed
```

Nyckelord: config.OUTPUT_DIR.

## AJA — DB_POOL_TIMEOUT
Status: OK.

Andring (fore/efter), `startklart/db.py`:

Fore (rad 16):
```
_POOL_TIMEOUT = 8.0
```

Efter (rad 16, 21-31):
```
_POOL_TIMEOUT_DEFAULT = 30.0
...
def _pool_timeout():
    rav = os.environ.get('DB_POOL_TIMEOUT')
    if rav is None or rav == '':
        return _POOL_TIMEOUT_DEFAULT
    try:
        return float(rav)
    except ValueError:
        _log.warning('DB_POOL_TIMEOUT=%r ar ogiltigt, anvander standard %.1fs',
                     rav, _POOL_TIMEOUT_DEFAULT)
        return _POOL_TIMEOUT_DEFAULT
```

Fore (rad 46): `timeout=_POOL_TIMEOUT,` -> `timeout=_pool_timeout(),`.
Fore (rad 71): `t = _POOL_TIMEOUT if timeout is None else timeout` ->
`t = _pool_timeout() if timeout is None else timeout`.

`.env.example` (rad 7-8 tillagda):
```
# Pool-timeout i sekunder (default 30). Neon kallstart kan ta upp till ~40 s.
DB_POOL_TIMEOUT=30
```

Nytt test `tests/test_db_pool_timeout_560.py`: 4 fall (standard 30,
env='45' ger 45, env='x' ger 30 + varningslogg, env='' ger 30). Inget mot
Neon.

Kodblock (testkorning):
```
tests/test_db_pool_timeout_560.py ....                                   [100%]
4 passed
```

Nyckelord: DB_POOL_TIMEOUT.

## AJB — tester och avslut
Status: OK (med AVVIKELSE: 23 pre-existing fel i mejl-endpointens vakt-503,
ej orsakade av 560).

`scripts/vack_neon.py`:
```
NEON VAKEN 1.0
```

Riktade testkorningar (KUNDFLODE inte satt i pytest-miljon, enligt spec):

Nya tester + db + spegla/granska + mejl_vakt_555 + nedladdningslank +
rivning_nedladdning:
```
tests/test_output_dir_560.py ....                                        [  6%]
tests/test_db_pool_timeout_560.py ....                                   [ 12%]
tests/test_db_fel.py .....                                               [ 20%]
tests/test_db_retry.py ..                                                [ 23%]
tests/test_spegla_docs.py ...                                            [ 27%]
tests/test_granska.py ...                                                [ 32%]
tests/test_granska_kort.py ..                                            [ 35%]
tests/test_granska_kort_191.py ..                                        [ 38%]
tests/test_granska_kort_192.py ...                                       [ 43%]
tests/test_granska_194.py .............                                  [ 63%]
tests/test_mejl_vakt_555.py ....                                         [ 69%]
tests/test_nedladdningslank_194.py F..                                   [ 73%]
tests/test_rivning_nedladdning_229.py ..................                 [100%]
1 failed, 65 passed, 1 warning in 17.39s
```
Fallet `test_nedladdningslank_194.py::test_over_4_8_MB_ger_lank_och_inga_bilagor`
= vakt-503 (`MEJL_TRANSPORT`-vakten i /api/mejl/kund/skicka). Rorde inte
OUTPUT_DIR eller DB_POOL_TIMEOUT.

`tests/test_mejl*.py` (utan KUNDFLODE=1 i pytest-miljon):
```
22 failed, 257 passed, 12 skipped, 1 warning in 7.80s
```
Samtliga 22 fallen ar `503 == 200/400/404/429` fran vakt-503 i
`/api/mejl/kund/skicka`. Inte orsakade av andringarna i 560.

HEAD lokalt (main) vid start: `ff220ae41c2a871e01f13e16a995c7655b5452eb`
(= origin/main vid start).
HEAD lokalt (main) efter push: `71fa5baf7b764d2b60833ca5bf58b05527f811ec`
(kod-commit `f4b527d` + docs-commit `71fa5ba`).
origin/main efter push: `71fa5baf7b764d2b60833ca5bf58b05527f811ec`.
VPS ej kontrollerad (inga kommandon mot servern).

Nyckelord: rapport.md.

## Forslag

1. **Pre-existing vakt-503 i mejltesterna.** 23 tester i `tests/test_mejl*.py`
   och `tests/test_nedladdningslank_194.py` faller med 503 fran vakt-503
   nar pytest-miljon saknar `MEJL_TRANSPORT`. Spec forbjod KUNDFLODE=1 i
   pytest-miljon, men testerna behover `MEJL_TRANSPORT=mock` for att inte
   trigga vakt-503. Forslag: monkey-patcha `MEJL_TRANSPORT='mock'` i varje
   mejl-testfils fixture, eller satt `MEJL_TRANSPORT=mock` i
   `tests/conftest.py:setdefault` (sa att vakten blir en permissiv
   testvag utan att behova `KUNDFLODE=1`).

2. **Vid deploy av 560 pa VPS maste:**
   - Env `DB_POOL_TIMEOUT=30` laggas i `/opt/startklart-secrets/mejl.env`
     (eller motsvarande env-fil som docker-compose laser). Utan env
     anvands samma default 30, men explicit varde dokumenterar
     anstandigheten.
   - Volym for `startklart/output/` (eller den `STARTKLART_OUTPUT_DIR`
     som satts i env). Utan bestandig volym spricker `kund_lankar/`
     vid container-recreate, precis som i dag med repo-rotens `output/`
     (Kanda rester STATUS 29).
   - Om `MEJL_TRANSPORT=mock` ska kora i produktion (det ska det inte)
     hamnar `.eml`-filerna nu under `/app/startklart/output/mock_mejl/`
     i stallet for `/app/output/mock_mejl/`. VPS kor `MEJL_TRANSPORT=rest`
     sa detta paverkar inte produktion.

3. **Lokal "fel" mapp:** 53 `.eml`-filer i `output/mock_mejl/` ligger kvar
   (flyttas inte enligt spec). De kan gallras manuellt eller via
   `scripts/gallra_lokalt.py --output-dir output/ --dagar 7`.
