# Avslutsrapport session 495 — Kartlaggning cc-avstand fasadsteg vs PDF

Spec: `output/spec/495_kartlagg_cc_avstand_ui_pdf.md` (2913 B, kontrollerad via `bash scripts/k.sh wc -c`).

## YN — reproduktion och orsak

Status: OK.

```
bash scripts/k.sh git switch main
Already on 'main'
Your branch is up to date with 'origin/main'.

bash scripts/k.sh git pull --ff-only
Already up to date.

HEAD lokalt (fore andringar) = origin/main = 1b24eae5243ec0565aa9b15ee933c554aca873a4 (40 tecken)
```

Klienten raknar inget cc-varde sjalv: `static/js/eldstad.js:2383` skriver `g.avstand_cc_nock_m` ur `_eldFasadGenomforing`, som sattes av svaret pa `/api/eldstad/fasad_forhandsvisning` (`static/js/eldstad.js:2600-2603`). Bada endpointerna gar igenom samma raknare:
`startklart/routes/eldstad.py:_bygg_fasad_dict` (`startklart/routes/eldstad.py:308`) ->
`startklart/generators/fasadritning.py:rita_fasadritning` (`startklart/generators/fasadritning.py:822`) ->
`_berakna_nvi_info` (`startklart/generators/fasadritning.py:113`) ->
`startklart/rules/nvi3000.py:avstand_till_nock_m` (`startklart/rules/nvi3000.py:27`) som for sadeltak ar `abs(skorsten_y_m - bredd/2)`.

Skilnaden ligger i att `/api/generate/eldstad` (`startklart/routes/eldstad.py:852-858`) klampar placeringen mot inre linjen (`klampa_till_inre` i `startklart/rules/placering_zoner.py:409`, `INRE_LINJE_M=0,3`) **innan** `_bygg_fasad_dict` ropas, medan `/api/eldstad/fasad_forhandsvisning` (`startklart/routes/eldstad.py:1416-1420`) **inte** gor det.

Lokal reproduktion `output/kartlaggning_495/reproducera.py` (samma polygon som `tests/test_skorsten_sida_484.py:_LAHALL_SW`, ostligast inre punkt pa grov grid):

```
=== byggnad_matt ===
langd_m=12.40 bredd_m=8.70
UI placement (ostligast inre punkt, polygon-bound-lokalt) = (10.433, 1.595)

=== fasad_forhandsvisning: _bygg_fasad_dict indata ===
  langd_m=12.4
  bredd_m=8.7
  skorsten_x_m=12.32
  skorsten_y_m=0.17

=== /api/generate/eldstad: klampa_till_inre ===
  fore:  (10.433, 1.595)
  efter: (9.800, 2.109)
  klampad=True  riktning_grad=146.46860496117694  INRE_LINJE_M=0.3
  delta_x=-0.633  delta_y=0.514

=== /api/generate/eldstad: _bygg_fasad_dict indata (klampad) ===
  langd_m=12.4
  bredd_m=8.7
  skorsten_x_m=11.69
  skorsten_y_m=0.69

=== jamforelse ===
cc_ui (fasad_forhandsvisning) = 4.18 m
cc_pdf (/api/generate/eldstad) = 3.66 m
skillnad: 0.52 m
```

Produktionen (ur `output/e2e_prod_494/resultat.json`:`fasad_text`):

```
Avstand cc skorsten–nock 4,05 m  (UI)
```

Produktionen (ur `output/e2e_prod_494/paket.zip` -> `3_Fasadritning.pdf`, extraherad med pypdf av `output/kartlaggning_495/mat_pdf.py`):

```
Avstand cc skorsten–nock 3,75 m  (PDF)
PDF-text: cc=3,75 m
```

Tabell, falt | klient | server | skillnad | orsak med fil:rad:

