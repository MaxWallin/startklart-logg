# AVSLUTSRAPPORT — Session 352

Spec: `output/spec/352_kartlagg_tio_justeringar.md` (4817 B). Dagtidsession på main. Ingen kodändring. HEAD vid start = origin/main = `5c7e0439435b14d5280b4f57acacb3870799ad12`.

## DV — kartläggning

Kartläggning av Max tio justeringar genomförd på main.

```
$ bash scripts/k.sh wc -c /Users/max/StartKlart/output/spec/352_kartlagg_tio_justeringar.md
    4817 /Users/max/StartKlart/output/spec/352_kartlagg_tio_justeringar.md

$ bash scripts/k.sh git switch main
Already on 'main'
Your branch is up to date with 'origin/main'.

$ bash scripts/k.sh git pull --ff-only
Already up to date.

$ bash scripts/k.sh git rev-parse HEAD
5c7e0439435b14d5280b4f57acacb3870799ad12

$ bash scripts/k.sh git rev-parse origin/main
5c7e0439435b14d5280b4f57acacb3870799ad12

$ bash scripts/k.sh python3 scripts/baslinje.py
BASLINJE anvander HEAD 5c7e0439435b14d5280b4f57acacb3870799ad12
BASLINJE OK
```

Nyckelfynd per punkt (resultatfilen `output/spec/352_kartlaggning_resultat.md` på 34 726 B har tabellerna fil|rad|typ a/b/c|vad som måste ändras per punkt):

- **Punkt 1 (byggnadsval i steg 1):** Byggvalet ligger i dag i eldp3 (`static/index.html:921-925`, `#eld-cv-bldg-row`, `#eld-byggval`, hidden select `#eld-cv-bldg`); fylls i `eldGoToPlacering()` (`static/js/eldstad.js:903-936`); `building_lat`/`building_lon` plockas ur `#eld-cv-bldg.dataset` i `eldGenerate` (`:1438-1444`) och skickas via `fd.append('building_lat'/'building_lon', ...)` (`:1493-1496`). Rivningens motsvarighet startas via `rvSearch()` → `rvData.kartbakgrund/coords/byggnader` (`rivning.js:23-58`), `initMap()` sätter Leaflet-kartan (`map.js:24-89`) och `_rvHamtaOrtofoto()` hämtar flygbild (`map.js:173-215`); `selectBuilding()` (`map.js:91-120`) sätter `selectedBldg` och visar `#selected-bldg-card`. Återanvändning kräver en prefix-driven karta i `map.js` + ny `#eld-map`-container i eldp1.

- **Punkt 2 (nummerfält `,` → `:`):** `nummerFiltrera` (`static/js/ui.js:45-61`) tillåter `0-9:,.-` + mellanslag men gör ingen omvandling. `nummerTolk` (`:63-71`) delar på `[:,.\- ]+`. Omvandlingen görs i `nummerFiltrera`: skriv tillbaka `:` när `,`/`.`/`-`/mellanslag kommer in; högst ett `:`.

- **Punkt 3 (Fastighetstyp + Antal våningar till steg 1):** Sektion FASTIGHET i eldp2 (`index.html:487-523`) har `#eld-bygg-grid` + `#eld-antal-van` + hidden `#eld-byggnadstyp`. Flyttas till eldp1 efter sökrutan. JS-tolkning (`eldstad.js:131, 1446-1447, 1520, 2077`) oförändrad eftersom id behålls.

- **Punkt 4 (0188 ingen rökrörsdiameter):** `_KUNDFLODE_OANVANDA` (`eldstad.js:2244-2247`) har `konstruktion`/`forbranningsluft` per kommun. Lägg till ny nyckel `'rokror': {'0188': true, ...}`. `eldKundflodeApplyRegister` (`:2307-2313`) döljer `#eld-rokror-wrap` vid 0188. Servern (`startklart/routes/eldstad.py:586-591`) kastar 400 om `rokror_diameter_mm` saknas även när produkt_id finns — måste tillåta None vid 0188. Grep i `startklart/data/byggr/0188.json` på `diameter|rokror` ger 0 träffar — Norrtäljes PBL har inget fält för rökrörsdiameter.

- **Punkt 5 (utanpåliggande = Kommer snart):** Radioknapp `value='utanpaliggande'` (`index.html:669-672`) → disable + "Kommer snart"-badge. Serverlogiken för utanpåliggande (`eldstad.js:327-381, 1488, 1649, 2061, 2631`; `startklart/rules/fasad.py`) blir ouppnåelig från UI men behålls i koden. 25 testfiler nämner `utanpaliggande` — mest regelbaserade Python-tester (c), tre UI-tester i `test_frontend_eldstad_behavior.py` måste bytas till JS-triggning.

- **Punkt 6 (drag stannar vid innerlinjen):** Dra-handlern (`eldstad.js:627-640`) tillåter `eldPtInPoly(nx,ny)` (ytterväggen). Byt till `eldPtInInner(nx,ny)` + snappa med `eldSnapTillInre`. `_placeAt` (`:584-602`) klampar redan.

- **Punkt 7 (avståndspilar istället för text):** JS-raden i `#eld-cv-hint` (`eldstad.js:594-596`) och PDF-funktionen `_bygg_textrad` (`startklart/generators/planritning_inomhus.py:119-146`) ersätts av pilar till de två närmaste väggarna, format "0,5 m" (hela decimeter). `_rita_kand_vagg` byter "%d cm" → "%.1f m".

