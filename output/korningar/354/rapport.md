# AVSLUTSRAPPORT session 354

## EC — karta i steg 1 (KARTA)

Status: OK

HEAD vid start = `a7e6577457b1f4e9db9ad605f8549d0d96cc7375` = origin/main. `baslinje.py` → `BASLINJE OK`.

`static/js/map.js` har nu parallella funktioner f\u00f6r rv och eld som ritar byggnader med samma visuella logik: rivningens `initMap`/`selectBuilding`/`_rvHamtaOrtofoto` oanv\u00e4nda ($rvMap$, $rvLayers$, $selectedBldg$ r\u00f6rs ej), och eldstadens `eldInitMap`/`_eldSelectBuilding`/`_eldHamtaOrtofoto` som anv\u00e4nder $eldMap$, $eldMapLayers$ och $eldSelectedBldg$. En tunn `_bkSelect(cfg, b, idx, poly)` v\u00e4ljer r\u00e4tt via `_BK_RV_CFG` / `_BK_ELD_CFG`.

`static/index.html` eldp1: fastighetsbeteckningen + `S\u00f6k fastighet`-knappen stannar som f\u00f6rr; efter sok avt\u00e4cks `#eld-steg1-efter-sok` med `.map-hint`, `#eld-map`, `#eld-sel-bldg-card` (kortet f\u00f6r vald byggnad), Fastighetstyp + Antal v\u00e5ningar och `#eld-steg1-nasta`. eldp3 har inget byggval kvar (`#eld-cv-bldg-row`/`#eld-byggval`/`#eld-cv-bldg` borttagna).

`static/js/eldstad.js`: ny `eldSteg1EfterSok` (initierar kartan + f\u00f6rv\u00e4ljer den enda byggnaden) och `eldSteg1Nasta` (validerar vald byggnad, texten `V\u00e4lj byggnaden d\u00e4r eldstaden ska installeras.`); `eldGoToPlacering` och `eldInitCanvas` anv\u00e4nder `eldSelectedBldg._idx` ist\u00e4llet f\u00f6r select; `eldGenerate` och `eldFasadForhandsvisa` l\u00e4ser `building_lat`/`building_lon` ur `eldSelectedBldg`.

`scripts/e2e_prod.py:217-240`: efter `#eld-btn-sok` v\u00e4ntar skriptet p\u00e5 `#eld-steg1-efter-sok`, v\u00e4ljer st\u00f6rsta on_property-byggnaden via `_bkSelect(_BK_ELD_CFG, ...)`, klickar `#eld-bygg-grid`-knapp och `#eld-steg1-nasta`.

```
69833c5 feat(session354): byggnadsval med karta i steg 1
 STATUS.md                               |  39 +---
 docs/status_arkiv.md                    |  25 +++
 scripts/e2e_prod.py                     |  17 +-
 static/css/main.css                     |   9 +-
 static/index.html                       | 126 ++++++-----
 static/js/eldstad.js                    | 138 ++++++------
 static/js/map.js                        | 238 +++++++++++++++++----
 tests/test_byggval_272.py               |   7 +-
 tests/test_frontend_eldstad_behavior.py |  26 ++-
 tests/test_karta_steg1_354.py           | 357 ++++++++++++++++++++++++++++++++
 tests/test_ordning_steg3_284.py         |  31 ++-
 tests/test_steg1_353.py                 |   8 +-
 12 files changed, 813 insertions(+), 208 deletions(-)
```

Nyckelord: KARTA.

## ED — liten r\u00e4ttning fr\u00e5n 353 (BADGE)

Status: OK

`static/index.html` utanp\u00e5liggande-rad: inline `style`-attribut ersatta av klassen `check-row-soon`; badgen `Kommer snart` flyttad in i textkolumnen (eget blockelement under rubriken) s\u00e5 iPhone 390 visar rubriken `Ny utanp\u00e5liggande skorsten` hel. `static/css/main.css` har nu:

```
.check-row-soon { pointer-events: none; cursor: default; background: var(--disabled-bg); border-color: var(--border); flex-wrap: wrap; }
.check-row-soon .check-row-text { color: var(--disabled-text); }
.check-row-soon .cat-soon { position: static; display: inline-block; margin-top: 6px; }
```

Lagt till `#eld-map` i `.rv-map`-reglerna (`#rv-map, #kb-map, #eld-map { height: 340px; ... }` + `.rv-map-gra` ocks\u00e5 f\u00f6r `#eld-map`).

Bild `rokkanal_badge_iphone.png` oppnad med Read: raden visas gr\u00e5ad med rubriken `Ny utanp\u00e5liggande skorsten` hel + undertexten `Skorstenen monteras p\u00e5 fasaden - kan kr\u00e4va bygglov inom detaljplan` + badgen `KOMMER SNART` som egen rad under texten.

Nyckelord: BADGE.

## EE — tester, e2e och bilder (BILDER)

Status: OK

Full k\u00f6rning av ber\u00f6rda testfiler (lokal server, standardmilj\u00f6):

```
157 passed, 3 skipped, 1 warning in 562.87s (0:09:22)
```

Nya `tests/test_karta_steg1_354.py` (10 tester). Till\u00e5tna test\u00e4ndringar: `test_byggval_272.py` (vi lemnar `_rvFitta` i den gamla `initMap`), `test_ordning_steg3_284.py` (byggval borta ur eldp3, `#eld-map`/`#eld-sel-bldg-card` ligger i eldp1), `test_steg1_353.py` (s\u00f6ker v\u00e4ntar p\u00e5 `eld-steg1-efter-sok`), `test_frontend_eldstad_behavior.py` (`_visa_eldp1` avt\u00e4cker `#eld-steg1-efter-sok`; `test_a7_0115` klickar byggnad + N\u00e4sta efter s\u00f6k).

Bilder i `output/e2e_354/` via `bilder.py` (mockar Leaflet, blockerar unpkg.com). Alla oppnade med Read och verifierade:

```
output/e2e_354/steg1_fore_sok_iphone.png (38 318 B)
output/e2e_354/steg1_karta_iphone.png (93 646 B)
output/e2e_354/steg1_karta_dator.png (108 387 B)
output/e2e_354/steg1_fel_ingen_byggnad_iphone.png (62 240 B)
output/e2e_354/steg3_iphone.png (46 248 B)
output/e2e_354/rokkanal_badge_iphone.png (48 028 B)
output/e2e_354/rivning_steg2_iphone.png (46 550 B)
output/e2e_354/handlingar_0160.png (103 914 B)
output/e2e_354/handlingar_0188.png (103 914 B)
BILDER OK
```

Kundfl\u00f6de lokalt (KUNDFLODE=1) via `output/e2e_354/kundflode.py` som anv\u00e4nder `_fyll_eldstad` fr\u00e5n `scripts/e2e_prod.py` men mockar Leaflet + blockerar unpkg.com:

```
0160: run_id=eldstad_taby_lahall_12_9_ea7e5f07 doc_items=6
0188: run_id=eldstad_norrtalje_marum_8_32_db86f2d5 doc_items=6
KUNDFLODE OK
```

Bada n\u00e5r Handlingar med dokumentlistan (6 rader). Fastighet, Uppgifter, Planritning, Fasad, Handlingar klickade i tur och ordning som i e2e_prod.py.

Fallna kommandon under sessionen (f\u00f6rsta f\u00f6rs\u00f6k innan t\u00e4nkta justeringar; alla \u00e5tg\u00e4rdade i efterf\u00f6ljande k\u00f6rningar):

