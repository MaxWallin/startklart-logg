# AVSLUTSRAPPORT — session 496

Spec: `output/spec/496_cc_klamp_not_under_nock.md` (4823 B).
Dagsession pa main, ingen deploy, inga mejl, inget mot produktionen.

## YP — samma cc i fasadsteget och PDF:en

Status: OK.

```
$ bash scripts/k.sh git switch main && bash scripts/k.sh git pull --ff-only && bash scripts/k.sh git rev-parse HEAD
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.
97a8a9d49be0a3418cde49bae821960f79c45fd5
```

Implementation: ny gemensam hjalpfunktion `_klampa_placement_till_inre(target_poly, placement_x, placement_y, eld_riktning_grad=None)` i `startklart/routes/eldstad.py`. Bygger `_local_poly` via `shapely.affinity.translate`, hamtar `auto_riktning_grad(_local_poly, px, py)` nar `eld_riktning_grad` ej skickats, kor `klampa_till_inre` och returnerar `(nx, ny, klampad)`. `api_generate_eldstad` ersatter raderna 840-858 med ett enda helper-anrop. `api_fasad_forhandsvisning` fick nytt form-falt `eld_riktning_grad: Optional[float] = Form(None)` och kallar samma helper innan `_bygg_fasad_dict`.

Nytt test `tests/test_cc_samma_ui_pdf_496.py` (TestClient, 2 tester):

```
$ bash scripts/k.sh python3 -m pytest tests/test_cc_samma_ui_pdf_496.py -v
tests/test_cc_samma_ui_pdf_496.py::test_cc_samma_nara_vaggen_ur_bada_routes PASSED
tests/test_cc_samma_ui_pdf_496.py::test_cc_samma_langt_fran_vaggen_ur_bada_routes PASSED
========================= 2 passed, 1 warning in 4.36s =========================
```

Samma polygon som `tests/test_skorsten_sida_484.py` (LAHALL 12:9). Nara ostra ytterväggen (local 10.34, 1.71): `klampad=True`; cc ur `/api/eldstad/fasad_forhandsvisning` matchar cc ur `_bygg_fasad_dict(klampad)` + `rita_fasadritning` (tolerans 0,01 m). Langt fran vaggen (local 5.3, 6.8): `klampad=False` och cc ar lika.

Nyckelord: klampa_till_inre.

## YQ — skorsten under nock: etikett + Not 1

Status: OK.

Implementation: `startklart/generators/fasadritning.py:_rita_matt_vy` (rad 234) ersatter 'Skorsten over nock -X,XX m' med 'Skorstenen under nock X,XX m (se not 1)' nar `sk_topp_m < nock_m`. Nya `_fmt_grader()` + `_bygg_not1_text(d, nock_m, sk_topp_m)` laser `_parametrar()` ur `startklart/rules/nvi3000.py` (tross 2,3 m och 25° ur `data/regler/skorstenshojd_nvi3000.json` — ingen hardkodning). Fall 1 ger None (ingen Not 1). Not 1-texten lagts sist i `sk_rader` nar `not utanpa and takform != 'platt'`.

Rendering fall 2 (Lahall 12:9 SO, taklutning 27°, cc 3,66 m, under nock 0,54 m):

```
Fasad mot öster (långsida) (A)
...
Skorstenens topp 4,38 m
Skorstenen under nock 0,54 m (se not 1)
...
Skorsten
Krav enligt NVI 3000 (fall 2): minst 1,2 m över taktäckningen
Avstånd cc skorsten–nock 3,66 m
Not 1: Skorstenen under nock 0,54 m. Tillåtet enligt branschstandard (NVI 3000, fall 2): avstånd skorsten–nock 3,66 m (minst 2,3 m) och taklutning 27° (över 25°) ger krav minst 1,2 m över taktäckningen.
```

Rendering fall 3 (samma men taklutning 20°, cc 3,66 m, under nock 0,24 m):

```
Not 1: Skorstenen under nock 0,24 m. Tillåtet enligt branschstandard (NVI 3000, fall 3): avstånd skorsten–nock 3,66 m (minst 2,3 m) och taklutning 20° (högst 25°) ger krav minst 1,0 m över taktäckningen.
```

Nytt test `tests/test_not_under_nock_496.py` (pymupdf, 5 tester):

