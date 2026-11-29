# Rapport session 631 - Steg 1 kopieringsskydd del A

Specfil: output/spec/631_skydd_steg1_del_a.md (3696 bytes, bekraftat `wc -c`).
Gren main. HEAD vid start: 34fc6fa (korrekt). Arbetskopia ren.
Loggkrav: ja. Nyckelordskrav: ja.

Nyckelord: AXQ: 401. AXR: [spar]. AXS: kod-id. AXT: passed. AXU: SAMLAT.

---

## AXQ - pilotsparr

Andring i `startklart/server.py`: ny lista `_PILOT_SKYDDAT_EXAKT` med fem oppna routes, pilotgate utokad sa att path matchar `/api/*` ELLER `_PILOT_SKYDDAT_EXAKT` (401 utan cookie).

Statisk kontroll av fetch-anrop i static/js (fore pilotinloggning finns bara pilot.js: `/api/pilot/status`, `/api/pilot/kod`, `/api/pilot/logga_ut` som alla ar oppna):

```
METOD  PATH               FIL:RAD              ANROP SKER
POST   /fastighet/search  attefall.js:22       kbSearch() efter kb-knapptryck
POST   /fastighet/search  rivning.js:31        rvSearch() efter sok-knapptryck
POST   /fastighet/search  solceller.js:371     slSearch() efter sok-knapptryck
POST   /fastighet/search  eldstad.js:280       eldSearch() efter sok-knapptryck
GET    /ortofoto          map.js:162, 305      initMap* efter sok
POST   /generate          attefall.js:57       kbGenerate() efter wizard
POST   /validate          (ingen fetch funnen i static/js)
POST   /submit/prepare    (ingen fetch funnen i static/js)
```

Alla dessa anrop sker efter att pilot.js har visat appen (pilot-bakom) via `cookie_giltig`-check. Ingen anropas pa sidladdning.

AXQ-test (TestClient, PILOTSPARR=1, ingen cookie):

```
tests/test_skydd_631.py::test_axq_oppna_routes_kraver_pilotkod PASSED
tests/test_skydd_631.py::test_axq_oppna_sidor_svarar_200 PASSED
```

Alla fem sokvagar ger 401 `{"pilot": "kod_kravs"}`, / och /health ger 200.

Status: OK.

---

## AXR - sparlogg per generering

Ny modul `startklart/skydd/__init__.py` (tom) och `startklart/skydd/spar.py` med:
- `klient_ip(request)` - cf-connecting-ip, x-forwarded-for forsta, request.client.host, undantagssaker.
- `pilotkod_id(request)` - slar upp cookie i `pilotkod_store.cookie_giltig`, returnerar id eller None.
- `h(v)` - sha256(SPAR_SALT + str(v))[:10]; `_salt()` logar varning en gang om SPAR_SALT saknas.
- `logga(request, typ, kommun)` - `_log.info('[spar] typ=%s kommun=%s ip=%s kod=%s', ...)`. Fel fangas och loggas som varning, ratar aldrig genereringen.

`_spar.logga(request, ...)` anropas i borjan av:
- startklart/routes/eldstad.py:611 (typ='eldstad', kommun_kod)
- startklart/routes/rivning.py:77 (typ='rivning', req.kommun_kod) - ny `request: Request = None`
- startklart/routes/solceller.py:41 (typ='solceller', req.kommun_kod) - ny `request: Request = None`
- startklart/routes/slutbesked.py:65 (typ='slutbesked', kommun_kod) - ny `request: Request = None`
- startklart/routes/mejl.py:171 (typ='mejl', req.kommun_kod) - ny `request: Request = None`
- startklart/routes/mejl.py:380 (typ='mejl_kund', None) - ny `request: Request = None`

AXR-test:

```
tests/test_skydd_631.py::test_axr_logga_hashar_ip_och_kod PASSED
```

Testet bekraftar: klartext-IP 1.2.3.4 finns ej i loggen, ip=<10-teckens hex>, kod=none, typ=eldstad, kommun=0114.

Status: OK.

---

## AXS - kod-id i PDF

Tillagg i `startklart/skydd/spar.py`:
- `AKTUELLT_KOD_ID = contextvars.ContextVar(...)`.
- `kod_id(request)` - None utan pilotkod, annars `'sk' + sha256(SPAR_SALT + 'pdf' + str(pilotkod_id))[:12]` (14 tecken totalt).
- Hjalpare: `aktuellt_kod_id()`, `satt_canvas_metadata(c)`, `rita_canvas_osynlig(c)`, `matplotlib_metadata()`, `rita_matplotlib_osynlig(ax)`, `kodid_dep(request)` (FastAPI-dependency med try/yield/finally).

Contextvar satts och aterstalls i:
- eldstad.py (api_generate_eldstad / _eldstad_body) - try/finally runt body
- rivning.py:78 (api_generate_rivning_zip) - try/finally runt existerande try/except
- solceller.py:42 (api_generate_solceller) - try/finally runt existerande try/except
- slutbesked.py:66 (api_generate_slutbesked) - try/finally runt existerande try/except
- mejl.py:168, 377 - `dependencies=[Depends(_kodid_dep)]` (FastAPI yield-dep)

