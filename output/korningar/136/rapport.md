# AVSLUTSRAPPORT — Session 136

## AD1 — baslinje
Status: OK

```
BASLINJE OK
db0d9e7 docs: uppdatera CLAUDE.md och STATUS.md
f9a254e feat(fasadritning-steg2): bildkort for takform och tre matt i KUNDFLODE=1
2d87603 docs: uppdatera CLAUDE.md och STATUS.md
```

## AD2 — takformsbilderna
Status: OK

Rotorsak: FastAPI-mountet `app.mount('/', StaticFiles(directory=static), ...)` matchade bara filer direkt under `static/` — `/static/img/takform/sadeltak.svg` sökte efter `static/static/img/takform/sadeltak.svg`.

```
# HTTP-status fore fix
HTTP/1.1 404 Not Found
server: uvicorn
content-length: 22
content-type: application/json

# HTTP-status efter fix (ny mount '/static')
HTTP/1.1 200 OK
server: uvicorn
content-type: image/svg+xml
content-length: 8724
```

Fix: ny rad `app.mount('/static', StaticFiles(directory=_STATIC_DIR), name='static_prefix')` i `startklart/server.py` fore catch-all-mountet. Alla fyra SVG-filer i `static/img/takform/` innehaller en c2pa-metadatablock (kopia fran `output/spec/134_takform/`) men polygonerna renderas som vanligt.

```
# Playwright-test naturalWidth > 0 for alla fyra kort
test_ad2_takform_bilder_laddas PASSED
```

Visuell bekraftelse av `output/e2e_136/0160/steg2_1280.png` och `steg2_390.png` oppnade med Read: alla fyra kort (Sadeltak markerad, Pulpettak, Valmat tak, Platt tak) visar hus-SVG korrekt i bade 1280 och 390.

## AD3 — mobilbredd
Status: OK

Rotorsak: `.seg` hade `display:flex` utan radbrytning, 10 knappar + `Annat` passade inte i 390 px (overflow: hidden klippte sista knappen).

Fix i `static/css/main.css` `@media (max-width: 390px)`:
```
.seg { flex-wrap: wrap; gap:6px; border:none; overflow:visible; }
.seg-btn { flex: 0 0 calc((100% - 24px) / 5); border: 1.5px solid var(--border); border-radius: var(--r-sm); padding: 8px 4px; }
```

```
# Playwright-test: document.documentElement.scrollWidth <= 390 i bade KUNDFLODE=1 och =0
test_ad3_mobilbredd_390_scrollwidth PASSED
```

Visuell bekraftelse i `output/e2e_136/0160/steg2_390.png` (oppnad med Read): rokrordiameter-knappraden visar 5 knappar per rad (100, 110, 120, 125, 130) + (150, 160, 180, 200, Annat), ingen overflow.

## AD4 — kommunnamnet
Status: OK

Ny gemensam tabell `_KOMMUN_FULLT_NAMN` + funktion `kommunnamn_fullt(kn)` i `startklart/utils/beteckning.py`:

```
_KOMMUN_FULLT_NAMN = {
    'taby': 'Taby kommun',
    'norrtalje': 'Norrtalje kommun',
    'vallentuna': 'Vallentuna kommun',
    'osteraker': 'Osterakers kommun',
    'danderyd': 'Danderyds kommun',
}
```

Infort pa tva stallen (en tabell, ingen kopia):
- `startklart/generators/fasadritning.py:_rita_huvud` kallar `kommunnamn_fullt(kn)` istallet for `'%s kommun' % kn`.
- `startklart/generators/kundguide.py:_undertext` kallar samma funktion.

```
# pytest for alla fem kommuner
test_ad4_kommunnamn_fem_kommuner PASSED
test_ad4_fasadritning_danderyd_osteraker_ratt PASSED

# fasad_kommun.txt ur zip (pdftotext kommun-rad)
0160: Taby kommun
0162: Danderyds kommun
```

## AD5 — skorstenens lage och utanpaliggande skorsten
Status: OK