- `2026-11-01T10:42:18Z` pytest tests/test_karta_steg1_354.py (f\u00f6rsta skiss, event loop closed; omstrukturerat att varje test k\u00f6r eget `with sync_playwright()`)
- `2026-11-01T10:44:57Z` pytest tests/test_karta_steg1_354.py (eldInitCanvas saknade kall innan eldPlacement sattes; r\u00e4ttat)
- `2026-11-01T10:48:37Z` pytest flera testfiler (ett testfel med `rvLayers.halo` saknad i refaktorerad map.js)
- `2026-11-01T10:52:44Z` pytest tests/test_rivning_karta_*.py (samma fel)
- `2026-11-01T10:57:23Z` pytest 354+byggval+ordning (en test\u00e4ndring kvar om `subId: 'sbc-sub'`; r\u00e4ttat)
- `2026-11-01T11:17:30Z` bilder.py (unpkg.com oatkomligt; lagt till L-mock + routing)
- `2026-11-01T11:18:40Z` python3 -c testning av L (networkidle timeout mot unpkg.com)
- `2026-11-01T11:19:29Z` python3 -c testning (wait_until=load mot unpkg.com)
- `2026-11-01T11:23:39Z` scripts/e2e_prod.py (wait_for_load_state networkidle timeout mot unpkg.com; l\u00f6ste det med kundflode.py-omslag)
- `2026-11-01T11:24:41Z` python3 -c testning (load timeout)
- `2026-11-01T11:30:36Z` lsof -i :8000 (ingen tr\u00e4ff n\u00e4r porten var fri; grep-utan-match returnerar exit=1 \u00e4r f\u00f6rv\u00e4ntat)

Nyckelord: BILDER.

## EF — avslut (granska)

Status: OK

STATUS.md 354 \u00f6verst; session 351 flyttad till `docs/status_arkiv.md`. `Senast uppdaterad: 2026-11-01 (session 354)`.

```
STATUS.md: 18871 B
docs/status_arkiv.md: nu med session 351 \u00f6verst (f\u00f6re 350)
```

Commit och push:

```
69833c5 feat(session354): byggnadsval med karta i steg 1
To https://github.com/MaxWallin/StartKlart.git
   a7e6577..69833c5  main -> main
```

Server stoppad:

```
stoppad
```

`python3 scripts/spegla_docs.py`:

```
Speglat 36 filer till /Users/max/StartKlart/output/docs
```

`python3 scripts/granska.py --session 354 --bas a7e6577457b1f4e9db9ad605f8549d0d96cc7375`:

```
SKREV /Users/max/StartKlart/output/granskning/354.md
```

VPS: ej kontrollerad.

Nyckelord: granska.

## HEAD

```
HEAD lokalt: 69833c534ec0d24c69cd5a8c6792d1764e7d25a2
origin/main: 69833c534ec0d24c69cd5a8c6792d1764e7d25a2
VPS: ej kontrollerad
```

## F\u00f6rslag

- Punkt 6+7+10 (session C, canvas-interaktioner) kan k\u00f6ras n\u00e4st - samma spec-grupp som 354 (dra inte f\u00f6rbi innerlinjen, pilar till n\u00e4rmaste v\u00e4ggar, klick-zoom p\u00e5 placerad eldstad). Nytta: enkel UX-f\u00f6rb\u00e4ttring i steg 3. Risk: liten.
- Rivningens `initMap` och eldstadens `eldInitMap` dubblerar ca 70 rader; en sen refaktor till en gemensam `_bkInit(cfg)` sparar underh\u00e5ll men kr\u00e4ver att 4-5 teströd text uppdateras (ej till\u00e5tet denna session). Nytta: mindre duplikat. Risk: kaskad genom test_rivning_karta_236/238, test_karta_byggnader_255, test_gra_karta_263.
- Scripts/e2e_prod.py skulle m\u00e5 bra av en `--local` flagga som mockar Leaflet + blockerar unpkg.com. Idag kr\u00e4vs kopia under `output/e2e_354/` f\u00f6r lokal k\u00f6rning. Nytta: en runner i st\u00e4llet f\u00f6r tv\u00e5. Risk: liten.
