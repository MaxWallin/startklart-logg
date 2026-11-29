# Avslutsrapport session 512c

## ABS — kartlaggning och rattning

Status: **OK**. Nyckelord: ofiltrerad.

Diff mot 512b granskad mot spec: all filtrering pa eldstad borta i server och JS (`status='verifierad'` + `NOT (specs ? 'dold')` kvar); `sk_produkt_id` ar ett nytt valfritt payloadfalt som bara anvands for att slaa upp skorstens-DoP ur `dokument`; `has_dop` ar informativt. Montorsflodet oforandrat utan faltet.

**Stash:**
```
$ git stash list
(tom)
```

**Diff --stat:**
```
 startklart/routes/eldstad.py             | 59 +++++++++++++++++++++++++++-----
 startklart/routes/produkter.py           | 12 ++++---
 static/index.html                        |  1 +
 static/js/eldstad.js                     | 10 +++++-
 tests/test_skorstenar_ofiltrerade_500.py | 31 +++++++++++++++++
 5 files changed, 99 insertions(+), 14 deletions(-)
```

**Neon NVI-rader (SELECT):**
```
08888f65  Bastu 3000            status=kandidat    diam=None  dop=(saknas)                dold=False  has_dop=False
5ee195b4  NVI 2000 T450         status=kandidat    diam=None  dop=DOPSE-T450-CPR-265403   dold=False  has_dop=False
539c9621  NVI 2000 T450 Combi   status=kandidat    diam=None  dop=DOPSE-T450-CPR-265403 (DELAD)  dold=False  has_dop=False
43cf4789  NVI 2000 T600         status=kandidat    diam=None  dop=(saknas)                dold=False  has_dop=False
5d2268ef  NVI 3000 T450         status=verifierad  diam=125   dop=DOPSE-T450-CPR-265403   dold=False  has_dop=True
d9236cd2  NVI 3000 T450 Combi   status=verifierad  diam=125   dop=DOPSE-T450-CPR-265403   dold=False  has_dop=True
```

De fyra kandidaterna filtreras bort av `status='verifierad'`-villkoret i `/api/produkter/skorsten/modeller` och nar aldrig fronten.

**Koden:**
- `startklart/routes/eldstad.py:497` — `sk_produkt_id: Optional[str] = Form(None)`; `:696-740` — slaar upp DoP via `dokument.storage_key` nar faltet skickas, med fallback till uppladdad DoP.
- `startklart/routes/produkter.py:173-180` — `EXISTS(...) AS has_dop` i SELECT; `:117` — `'has_dop': bool(row.get('has_dop'))` i posten.
- `static/index.html:583` — dolt input `#eld-sk-produkt-id`.
- `static/js/eldstad.js:3692` (skModChange), `:3749` (skRensa), `:1959`+`:2746` (bada generate-flodena skickar `sk_produkt_id`).

**Testkoringar:**
```
env KUNDFLODE=1 pytest tests/test_skorstenar_ofiltrerade_500.py tests/test_skorstenslista_ofiltrerad_512.py
21 passed in 143.49s
```
```
env KUNDFLODE=1 pytest tests/test_frontend_kontrakt.py tests/test_docs_storlek.py tests/test_kundflode.py tests/test_kundflode_falt.py tests/test_kundflode_installator.py tests/test_handlingar_spinner_kundflode_186.py
38 passed, 1 warning in 25.88s
```
```
env KUNDFLODE=1 pytest tests/test_skorsten_nock_475.py
3 passed in 52.93s
```
```
pytest tests/test_skorsten_sida_484.py tests/test_rattning_425.py tests/test_frontend_klick.py tests/test_nummerfalt_347.py tests/test_frontend_eldstad_behavior.py tests/test_steg1_353.py
67 passed, 5 warnings in 397.82s
```

0 failed, inga nya skipped. `test_skorsten_nock_475` kordes med `KUNDFLODE=1` per dess commit `475` (1 instabilt test i default-lage).

**E2E lokalt (localhost):**
```
LAGE=montor      ANTAL=10 MED_DOP=10 SHA_LIKA=10
LAGE=kundflode   ANTAL=10 MED_DOP=10 SHA_LIKA=10
```

Alla 20 kombinationer (5 pilotkommuner x 2 NVI 3000-modeller x 2 lagen): `*_Prestandadeklaration_skorsten.pdf` ligger i zip:en, sha256 = `dokument.sha256`, `guide_har=True`, `resultat_har=True`, inga `saknade_txt`. Resultat: `output/korningar/512c/resultat.md`, `output/korningar/512c/e2e/resultat_{montor,kundflode}.json`.

## ABT — avslut

Status: **OK**. Nyckelord: granska.

- STATUS.md: ny `## Session 512c (2026-11-12) — Skorstenslistan ofiltrerad, NVI-DoP i handlingarna` overst, `Senast uppdaterad: 2026-11-12 (session 512c)`, storlek 19991 bytes (< 20000). `pytest tests/test_docs_storlek.py` 5 passed.
- Aldsta sessionen (509b) flyttad till `docs/status_arkiv.md` overst.
- Commit + push: `119c25d 512c: skorstenslistan ofiltrerad, NVI-DoP via sk_produkt_id`; `ae371c3..119c25d main -> main`.
- `scripts/spegla_docs.py`: Speglat 37 filer.
- Servern stoppad: `scripts/server.sh status` -> `stoppad`.
- `scripts/granska.py --session 512c --bas ae371c3...` -> `SKREV /Users/max/StartKlart/output/granskning/512c.md`.

granska

## Forslag

- `test_skorsten_nock_475.py` star i gragraset mellan "kundflodes-tester" och "montor-tester"; commit `475` indikerar `KUNDFLODE=1`. Overvag en docstring eller marker (`pytest.mark.kundflode`) sa att montor- och kundflodes-tester kan koras med `-m` utan risk for falsklarma.
- `scripts/session512b_select_nvi.py` ar engangs-SELECT; kan flyttas till `scripts/arkiv/` tillsammans med andra tidigare utredningsskript.
- Forberedelser infor nasta omgang: med `sk_produkt_id` i backend ar det enkelt att kraven paverkar bara skorstens-posten i `dokument`; infor eldstadens egen DoP kan vi i samma anda falla over pa `eld_produkt_id` -> `dokument` och ta bort behovet av manuell `dop_eldstad`-uppladdning i kundflodet.

## HEAD
- Lokalt: `119c25d475617d24b86a6d5e98fdf4562b96f970`
- origin/main: `119c25d475617d24b86a6d5e98fdf4562b96f970`
- VPS: ej kontrollerad.