a) Skorstenen folj eldstadens placering via existerande `fasad_geometri.py:skorsten_lage(polygon, placement)`. Nu ocksa exponerat i meta (fil `fasadritning_meta.json` i projektmappen) och i returvardet fran `rita_fasadritning`:

```
# 0160 default (klick center): skorsten_x_m=6.16, skorsten_y_m=4.16
# 0160 horn (klick narmare hornet, placement_x/y satta via JS):
   skorsten_x_m=10.27, skorsten_y_m=8.36
```

b) Ny `fasad_geometri.py:utanpaliggande_lage(polygon, placement)` valjer narmsta vagg (gav_a/gav_b/lang_a/lang_b) och projicerar placement 0,5 m utanfor den vaggen. `routes/eldstad.py` kallar den nar `rokkanal_typ=='utanpaliggande'`. `_rita_vy_langsida` och `_rita_vy_gavel` ritar skorstenen fran marken (`sk_bot=0`) och vid vaggens edge (x=0 eller x=langd/bredd beroende pa narmsta vagg). Planskissen visar den svarta kvadraten utanfor polygonen.

```
# fasadritning_meta.json for 0160_utanp
skorsten_x_m=6.16, skorsten_y_m=-0.5, rokkanal_typ=utanpaliggande, utanpa_nearest=lang_a

# pytest
test_ad5a_meta_skorsten_folj_eldstad_olika_placement PASSED
test_ad5b_utanpaliggande_lage_pa_narmsta_vagg PASSED
test_ad5b_fasadritning_utanpaliggande_i_meta PASSED
```

Visuell bekraftelse av `output/e2e_136/0160_utanp/fasadritning.png` (oppnad med Read): skorstenen gar fran marken upp till `sk_topp` lings vanstra kanten i gavelvyn, vid eldstadens x i langsidvyn; planskissens svarta kvadrat ligger utanfor polygonen till hoger.

Visuell bekraftelse av `output/e2e_136/0160_horn/fasadritning.png`: skorstenen flyttad till hoger i bada vyer (jamfort med 0160 default dar den ar centrerad), planskissens kvadrat ligger i polygonens vanstra underkant.

## AD6 — riktig korning
Status: OK

`scripts/e2e_136.py` (kopia av e2e_135 + variantstod). Server startad med `KUNDFLODE=1`. Fyra korningar till `output/e2e_136/<ut_namn>/`:

```
0160 OK run_id=eldstad_taby_lahall_12_9_67f29aee
0162 OK run_id=eldstad_danderyd_menja_6_58e77a38
0160 OK run_id=eldstad_taby_lahall_12_9_590bc50c   (horn)
0160 OK run_id=eldstad_taby_lahall_12_9_4686e2cd   (utanp)
```

```
# resultatsida_text.txt (alla fyra lika)
MARKE: 5 handlingar klara
DOC_LIST: Situationsplan, Planritning, Fasadritning, Prestandadeklaration eldstad, Kontrollplan, Kundguide

# zip.txt 0160
   49974  kundguide.pdf
 1077487  1_Situationsplan.pdf
   13847  2_Planritning.pdf
   15435  3_Fasadritning.pdf
  537334  4_Prestandadeklaration_eldstad.pdf
    2779  5_Kontrollplan.pdf

# fasad_kommun.txt
0160: Taby kommun
0160_horn: Taby kommun
0160_utanp: Taby kommun
0162: Danderyds kommun
```

Alla PNG oppnade med Read och beskrivna under AD2, AD3, AD5. Server stoppad efter e2e-korningen.

## AD7 — svit, dokument, commits, granskning
Status: OK

Server startad i standardmiljo. Hela sviten:

```
2076 passed, 1 skipped, 38 warnings in 584.49s (0:09:44)
```

Neon-vakt, pilotklart, personnummer och integritet:

