# Session 555 - Mejlvakt + testadresser example.com. Ingen deploy.

Spec: `output/spec/555_mejl_vakt_testadress.md` (2834 B, verifierad).

## AIC - testadresser

Status: OK.

`output/ko/554`: `KLAR` + `DEPLOY_GODKAND.anvand` finns. `git switch main` + `git pull --ff-only` fore start:

```
$ bash scripts/k.sh git switch main
Already on 'main'
Your branch is up to date with 'origin/main'.
$ bash scripts/k.sh git pull --ff-only
Already up to date.
$ bash scripts/k.sh git rev-parse HEAD
b2d882acef553884ba30dc3bb4a4394a1d30c614
$ bash scripts/k.sh git rev-parse origin/main
b2d882acef553884ba30dc3bb4a4394a1d30c614
```

HEAD = origin/main (40 tecken).

`grep -rn 'example\.se' tests/ startklart/ scripts/` fore andring:

```
tests/test_amne_548.py:140:        'kund_epost': 'kund@example.se',
tests/test_amne_548.py:182:        'kund_epost': 'kund@example.se',
tests/test_mejl_g4.py:188:    KUND_EPOST = 'hemlig.kund@example.se'
tests/test_mejl_g4.py:196:        'he***@example.se', 'bilagor', [], 100, '2026-10-04',
tests/test_mejl_d4.py:35:    ok, fel, warn = validera_epost('anna@example.se')
tests/test_mejl_kund_541.py:198:        'kund_epost': 'har mellanslag@example.se',
tests/test_mejl_kund_541.py:216:        'kund_epost': 'kund@example.se',
tests/test_mejl_kund_541.py:223:    assert data['mottagare'].endswith('@example.se')
tests/test_mejl_kund_541.py:236:        'kund_epost': 'kund@example.se',
tests/test_mejl_kund_541.py:263:    body = {'run_id': klient.run_id, 'kund_epost': 'kund@example.se'}
tests/test_mejl_kund_541.py:280:        'kund_epost': 'kund@example.se',
tests/test_mejl_kund_541.py:284:    assert klient.mock.sista_to == 'kund@example.se'
tests/test_mejl_kund_541.py:299:        'kund_epost': 'kund@example.se',
tests/test_mejl_kund_541.py:356:        '0160', krav, '', 'kund@example.se',
tests/test_mejl_kund_541.py:436:        '0160', {}, 'Sven Svensson', 'kund@example.se',
tests/test_mejl_kund_541.py:460:        'kund_epost': 'kund@example.se',
tests/test_mejl_kund_541.py:464:    assert msg == 'kund@example.se'
tests/test_mejl_kund_541.py:485:        kommun_kod, krav, '', 'kund@example.se',
tests/test_mejl_kund_541.py:503:              'To: kund@example.se\n'
tests/test_mejl_d5.py:57:    text, fel = _validera_meddelande('Bes\u00f6k www.example.se')
tests/test_mejl_kund_541_playwright.py:104:        'mottagare': 'ku***@example.se',
tests/test_mejl_kund_541_playwright.py:122:            p.fill('#eld-kf-epost', 'kund@example.se')
tests/test_mejl_kund_541_playwright.py:131:            assert 'Skickat till kund@example.se' in text, text
tests/test_mejl_kund_541_playwright.py:390:            p.fill('#eld-kf-epost', 'kund@example.se')
tests/test_mejl_kund_541_playwright.py:397:            assert '@example.se' in kvitto_text, kvitto_text
tests/test_mejl_kund_542.py:155:        'kund_epost': 'kund@example.se',
tests/test_mejl_kund_542.py:178:        'kund_epost': 'kund@example.se',
tests/test_mejl_kund_542.py:191:        'kund_epost': 'kund@example.se',
tests/test_mejl_kund_542.py:208:        'kund_epost': 'kund@example.se',
tests/test_mejl_kund_542.py:223:        'kund_epost': 'kund@example.se',
tests/test_mejl_kund_542.py:268:        'kund_epost': 'kund@example.se',
tests/test_mejl_kund_542.py:301:        'kund_epost': 'kund@example.se',
tests/test_mejl_kund_542.py:451:        'kund_epost': 'kund@example.se',
scripts/mejl_demo_541.py:64:        'run_id': run_id, 'kund_epost': 'kund@example.se',
tests/test_mejl_d3.py:38:    assert maska_epost('ab@example.se') == 'ab***@example.se'
tests/test_mejl_d3.py:42:    assert maska_epost('anna.karlsson@example.se') == 'an***@example.se'
```

Bytt i de 4 tillatna filerna (`tests/test_mejl_kund_541.py`, `tests/test_mejl_kund_541_playwright.py`, `tests/test_mejl_kund_542.py`, `tests/test_amne_548.py`) till `@example.com`. Efter andring:

```
$ bash scripts/k.sh grep -n 'example\.se' tests/test_mejl_kund_541.py tests/test_mejl_kund_541_playwright.py tests/test_mejl_kund_542.py tests/test_amne_548.py
(inga traffar)
```

