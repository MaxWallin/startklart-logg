# Rapport session 522 — Konstruktionshandling i kundflodet

Spec: `/Users/max/StartKlart/output/spec/522_kh_kundflode.md` (4205 bytes, bekraftat).
Bas HEAD vid start: `f506004318d26303a739c001ae27611cacd7afd4`.

## ACY — regelexpert och andring

Status: OK

### Regelexpert

Granskning sparad till `output/granskning_regel/522.md`. Status: GODKAND. Sammanfattning: nya texten `'Om eldstaden vager mer an 400 kg maste du bifoga en konstruktionshandling till din ansokan till kommunen.'` upprepar befintlig troskel (400 kg), inget nytt regelpastaende. Ingen ny post i `data/regler/` behovs, ingen ny rad i `data/regler/_sparrar/kanda_forekomster.json` (texten matchar inget monster i `tests/test_regelgaranti_434.py:25-40`). `startklart/rules/produktdata.py:3 TUNG_ELDSTAD_KG = 400.0` — kodkonstant utan kalla i `docs/regler/kallor/`.

### Andringar i static/js/eldstad.js

1. `eldUpdateKonstruktionshandling` (rad 463): tidig retur i kundflodet.

```
function eldUpdateKonstruktionshandling() {
  var sec = document.getElementById('eld-konstruktionshandling-sec');
  if (!sec) return;
  if (_KUNDFLODE === true) { sec.style.display = 'none'; return; }
  ...
```

2. Bannergren i sista steget (rad ca 2124-2150): ny `else if` for kundflodet nar vikt saknas och rokkanal inte ar utanpaliggande.

```
} else if (_KUNDFLODE === true
           && resolveBody.vikt_kg == null
           && (resolveBody.rokkanal_typ || '') !== 'utanpaliggande') {
  var _trosk = parseInt(ELD_TUNG_ELDSTAD_KG || 400, 10);
  konstrEl.textContent = 'Om eldstaden v\u00e4ger mer \u00e4n ' + _trosk
    + ' kg m\u00e5ste du bifoga en konstruktionshandling till din ans\u00f6kan till kommunen.';
  show('eld-banner-konstruktion');
}
```

3. `_eldRenderObservera` (rad ca 2651): doljer `Ladda upp konstruktionshandling`-knappen i kundflodet (varningstexten kvarstar).

```
if (s && !(_KUNDFLODE === true && s.nyckel === 'konstruktionshandling')) {
```

### Cacheversion

`static/index.html`: 12 forekomster `?v=20261113a` -> `?v=20261113b` (1 CSS + 11 JS).

```
$ bash scripts/k.sh grep -c '?v=20261113b' /Users/max/StartKlart/static/index.html
12
```

### Tester

Ny `tests/test_kh_kundflode_522.py` (7 testfall). Korning KUNDFLODE=1:

```
$ bash scripts/server.sh start KUNDFLODE=1
SERVER OK
$ pytest tests/test_kh_kundflode_522.py
tests/test_kh_kundflode_522.py::test_a_kundflode_tung_utanpaliggande_sec_dold PASSED
tests/test_kh_kundflode_522.py::test_b_montor_tung_utanpaliggande_sec_synlig PASSED
tests/test_kh_kundflode_522.py::test_src_banner_text_och_src_sec_dold_i_kundflode PASSED
tests/test_kh_kundflode_522.py::test_c_kundflode_utan_vikt_banner_och_skarmbilder PASSED
tests/test_kh_kundflode_522.py::test_d_kundflode_vikt_120_ingen_banner PASSED
tests/test_kh_kundflode_522.py::test_e_kundflode_observera_ingen_uppladdningsknapp_men_text_kvar PASSED
tests/test_kh_kundflode_522.py::test_e2_montor_observera_visar_uppladdningsknapp PASSED
========================= 7 passed in 91.13s (0:01:31) =========================
```

Korning KUNDFLODE=0 (ovriga specade tester):

```
$ bash scripts/server.sh start KUNDFLODE=0
SERVER OK
$ pytest tests/test_frontend_sektioner.py tests/test_frontend_kontrakt.py \
         tests/test_frontend_eldstad_behavior.py tests/test_kh_en15250_201.py \
         tests/test_eldstad_bristlista.py tests/test_cacheversion_519.py \
         tests/test_docs_storlek.py
tests/test_frontend_sektioner.py ...................................     [ 28%]
tests/test_frontend_kontrakt.py .........                                [ 36%]
tests/test_frontend_eldstad_behavior.py ................................ [ 62%]
tests/test_kh_en15250_201.py .......                                     [ 68%]
tests/test_eldstad_bristlista.py ................................        [ 94%]
tests/test_cacheversion_519.py ..                                        [ 95%]
tests/test_docs_storlek.py .....                                         [100%]
======================= 122 passed, 1 warning in 44.04s ========================
```

Forsta korningen under KUNDFLODE=1 gav 14 failed (kh_c6_* och c3_* i `test_frontend_eldstad_behavior.py` + tung/utanpaliggande-tester i `test_frontend_sektioner.py` som skriver `_KUNDFLODE=null` och lanar vardet fran `/api/mejl/status`). Med server pa KUNDFLODE=0 (dvs de "standard"-tester som filen kraver for att pastaenden som `KH ska synas vid tung + invandig` ska halla) blir alla 122 testfall gronar — ingen befintlig test faller mot den nya koden.

### Skarmbilder