| Falt | Kalla i klient | Kalla i server (UI, fasad_forhandsvisning) | Kalla i server (PDF, generate/eldstad) | Skillnad | Orsak |
| --- | --- | --- | --- | --- | --- |
| placement_x | `static/js/eldstad.js:2516` + `:2762` skickar `eldPlacement.x` | `startklart/routes/eldstad.py:1411` (satts som skickat) | `startklart/routes/eldstad.py:852-858` (klampat) | ca 0,63 m lokalt | `klampa_till_inre` |
| placement_y | `eldstad.js:2517` + `:2763` | `routes/eldstad.py:1412` | `routes/eldstad.py:852-858` (klampat) | ca 0,51 m lokalt | `klampa_till_inre` |
| skorsten_y_m | n/a (bara displayar) | `startklart/generators/fasad_geometri.py:82-89` (ur UI-placering) | samma kallfunktion men klampad placering | 0,17 vs 0,69 m lokalt | ur klampningen |
| avstand_cc_nock_m | laser `d.meta.avstand_cc_nock_m` (`eldstad.js:2603`) | `startklart/rules/nvi3000.py:37` -> `abs(0,17-4,35)`=4,18 lokalt / 4,05 i prod | `nvi3000.py:37` -> `abs(0,69-4,35)`=3,66 lokalt / 3,75 i prod | 0,52 m lokalt, 0,30 m i prod | olika `skorsten_y_m` in i samma formel |

Lokalt delta (0,52 m) och produktionens delta (0,30 m) kommer ur samma mekanism; magnituden beror pa hur djupt klampa_till_inre maste flytta punkten (olika pixelpunkter valdes).

## YO — forslag, avslut

Status: OK.

```
bash scripts/k.sh ls output/kartlaggning_495/
mat_pdf.py
reproducera.py
resultat.json
resultat.md
_pdf/
```

`output/kartlaggning_495/resultat.md` innehaller orsak, vilket varde som ar ratt enligt ritningens geometri (3,75 m matchar det ritade genom `_px/_py`, 4,05 m ar en punkt som aldrig ritas), forslag till rattning (en kalla for vardet: klampa `fasad_forhandsvisning` innan `_bygg_fasad_dict` sa att bada routes gar in i `rita_fasadritning` med identiska `skorsten_x_m/y_m`; nytt enhetstest som anropar bada endpointerna med samma polygon/placement och faller om cc skiljer >0,01 m) och beraknad storlek (6-8 rader i routen + ca 90 rader test). Inga andringar i `startklart/` eller `static/`.

```
bash scripts/k.sh wc -c STATUS.md CLAUDE.md
   17431 STATUS.md
    8607 CLAUDE.md

bash scripts/k.sh python3 -m pytest tests/test_docs_storlek.py -q
.....                                                                    [100%]
5 passed in 0.11s
```

STATUS.md oppnar nu med `## Session 495 (2026-11-11) — Kartlaggning cc-avstand fasadsteg vs PDF` under "Kommande utveckling"; `Senast uppdaterad: 2026-11-11 (session 495)`; session 492 flyttad till `docs/status_arkiv.md` som rubrik under toppraderna (overst i arkivet).

Commit + push main, `python3 scripts/spegla_docs.py`, `bash scripts/server.sh status`, `python3 scripts/granska.py --session 495 --bas 1b24eae5243ec0565aa9b15ee933c554aca873a4` — se avsnittet "Kommandorader i avslutet" nedan.

## HEAD lokalt / origin / VPS

```
bash scripts/k.sh git rev-parse HEAD
1b24eae5243ec0565aa9b15ee933c554aca873a4  (fore commit)

bash scripts/k.sh git rev-parse origin/main
1b24eae5243ec0565aa9b15ee933c554aca873a4  (fore push)
```

VPS: ej kontrollerad.

## Forslag

- Rattningen i spec-forslaget (klampa i `fasad_forhandsvisning`) ar inte en session 495-uppgift; den skulle krava en separat session med kodandring, test och Max-godkann innan deploy. En kundtextfraga: valja att ocksa dolja cc-raden i UI-steg 4 tills forhandsvisningen svarat, sa att en overgang mellan 4,05 m -> 3,75 m i korrigeringen inte synkar fram ett mellanvarde.
- Skorsten over nock -0,59 m i PDF:en (fall 2, mynningen under nocken) ar tillatet enligt regeln men kan vara forvirrande i UI. Beslut om text ligger hos Max.