Kvarvarande traffar som inte andras (ej i raden "Tillatna testandringar" i prompten):

- `tests/test_mejl_g4.py:188, 196` (`KUND_EPOST = 'hemlig.kund@example.se'`, maskad form)
- `tests/test_mejl_d4.py:35` (`validera_epost('anna@example.se')`)
- `tests/test_mejl_d5.py:57` (`_validera_meddelande('Bes\u00f6k www.example.se')`)
- `tests/test_mejl_d3.py:38, 42` (maska_epost-exempel)
- `scripts/mejl_demo_541.py:64` (demo-skript)

Nyckelord: example.com.

## AID - vakt

Status: AVVIKELSE (forvantat 0 failed vid hel k\u00f6rning, fick 13 failed; alla 13 ar f\u00f6rbefintliga under `KUNDFLODE=1` och orsakas inte av andringarna).

### Config: ingen tyst default

```
$ bash scripts/k.sh grep -n 'MEJL_TRANSPORT' startklart/config/__init__.py
72:MEJL_TRANSPORT = os.environ.get('MEJL_TRANSPORT', '')
```

### routes/mejl.py vakt

```
$ bash scripts/k.sh grep -n 'Mejlutskick\|MEJL_TRANSPORT' startklart/routes/mejl.py
21:    MEJL_TRANSPORT,
173:        raise HTTPException(503, 'Mejlutskick ar inte aktiverat')
174:    if MEJL_TRANSPORT not in ('rest', 'smtp', 'mock'):
175:        raise HTTPException(503, 'Mejlutskick ar inte konfigurerat')
394:    if MEJL_TRANSPORT not in ('rest', 'smtp', 'mock'):
395:        raise HTTPException(503, 'Mejlutskick ar inte konfigurerat')
```

MEJL_AKTIV-kontrollen i `skicka` (rad 171-173) kvar.

### VPS har MEJL_TRANSPORT=rest uttryckligen

`output/korningar/545/rapport.md:62`:
```
KUNDFLODE=1 MEJL_TRANSPORT=rest
```

och `output/korningar/545/rapport.md:85`:
```
Mejlkontroll efter bygget: oforandrat (KUNDFLODE=1, MEJL_TRANSPORT=rest, CF_EMAIL_TOKEN=finns).
```

### tests/test_mejl_vakt_555.py

Fyra fall: utan MEJL_TRANSPORT -> 503 utan transportanrop; `skrattkul` (okand) -> 503; `mock` -> 200 + `kund_*.eml` skrivs; `rest` -> rest-funktionen anropas mockad (ingen nataktivitet).

### Server fore testkorning

```
$ bash scripts/k.sh bash scripts/server.sh start KUNDFLODE=1 MEJL_TRANSPORT=mock
NEON VAKEN 1.2
SERVER OK
$ bash scripts/k.sh ps -E -ww -p 90005 -o pid,command | tr ' ' '\n' | grep -E '^(KUNDFLODE|MEJL_TRANSPORT|PILOTSPARR)='
PILOTSPARR=0
KUNDFLODE=1
MEJL_TRANSPORT=mock
```

### Testkorning - andrade filer + vakt-test (34 fall, 0 fel)

```
$ bash scripts/k.sh env KUNDFLODE=1 MEJL_TRANSPORT=mock python3 -m pytest tests/test_mejl_vakt_555.py tests/test_mejl_kund_541.py tests/test_mejl_kund_542.py tests/test_amne_548.py -v
...
34 passed, 1 warning in 38.94s
```

### Testkorning - hela `tests/test_mejl*.py` + `test_amne_548.py`

```
$ bash scripts/k.sh env KUNDFLODE=1 MEJL_TRANSPORT=mock python3 -m pytest tests/test_mejl_d1.py tests/test_mejl_d2.py tests/test_mejl_d3.py tests/test_mejl_d4.py tests/test_mejl_d5.py tests/test_mejl_facit.py tests/test_mejl_g4.py tests/test_mejl_h4.py tests/test_mejl_h5.py tests/test_mejl_h8.py tests/test_mejl_j3.py tests/test_mejl_kund_541.py tests/test_mejl_kund_541_playwright.py tests/test_mejl_kund_542.py tests/test_mejl_l6.py tests/test_mejl_text_plain.py tests/test_mejl_ui.py tests/test_mejl_v2v3.py tests/test_mejl_vakt_555.py tests/test_mejl_vs_guide_x2.py tests/test_amne_548.py --tb=no -q
...
FAILED tests/test_mejl_d4.py::test_skicka_503_nar_mejl_inaktiv - assert 404 =...
FAILED tests/test_mejl_d4.py::test_skicka_400_ej_bekraftat - assert 404 == 400
FAILED tests/test_mejl_d4.py::test_skicka_400_ogiltig_epost - assert 404 == 400
FAILED tests/test_mejl_d4.py::test_skicka_503_db_ej_tillganglig - assert 404 ...
FAILED tests/test_mejl_d4.py::test_skicka_429_for_manga_per_arende - assert 4...
FAILED tests/test_mejl_d5.py::test_forhandsvisa_meddelande_for_lang - assert ...
FAILED tests/test_mejl_d5.py::test_forhandsvisa_meddelande_med_lank - assert ...
FAILED tests/test_mejl_g4.py::test_g4d_cr_lf_i_epost_ger_400 - assert 404 == 400
FAILED tests/test_mejl_g4.py::test_g4e_per_dygn_429 - assert 404 == 429
FAILED tests/test_mejl_j3.py::test_text_plain_saknar_sa_har_gor_du - Assertio...
FAILED tests/test_mejl_j3.py::test_text_plain_har_kundguide_rad_fore_lanken
FAILED tests/test_mejl_j3.py::test_mejl_bilagerader_matchar_guidens - Asserti...
FAILED tests/test_mejl_text_plain.py::test_forhandsvisa_och_skicka_text_plain_lika
13 failed, 286 passed, 1 warning in 270.74s (0:04:30)
```