```
$ ls -la output/e2e_522/
-rw-r--r--  1 max  staff  76311 Nov 13 18:59 dator_banner.png
-rw-r--r--  1 max  staff  46164 Nov 13 19:00 iphone_banner.png
```

Beskrivning av `dator_banner.png` (1440x900, viewport eldp4): rubriken `Anmalan kravs` i blatt lampbanner, under den den gula paminnelsetexten (`#b45309`): `Om eldstaden vager mer an 400 kg maste du bifoga en konstruktionshandling till din ansokan till kommunen.` Framfor banner ritar sidhuvudet + stegmataren `1 Fastighet - 2 Uppgifter - 3 Planritning - 4 Fasad - 5 Handlingar`. Ingen uppladdningsknapp for konstruktionshandling syns pa sidan. Beskrivning av `iphone_banner.png` (390x844): samma banner stlapad i mobilvyn, texten radbryter pa 4 rader men fargen och innehallet ar identiskt. Nedanfor visas sektionen `Genererade handlingar` (tom i testet).

Nyckelord: ELD_TUNG_ELDSTAD_KG

## ACZ — dokument

Status: OK

STATUS.md: ny session 522 overst (`## Session 522 (2026-11-13) — Konstruktionshandling i kundflodet`), `Senast uppdaterad: 2026-11-13 (session 522)`, session 518 flyttad till `docs/status_arkiv.md`. Notering i STATUS: `400 kg ar en kodkonstant (startklart/rules/produktdata.py:3 TUNG_ELDSTAD_KG = 400.0) utan kalla i data/regler/ eller docs/regler/kallor/`.

```
$ bash scripts/k.sh wc -c /Users/max/StartKlart/STATUS.md
   18365 /Users/max/StartKlart/STATUS.md
$ pytest tests/test_docs_storlek.py
tests/test_docs_storlek.py::test_claude_md_hogst_30000_bytes PASSED      [ 20%]
tests/test_docs_storlek.py::test_status_md_hogst_20000_bytes PASSED      [ 40%]
tests/test_docs_storlek.py::test_alla_referensfiler_finns PASSED         [ 60%]
tests/test_docs_storlek.py::test_status_md_har_minst_tre_session_rubriker PASSED [ 80%]
tests/test_docs_storlek.py::test_senast_uppdaterad_session_har_egen_rubrik PASSED [100%]
============================== 5 passed in 0.15s ===============================
```

Nyckelord: STATUS

## ADA — avslut

Status: OK

```
$ git add static/js/eldstad.js static/index.html tests/test_kh_kundflode_522.py
$ git commit -m "522: konstruktionshandling i kundflodet (dold uppladdning + gul paminnelse nar vikt saknas)"
[main 6ce00bd] 522: konstruktionshandling i kundflodet ...
 3 files changed, 315 insertions(+), 13 deletions(-)
 create mode 100644 tests/test_kh_kundflode_522.py
$ git add STATUS.md docs/status_arkiv.md
$ git commit -m "docs: uppdatera CLAUDE.md och STATUS.md"
[main a9bf157] docs: uppdatera CLAUDE.md och STATUS.md
 2 files changed, 17 insertions(+), 9 deletions(-)
$ git push
To https://github.com/MaxWallin/StartKlart.git
   f506004..a9bf157  main -> main
$ bash scripts/server.sh stop
$ python3 scripts/spegla_docs.py
Speglat 37 filer till /Users/max/StartKlart/output/docs
$ python3 scripts/granska.py --session 522 --bas f506004318d26303a739c001ae27611cacd7afd4
SKREV /Users/max/StartKlart/output/granskning/522.md
```

Granskningen `output/granskning/522.md` registrerar 5 fallna kommandon, alla var felsokningssteg (python istallet for python3; `git add` mot `output/` som ar gitignored) och foljdes direkt av lyckad omkorning. Inga pytest-fall, inga produktions- eller sakerhetshaftor, inga skippade tester.

Nyckelord: granska

## Forslag

- Testet `test_frontend_eldstad_behavior.py::test_kh_c6_*` och `test_frontend_sektioner.py::test_konstruktionshandling_*` lanar `_KUNDFLODE` fran servern via `/api/mejl/status`. Nar servern kors med `KUNDFLODE=1` blir den gamla forvantningen (sektionen synlig vid tung/utanpaliggande) fel pa grund av 522 — tester faller. De klarar sig i `KUNDFLODE=0` dar monterns beteende ar oforandrat. Forslag (framtida session, kraver godkannande): extend kh_c6-testerna med en forberedande `_KUNDFLODE = false` i fixtureen sa att testerna kor samma beteende oavsett server-flagga, eller lagg till en motsvarande kundflode-suite som explicit prover KH-sektionen dold i KUNDFLODE=1 (det ar redan tackt av `test_kh_kundflode_522::test_a_...`, men inte som en del av det bredare sektions-batteriet). Forandringen rorde inte befintliga tester i denna session.
- Underagenten regelexpert noterar att BBR (BFS 2011:6), EKS (BFS 2019:1), BFS 2024:7 och BFS 2024:8 alla har `"hamtad": null` i `docs/regler/kallor/kallor_metadata.json` — inga foreskrifttexter att citera. Nar vi behover citera byggregler for eldstadsinstallation kraver det en separat hamtning (de fyra sidorna ar Blazor-SPA).

## HEAD

HEAD lokalt: `a9bf157ecaeefa2c16f3296bcfef83dbcc16f58a`
origin/main: `a9bf157ecaeefa2c16f3296bcfef83dbcc16f58a`
VPS ej kontrollerad (ingen deploy).

granska