```
grep -c 'ANVAND INTE PRODUKTIONS-DB UNDER TESTER' logs/k.log  -> 0 (ej traffar)
pilotklart.py  -> Totalt: 5/5 PASS
sok_personnummer.py  -> Inga personnummer hittade.
kontrollera_integritet.py  -> RESULTAT: OK
```

Server stoppad. Docs: STATUS.md 18 656 bytes (session 136 overst, 133 flyttad till `docs/status_arkiv.md`), `docs/ref/frontend.md` har nytt avsnitt om 136-fixarna, `docs/ref/fasadritning_utredning.md` har avsnitt "Skorstenens lage och utanpaliggande skorsten, session 136", `docs/ref/tester.md` har rad for `test_ad_fasad_136.py` (7 tester). CLAUDE.md 29 780 bytes.

Commits + push (koden fore docs):
```
1394740 feat(fasadritning-steg2): takformsbilder, mobilbredd, kommunnamn, skorsten foljer eldstad och utanpaliggande
b845f02 docs: uppdatera CLAUDE.md och STATUS.md
```

```
# git status --short efter push
(tomt)

# spegla_docs
Speglat 26 filer till /Users/max/StartKlart/output/docs

# granska.py
SKREV /Users/max/StartKlart/output/granskning/136.md
```

Fallna kommandon i `output/granskning/136.md` (alla tidsstamplar redovisas):
- 2026-10-13T10:19:23Z `ls static/img/takform/ static/static/img/takform/` — forsta diagnos (dubbel-static-mapp saknas, forvantat).
- 2026-10-13T10:19:51Z `grep -rn 'href="/' static/index.html` — ingen traff.
- 2026-10-13T10:22:36Z `grep -rn "' kommun"...kundguide_layout.py` — ingen traff.
- 2026-10-13T10:33:34Z `pytest tests/test_ad_fasad_136.py` — forsta korningen innan validator-fix fallerade med utanpaliggande-sx utanfor byggnaden.
- 2026-10-13T10:33:54Z `pytest ...` — delvis test-svit med samma fel.
- 2026-10-13T10:35:58Z `wait %+` — scripts/k.sh skal utan jobbkontroll, inte fatal.
- 2026-10-13T10:38:33Z `python3 -c "import pypdfium2; print(pypdfium2.__version__)"` — modulen saknar `__version__` men ar installerad.
- 2026-10-13T10:40:56Z `sleep 60` — foljd av pytest-timeout (horn-varianten saknade placement-fallback innan fix).
- 2026-10-13T10:50:22Z `grep -c '^## .Session' STATUS.md` — fel regex (letade .Session).
- 2026-10-13T10:56:39Z `grep -c 'ANVAND INTE PRODUKTIONS-DB UNDER TESTER' logs/k.log` — exit=1 betyder noll traffar (korrekt resultat).

```
# tester-skipp
2 skipped (bara test_ad_fasad_136, utan server/playwright-skip)
1 skipped (hel svit)
```

```
# port 8000
FRI 8000
```

## Forslag
- 0160_horn:s skorsten hamnar vid `(10.27, 8.36)` som ar precis vid takkanten; i gavelvyn ser skorsten-foten ut att skara takfallet nara ytterkanten. Overvag att klippa `sk_bot` nar skorstenen hamnar <0,3 m fran takkanten (sadeltak/valmat).
- `pypdfium2`-renderingen av fasadritning.pdf till PNG ger ~90 kB bilder. Overvag att alltid spara en PNG av fasadritningen i projektmappen (inte bara i e2e) sa att resultatsidan kan visa en forhandsvisning utan att kunden maste ladda ned PDF:en.
- `_KOMMUN_FULLT_NAMN` tacker idag bara de fem pilotkommunerna. Nar listan vaxer, overvag att generera den fran `data/byggr/<kod>.json` sa att en ny kommun inte missas.

## HEAD lokalt / origin / VPS
```
HEAD lokalt: b845f028faa0bba466596b629fcb63b4e53c3e81
origin/main: b845f028faa0bba466596b629fcb63b4e53c3e81
VPS: e0afc27 (oforandrad; ingen deploy i session 136)
```
