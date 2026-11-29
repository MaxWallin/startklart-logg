# AVSLUTSRAPPORT — Session 375

## HA — KARTLAGGNING

Lokal server kord med KUNDFLODE=1. Bilder i output/kartlaggning_375/ (forstasida_dator_1280.png, forstasida_iphone_390.png, steg2_kundflode_fullpage.png, steg3_dator_1440_full.png, steg3_iphone_zoomad_full.png) oppnade med Read och beskrivna i resultatfilen. Kartlaggning per punkt skriven till output/spec/375_kartlaggning_resultat.md (15621 B) med tabeller fil|rad|typ a/b/c|vad som maste andras, samt fem byggsessioner 376-380 med raden `Tillatna testandringar: ...` per session. KARTLAGGNING.

Vad som syns i bilderna:
- forstasida_dator_1280.png + forstasida_iphone_390.png: fyra wp-step i stegmataren (Fastighet, Uppgifter, Planritning, Handlingar). Fasadritning saknas.
- steg2_kundflode_fullpage.png: wiz-card med rubriken FASTIGHET innehaller ingen synlig text (eld-fastighet-summary ar tom p-tag innan steg 1 kort). Atgard (overst), Eldstad under, Rokkanal, Entreprenor (bara Foretagsnamn pga KUNDFLODE=1).
- steg3_dator_1440_full.png: canvas 560x400 pa dator; byggnad 10x8 m fyller mitten; eldstadens flamma syns centrerad som liten orange ruta med pil-etiketter 3,6 m. Ingen zoom aktiv.
- steg3_iphone_zoomad_full.png: mobilzoom aktiv (klick pa eldstad); byggnad zoomar till ~2 m halv radie runt placering; A i overre vanstra hornet av det lila (markerade) omradet; 'Zooma ut'-knapp synlig.

Rakommandon per punkt:
- Punkt 1: stegmataren i `static/index.html:429-439` (`eld-step4-wrap` + `eldlinef` har `display:none`); synkas via `static/js/wizard.js:57-66` + `68-118`; styrs av `eldFasadStegAktivt` i `static/js/eldstad.js:2096-2103`. Testerna som matcher dagens 4-steg: `tests/test_stegmatare_rokkanal.py` + `tests/test_fasad_forhandsvisning.py` + `scripts/snapshot_161.py`.
- Punkt 2: wiz-card i `static/index.html:544-548`; JS som fyller summary i `static/js/eldstad.js:352-360`; display-only element (`<p id='eld-fastighet-summary'>`). Inga handlingar/mejl/guide-field. Tester som laser summaryn: `tests/test_nummerfalt_347.py:206,231`.
- Punkt 3: overlay-A i `static/js/eldstad.js:1748-1749`; zq-badge + fraga i `static/js/eldstad.js:880-882`; CSS i `static/css/main.css:249,255`; PDF-A i `startklart/generators/planritning_inomhus.py:707-717` (hjalpare `_bokstav_a_pos` rad 519-547 blir dod kod). Tester: `tests/test_pdf_layout_370.py:150-168` (A inom inre polygonen + omrade A), `tests/test_stavning_steg3_333.py:103`, `tests/test_innervagg_356.py:1,75,94`, `tests/test_placering_zoner_ui_319.py:3,117`, `tests/test_iphone_steg3_329.py:4,103,118`, `tests/test_rattning_320.py:126,156`, `tests/test_etiketter_overlapp_362.py:86`, `tests/test_steg3_dator_overlay_368.py:102`, `tests/test_mobilzoom_331.py:118`.
- Punkt 4: zoom-gate i `static/js/eldstad.js:538-540,555-574,657-658`; CSS-container `.floorplan-wrap max-width 560px` i `static/css/main.css:246`. Tester: `tests/test_mobilzoom_331.py` (hela testet) + `tests/test_steg3_355.py:139`.

Resultatfil klar:
```
$ bash scripts/k.sh wc -c output/spec/375_kartlaggning_resultat.md
   15621 output/spec/375_kartlaggning_resultat.md
```

Status: OK.

## HB — granska

STATUS.md 375 overst (`Senast uppdaterad: 2026-11-03 (session 375)`), session 372 flyttad till docs/status_arkiv.md (overst). test_docs_storlek passerar. Commit + push main. spegla_docs.py kord. granska.py --session 375 --bas 7adba7c25ceedab0e0ef6df2d7131869be84d7d6 → output/granskning/375.md. VPS: ej kontrollerad.

```
$ bash scripts/k.sh wc -c STATUS.md docs/status_arkiv.md
   15443 STATUS.md
  970886 docs/status_arkiv.md
  986329 total
```

```
$ bash scripts/k.sh python3 -m pytest tests/test_docs_storlek.py -q
.....                                                                    [100%]
5 passed in 0.11s
```

```
$ bash scripts/k.sh git commit -m "docs(session375): kartlaggning fyra justeringar"
[main 3bea080] docs(session375): kartlaggning fyra justeringar
 2 files changed, 23 insertions(+), 16 deletions(-)
```

```
$ bash scripts/k.sh git push origin main
To https://github.com/MaxWallin/StartKlart.git
   7adba7c..3bea080  main -> main
```

```
$ bash scripts/k.sh python3 scripts/spegla_docs.py
Speglat 36 filer till /Users/max/StartKlart/output/docs
```

```
$ bash scripts/k.sh python3 scripts/granska.py --session 375 --bas 7adba7c25ceedab0e0ef6df2d7131869be84d7d6
SKREV /Users/max/StartKlart/output/granskning/375.md
```

```
$ bash scripts/k.sh bash scripts/server.sh status
stoppad
```

Fallna kommandon (ur output/granskning/375.md):
- 2026-11-03T15:52:46Z  exit=1  `python3 -c from startklart.pilotkod_store import skapa_kod; print(skapa_kod('kartlagg','test',None))` — fel funktionsnamn, rattade till `lagg_till(normalisera(...))` i nasta anrop.
- 2026-11-03T16:03:56Z  exit=1  `git add STATUS.md docs/status_arkiv.md output/spec/375_kartlaggning_resultat.md` — output/ ar gitignored, upprepat utan output-filen (resultatfilen bor under output/ enligt spec och ska inte committas).

granska. Status: OK.

## Forslag

- Flytta e2e-prod-skripten (output/e2e_prod_NNN/) och kartlaggningsbilder till en separat ignore-mapp som accepterar `git add` for andra artefakter, sa att man inte faller pa `git add` med en output-fil som ar gitignored. Nytta: avlagsnar en vanlig fallnad-rad ur granska. Risk: inga.
- Lagg till en `scripts/pilot_test_cookie.sh`-wrapper som skapar en pilot-kod + skickar POST + skriver cookien pa stdout. Nytta: slipper ad-hoc python-import som bara funkar nar funktionsnamn traffas; snabbare att komma igang med lokal server. Risk: ny fil kraver underhall.
- Innan Max godkanner punkt 1 (Fasadritning alltid synlig i stegmataren): bekrafta om KUNDFLODE=0-fallet (`test_kundflode_0_visar_fyra_steg_och_fasad_dolt` i `tests/test_fasad_forhandsvisning.py`) ocksa ska visa fem steg. Nytta: slipper en felskriven byggsession 377. Risk: ingen.

## HEAD lokalt / origin / VPS

- HEAD lokalt: 3bea08051fd1f104c85e09bebb67847df74f6332
- origin/main: 3bea08051fd1f104c85e09bebb67847df74f6332
- VPS: ej kontrollerad