Generatorer:
- kontrollplan_eldstad.py: `_spar.satt_canvas_metadata(c)` efter canvas-skapande, `_spar.rita_canvas_osynlig(c)` fore `c.save()`.
- situationsplan.py: `_spar.rita_matplotlib_osynlig(ax)` fore savefig; metadata till `fig.savefig(..., metadata=...)` nar kod-id finns.
- planritning_inomhus.py: samma monster vid den PDF-genererande savefig (rad 1541).
- etjanst_underlag.py: `subject`/`keywords` till `SimpleDocTemplate` nar kod-id finns.
- **AVVIKELSE**: `kundguide_layout.py` orordrad. CLAUDE.md anger "startklart/generators/kundguide_layout.py andras inte av Claude Code"; specen inkluderar filen pa rad 21 men CLAUDE.md gar fore. Noteras for Max att patcha via cp i chatten om onskat.

AXS-test:

```
tests/test_skydd_631.py::test_axs_kod_id_none_utan_cookie PASSED
tests/test_skydd_631.py::test_axs_kod_id_deterministisk_med_cookie PASSED
tests/test_skydd_631.py::test_axs_kontrollplan_utan_kod_id_saknar_sk PASSED
tests/test_skydd_631.py::test_axs_kontrollplan_med_kod_id_har_metadata PASSED
```

PDF-bytes med kod-id innehaller strangen `sk1234567890ab`; utan kod-id saknas `/Keywords (sk...` och `/Subject (sk...` i PDF-bytes.

Status: OK (med noterad avvikelse for kundguide_layout.py).

---

## AXT - prova

```
tests/test_skydd_631.py ....... 7 passed in 2.66s
tests/test_pilotkod_285.py .................... 22 passed in 57.93s
tests/test_pilot_modell.py + tests/test_pilotklart.py + tests/test_pilotkod_ratt_286.py + tests/test_pilotkommuner_180.py + tests/test_pilotruta_bara_startsidan_300.py: 63 passed, 2 skipped in 223.36s
tests/test_kommunprofil_571.py .... 4 passed in 0.21s
tests/test_kundguide_j2.py ................................... 35 passed in 1.25s
tests/test_kh_kundflode_522.py ss.ssss 1 passed, 6 skipped in 0.19s
tests/test_grundprofil_620.py ...... 6 passed in 3.73s
tests/test_fastighetsnamn_lm_623.py .... 4 passed in 3.73s
```

Spec listade tester per fil: test_skydd_631.py: 7 passed; test_pilot*.py: totalt 85 passed, 2 skipped; test_kommunprofil_571.py: 4 passed; test_kundguide_j2.py: 35 passed; test_kh_kundflode_522.py: 1 passed, 6 skipped; test_grundprofil_620.py: 6 passed; test_fastighetsnamn_lm_623.py: 4 passed.

HELA SVITEN KORS INTE.

Status: OK.

---

## AXU - avslut

Tre commits pa main, push mot origin genomford.

```
e40cc41 Skordare 631 AXQ: pilotsparr pa oppna routes
  startklart/server.py | 10 +++++++++-

6685b1a Skordare 631 AXR: sparlogg per generering
  startklart/routes/eldstad.py    |  2 ++
  startklart/routes/mejl.py       | 10 +++++--
  startklart/routes/rivning.py    |  6 ++--
  startklart/routes/slutbesked.py |  5 +++-
  startklart/routes/solceller.py  |  6 ++--
  startklart/skydd/__init__.py    |  0
  startklart/skydd/spar.py        | 66 +++++++++++++++++++

ce13f2d Skordare 631 AXS: kod-id i PDF (contextvar + generatorer)
  startklart/generators/etjanst_underlag.py     |   9 +-
  startklart/generators/kontrollplan_eldstad.py |   3 +
  startklart/generators/planritning_inomhus.py  |   8 +-
  startklart/generators/situationsplan.py       |   9 +-
  startklart/routes/eldstad.py                  |  47 ++++++++++
  startklart/routes/mejl.py                     |   7 +-
  startklart/routes/rivning.py                  |   3 +
  startklart/routes/slutbesked.py               |   3 +
  startklart/routes/solceller.py                |   3 +
  startklart/skydd/spar.py                      |  71 ++++++++++++-
  tests/test_skydd_631.py                       | 122 ++++++++++++++
```

`git push` OK, `34fc6fa..ce13f2d  main -> main`.

Status: OK.

---

## Forslag

- Patch av `kundguide_layout.py` kan goras via cp i chatten enligt CLAUDE.md-regeln; mall:
  - Byt `c.setAuthor('StartKlart')` till blocket `from ..skydd import spar as _spar; c.setAuthor('StartKlart'); _spar.satt_canvas_metadata(c)` samt `_spar.rita_canvas_osynlig(c)` fore `c.save()`. Da tacker kod-id aven kundguiden.
- Lagg `SPAR_SALT` i `/opt/startklart-secrets/mejl.env` pa VPS (ej i denna session) sa hashar och kod-id blir produktionsunika.
- Vid eventuell fas 2: logga aven request-id och antal bytes i `[spar]`-raden sa att mem-trends kan matas utan att rora persondata.

---

## HEAD lokalt / origin / gren

```
HEAD main (lokalt): ce13f2d9805085ef7363891fb801c85faa5cde74
origin/main:        ce13f2d9805085ef7363891fb801c85faa5cde74
git branch --show-current: main
```

VPS ej kontrollerad (ingen deploy i denna session).

SAMLAT