- **Punkt 8 (ETT område + innerväggsfråga):** `eldZonerSvar` + `_ELD_ZON_META` A/B/C (`eldstad.js:490, 674-815, 1304-1392`) rivs. Ny struct `{innervagg_finns, sidor: ['framfor','vanster','hoger','bakom']}`. Fd-fälten `vagg_bak_*`/`vagg_vanster_*`/`vagg_hoger_*` (`:1503-1515, 2047`) ersätts av `innervagg_finns` + `innervagg_sidor`. Server-params (`startklart/routes/eldstad.py:440-449, 864-872`) och planritningens `_rita_innervagg` x3 (`planritning_inomhus.py:189-282`) byts.

- **Punkt 9 ("Visa hela huset" → "Zooma ut"):** `index.html:969` byter text. Enda testet som nämner strängen är `test_mobilzoom_331.py` (docstring + testbody).

- **Punkt 10 (klick zoomar in):** Dagens klick (`eldstad.js:608-613`) placerar + zoomar vid första placeringen. Ändringen: om klickpunkten ligger på eldstadens hitbox eller det markerade området OCH `_eldMobil()` OCH `!eldZoom` → kalla `_eldZoomVid(eldPlacement.x, eldPlacement.y)` utan att nollställa placeringen.

Tester som läser det gamla beteendet (per punkt i resultatfilen): `test_placering_zoner_ui_319.py`, `test_iphone_steg3_329.py`, `test_mobilzoom_331.py`, `test_rattning_320.py`, `test_ingen_fraga_vid_yttervagg_ui_332.py`, `test_stavning_steg3_333.py`, `test_byggval_272.py`, `test_ordning_steg3_284.py`, `test_frontend_sektioner.py`, `test_frontend_kontrakt.py`, `test_nummerfalt_347.py`, `test_frontend_eldstad_behavior.py`, `test_inre_linje_ui_339.py`, `test_placering_zoner_319.py`, `test_steg3_nara_yttervagg.py`, `test_dolj_vaggruta_324.py`.

Scripts som måste följa med: `scripts/e2e_prod.py` (218-234 fastighetssökning + byggval, 258-266 bak/vanster/hoger evaluate).

Förslag på byggsessioner (varje max 5 beteckningar), fullständig lista + "Tillatna testandringar:"-rader finns i `output/spec/352_kartlaggning_resultat.md`:
- **A** (punkt 2+3+4+5+9, snabbfixar)
- **B** (punkt 1, byggnadsval till steg 1)
- **C** (punkt 6+7+10, canvas-interaktioner)
- **D** (punkt 8, en zon + innerväggsfråga) — gör efter C

```
$ bash scripts/k.sh wc -c output/spec/352_kartlaggning_resultat.md
   34726 output/spec/352_kartlaggning_resultat.md
```

KARTLAGGNING. Status: OK.

## DW — avslut

STATUS.md 352 överst (17 082 B, under 20 000). Session 349 roterad till `docs/status_arkiv.md` (överst, före 347). Commit och push körda.

```
$ bash scripts/k.sh wc -c STATUS.md
   17082 STATUS.md

$ bash scripts/k.sh git add STATUS.md docs/status_arkiv.md
$ bash scripts/k.sh git commit -m "docs(session352): kartlaggning tio justeringar"
[main f3f72ef] docs(session352): kartlaggning tio justeringar
 2 files changed, 23 insertions(+), 11 deletions(-)

$ bash scripts/k.sh git push origin main
To https://github.com/MaxWallin/StartKlart.git
   5c7e043..f3f72ef  main -> main

$ bash scripts/k.sh python3 scripts/spegla_docs.py
Speglat 36 filer till /Users/max/StartKlart/output/docs

$ bash scripts/k.sh python3 scripts/granska.py --session 352 --bas 5c7e0439435b14d5280b4f57acacb3870799ad12
SKREV /Users/max/StartKlart/output/granskning/352.md
```

Granskningsfilen `output/granskning/352.md` listar två fallna kommandon (bägge `grep -ln <mönster> tests/` som föll med `grep: tests/: Is a directory` — recursive-flaggan saknades; åtgärdades med `Grep`-tool-anrop i stället):

- 2026-11-01T08:05:05Z exit=2  cmd: `grep -ln Visa hela huset\\\|zooma ut\\\|Zooma ut tests/`
- 2026-11-01T08:10:16Z exit=2  cmd: `grep -ln placering_zoner\\\|_tre_avstand_m startklart/ tests/`

Inga produktionskommandon, inga pytest-körningar, inga skippade tester, inga nya/borttagna filer (resultatfilen under `output/spec/` är gitignored enligt `.gitignore:19`).

Rapport skriven till `output/korningar/352/rapport.md`.

Server stoppad; port 8000 fri (`bash scripts/server.sh status` → `stoppad`; `lsof -nP -i :8000` tomt). VPS: ej kontrollerad.

granska. Status: OK.

## Förslag

1. Lägg till en Playwright-fixture (`conftest.py`) som delar en Chrome-browser mellan tester — i dag startar varje testfil sin egen `pw.chromium.launch(channel='chrome', headless=True)` (session 116 i STATUS.md), vilket ökar svitens tid. Nytta: snabbare suite, risk: måste hantera tillstånd mellan tester.
2. Innan Session D (punkt 8): kör `scripts/granska.py` separat på vilka testfilsrader som nämner `data-zja`/`data-zbja`/`data-mat`/`eldZonerSvar.bak` så listan "Tillatna testandringar" för D är exakt — undvika glömda tester.
3. Vid Session A, slå ihop punkt 2 och punkt 3-flytten i samma commit (båda rör steg 1): minskar risken för att ordningstester (`test_frontend_sektioner.py:192 test_sektionsordning_atgard_fore_fastighet_fore_eldstad`) förändras i två steg.

## HEAD

HEAD lokalt: `f3f72ef94d5aee3ed0373aa6bc742ed43be29295`
origin/main: `f3f72ef94d5aee3ed0373aa6bc742ed43be29295`
VPS: ej kontrollerad