```
$ bash scripts/k.sh python3 -m pytest tests/test_not_under_nock_496.py -v
tests/test_not_under_nock_496.py::test_fall2_lahall_27grad_har_etikett_och_not1 PASSED
tests/test_not_under_nock_496.py::test_fall3_lahall_20grad_har_etikett_och_not1 PASSED
tests/test_not_under_nock_496.py::test_fall1_nara_nock_har_inte_not1_och_har_over_nock PASSED
tests/test_not_under_nock_496.py::test_spans_inom_sidan_och_inga_overlap_fall2 PASSED
tests/test_not_under_nock_496.py::test_rendera_png_fall2_och_fall3 PASSED
========================= 5 passed, 5 warnings in 5.51s =========================
```

PNG 120 dpi till `output/korningar/496/fall2.png` + `fall3.png`. Fall 1 (12,4x8,7, placering mitt pa nocklinjen) oforandrat — ingen Not 1, 'Skorsten over nock' finns kvar. Spans inom sidan; etikettens bbox overlappar inga andra spans.

Regelexpertens granskning `output/granskning_regel/496.md`: utan anmarkning. 11 pastaenden verifierade mot `docs/regler/skorstenshojd_nvi3000.md:11-18` + `data/regler/skorstenshojd_nvi3000.json`. Trosklarna lases via `_parametrar()` — inga hardkodningar.

Testbatch enligt spec (nya + test_skorsten_sida_484 + test_steg4_rader_414 + test_frontend_kontrakt + test_samtidighet_476 + test_docs_storlek) mot lokal server `KUNDFLODE=1`:

```
================== 42 passed, 6 warnings in 107.34s (0:01:47) ==================
```

Nyckelord: Not 1.

## YR — avslut

Status: OK.

```
$ bash scripts/k.sh git add STATUS.md docs/status_arkiv.md startklart/generators/fasadritning.py startklart/routes/eldstad.py tests/test_cc_samma_ui_pdf_496.py tests/test_not_under_nock_496.py
$ bash scripts/k.sh git commit -m "samma cc i fasadsteg som i PDF + not for skorsten under nock (session 496)"
[main ab22cc1] samma cc i fasadsteg som i PDF + not for skorsten under nock (session 496)
 6 files changed, 307 insertions(+), 25 deletions(-)
$ bash scripts/k.sh git push origin main
   97a8a9d..ab22cc1  main -> main
$ bash scripts/k.sh python3 scripts/spegla_docs.py
Speglat 37 filer till /Users/max/StartKlart/output/docs
$ bash scripts/k.sh bash scripts/server.sh status
stoppad
$ bash scripts/k.sh python3 scripts/granska.py --session 496 --bas 97a8a9d49be0a3418cde49bae821960f79c45fd5
SKREV /Users/max/StartKlart/output/granskning/496.md
```

STATUS.md: ny rubrik '## Session 496 (2026-11-11) — Samma cc i fasadsteg och PDF + not for skorsten under nock' overst, 'Senast uppdaterad: 2026-11-11 (session 496)', 17800 B. Session 493 flyttad till `docs/status_arkiv.md` overst. `tests/test_docs_storlek.py`: `5 passed in 0.13s`.

granska.py:s rapport visar 2 fallna kommandon under sessionen, bagge forvantade:
- `python -c ...` (exit 127, `python: command not found` — anvande `python3` i efterfoljande kommandon).
- forsta `pytest tests/test_cc_samma_ui_pdf_496.py -x -v` (`1 failed` — placering (10.43, 1.60) var inte extremt nog for klamp; omjusterad till (10.34, 1.71) i nasta korning, sedan `2 passed`).

Inga produktionskommandon, ingen sakerhet, inga nya skipped. Nya testfiler kraver inte kundflodet (TestClient + direkt rita_fasadritning) — `scripts/svit_kundflode.txt` oforandrad.

Nyckelord: granska.

## Forslag

- Testet `test_cc_samma_...nara_vaggen_...` anvander lokala koordinater (10.34, 1.71) som ar funna via Python-scan mot LAHALL 12:9. Om polygonen nagon gang byts maste placeringen las om; ett test som skannar polygonens exteriors inre-bbox efter en sakert klampbar punkt skulle vara mer robust.
- `_klampa_placement_till_inre` lever i `startklart/routes/eldstad.py`. Om fler routes framover ska klampa (t.ex. en ny API) ar en enklare flytt till `startklart/rules/placering_zoner.py` (dar alla koordinattransformationer redan bor) rimlig.

## HEAD

- HEAD lokalt: `ab22cc13ee639a8be3fad266b319dcd8eaea32a6`
- origin/main: `ab22cc13ee639a8be3fad266b319dcd8eaea32a6`
- VPS: ej kontrollerad