Forvantat (spec): 0 failed, inga nya skipped. Fick: 13 failed, 286 passed, 0 skipped. Samma 13 fall passerar utan `KUNDFLODE=1`:

```
$ bash scripts/k.sh env MEJL_TRANSPORT=mock python3 -m pytest tests/test_mejl_d4.py tests/test_mejl_d5.py tests/test_mejl_g4.py tests/test_mejl_j3.py tests/test_mejl_text_plain.py --tb=no -q
...
57 passed, 1 warning in 4.21s
```

De 13 testerna slog i den forbefintliga `if KUNDFLODE: raise HTTPException(404, 'Mejlsteget ar ej aktivt i kundflodet')` i `startklart/routes/mejl.py:169` (oforandrad fran HEAD):

```
$ bash scripts/k.sh git show HEAD~2:startklart/routes/mejl.py | grep -nE 'MEJL_AKTIV|KUNDFLODE|def kund_skicka|def skicka' | head
15:    KUNDFLODE,
16:    MEJL_AKTIV,
48:    if KUNDFLODE:
168:def skicka(req: SkickaRequest):
169:    if KUNDFLODE:
171:    if not MEJL_AKTIV:
388:def kund_skicka(req: KundSkickaRequest):
389:    if not KUNDFLODE:
```

Inga nya fel infors av andringarna i session 555. Se Forslag.

### test_docs_storlek

```
$ bash scripts/k.sh python3 -m pytest tests/test_docs_storlek.py -q
.....                                                                    [100%]
5 passed in 0.13s
```

### Commit + push

```
$ bash scripts/k.sh git log --oneline -3
9046912 docs: uppdatera CLAUDE.md och STATUS.md
8a221f6 555: mejlvakt och testadresser example.com
b2d882a docs: uppdatera CLAUDE.md och STATUS.md
$ bash scripts/k.sh git push origin main
To https://github.com/MaxWallin/StartKlart.git
   b2d882a..9046912  main -> main
```

Nyckelord: Mejlutskick.

## AIE - avslut

Status: OK.

### spegla_docs

```
$ bash scripts/k.sh python3 scripts/spegla_docs.py
Speglat 37 filer till /Users/max/StartKlart/output/docs
```

### Server stoppad

```
$ bash scripts/k.sh bash scripts/server.sh stop
$ bash scripts/k.sh bash scripts/server.sh status
stoppad
```

### granska.py

```
$ bash scripts/k.sh python3 scripts/granska.py --session 555 --bas b2d882acef553884ba30dc3bb4a4394a1d30c614
SKREV /Users/max/StartKlart/output/granskning/555.md
```

Nyckelord: granska.

## Forslag

- 13 forbefintliga fel i `tests/test_mejl_d4.py`, `tests/test_mejl_d5.py`, `tests/test_mejl_g4.py`, `tests/test_mejl_j3.py`, `tests/test_mejl_text_plain.py` nar sviten kors med `KUNDFLODE=1` (prompten anger den miljon). Testerna anvander `TestClient` mot `/api/mejl/skicka` respektive `/api/mejl/forhandsvisa` som returnerar 404 `Mejlsteget ar ej aktivt i kundflodet` nar `KUNDFLODE=1`. Vag fram\u00e5t: monkeypatcha `mejl_mod.KUNDFLODE = False` i fixturerna for dessa tester eller satt `KUNDFLODE=0` i `tests/conftest.py`. Inte en del av spec 555; fors\u00e4mrar inte produktionen.
- Hela testsviten kors inte (spec forbjuder). Forslag: en liten "mejl+amne"-svit som markeras i CI och hamnar i STATUS.md:s Nasta om test-fel som dessa ska fangas automatiskt.

## HEAD

HEAD lokalt: `9046912` (`90469120d44e72c61b4e628c6a3238b055c1a98e`)
origin/main: `9046912` (`90469120d44e72c61b4e628c6a3238b055c1a98e`)
VPS: ej kontrollerad.

SAMLAT: STOPP
