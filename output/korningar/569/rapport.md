# 569 — Natt 2026-11-20: kartlaggning kodsidan for nya kommuner 2380 2580 0163 0123 0186

Bara lasning, bara pa gren natt/2026-11-20, inget committas eller pushas pa main, ingen deploy.

Spec: output/spec/569_natt_kartlagg_nya_kommuner.md (3430 bytes). Underlag las: plan_ostersund_lulea.md, forslag_kommunprofil.md, kartlaggning_2380/2580/0163/0123/0186_2026-11-19.md.

## ANK — Gren

Status: OK

```
$ bash scripts/k.sh git status
On branch main
Your branch is up to date with 'origin/main'.
nothing to commit, working tree clean

$ bash scripts/k.sh git checkout main && bash scripts/k.sh git pull --ff-only
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.

$ bash scripts/k.sh git log -1 --oneline
573dfe9 NVI-rad i fasadsteget / test 475 (567f)

$ bash scripts/k.sh git checkout -b natt/2026-11-20
Switched to a new branch 'natt/2026-11-20'

$ bash scripts/k.sh git push -u origin natt/2026-11-20
 * [new branch]      natt/2026-11-20 -> natt/2026-11-20
branch 'natt/2026-11-20' set up to track 'origin/natt/2026-11-20'.

$ bash scripts/k.sh git branch --show-current
natt/2026-11-20
```

HEAD natt/2026-11-20 = 573dfe9 (= origin/main). Inga commits lags.

## ANL — Kommunlistor och kommunkrav

Status: OK

### Vart PILOTKOMMUNER-listan styr beteendet

| fil:rad | vad | bygg for 2380/2580/0163/0123/0186 | finns i kartlaggning_<kod> |
|---------|-----|----------------------------------|---------------------------|
| `startklart/config/__init__.py:40` | `PILOTKOMMUNER = ['0115','0117','0160','0162','0188']` (Python, enda sanning for 422/gating) | Lagg till alla fem koder; 422 slar an sa lange de inte star har | ja (koderna star i kartlaggning_<kod>) |
| `startklart/config/__init__.py:41-42` | `PILOTKOMMUNER_TEXT = '... bara for Danderyd, Norrtalje, Taby, Vallentuna och Osterakers.'` | Byt text till den nya listan (eller gor den dynamisk fran KOMMUNNAMN) | nej (texten ar hardkodad) |
| `startklart/config/__init__.py:44-68` | `KOMMUNNAMN` (Python) | 0186 finns redan (Lidingo). 0163 Sollentuna, 0123 Jarfalla, 2380 Ostersund, 2580 Lulea SAKNAS. Lagg till ratt stavning (jmf kommuner.js) | delvis |
| `static/js/kommuner.js:1-292` | `KOMMUNER`-tabellen (JS, UI-dropdown kalla) | Alla fem FINNS redan (0123 Jarfalla, 0163 Sollentuna, 0186 Lidingo, 2380 Ostersund, 2580 Lulea) | ja |
| `static/js/kommuner.js:297` | `var PILOTKOMMUNER = ['0115','0117','0160','0162','0188']` (JS, dropdown-filter) | Lagg till alla fem koder; annars filtrerar JS bort dem och de kommer aldrig in i formularet | ja |
| `static/js/kommuner.js:299-319` | Bygger `eld-kommun`/`rv-kommun` som `pilotSorted`, `kb-kommun`/`sol-kommun` som hela `sorted`. Default-val `0160` | Default-val oandrat; behover ingen justering for de fem (default-val ar bara forval) | ja (gating-logik) |
| `static/js/eldstad.js:76-83` | JS laser `PILOTKOMMUNER.indexOf(_kod) === -1` och visar fel direkt vid annan kod | Lagg till i JS-listan ovan sa klyver aldrig vilkoret for dessa fem | ja |
| `startklart/routes/eldstad.py:35, 605-606, 1544-1545` | `if kommun_kod not in _PILOTKOMMUNER: raise HTTPException(422, _PILOT_TEXT)` i `/api/generate/eldstad` och `/api/eldstad/fasad_forhandsvisning` | Loses automatiskt av config-andringen | ja |
| `startklart/routes/rivning.py:8, 223-224` | Samma 422-gating i `/api/generate/situationsplan_rivning` | Loses automatiskt av config-andringen (men rivning ar inte i piloten enligt specen for nya fem) | ja (eldstad-fokus; rivning kan lamnas) |
| `tests/test_pilotkommuner_180.py:15-18, 24-25, 61-77` | Spiker PILOTKOMMUNER till exakt 5 namn och 5 alternativ i UI | Maste andras i dagsession: `sorted(PILOTKOMMUNER)` till 10 koder + listan over namn | nej (test) |
| `tests/test_rivning_pilot_223.py:12, 24` | `assert sorted(PILOTKOMMUNER) == ['0115','0117','0160','0162','0188']` | Dito | nej (test) |
| `tests/test_kommunkrav.py:7-45` + resten | `test_default_fasad_ej_befintlig('0160')`, `test_norrtalje_...('0188')` — anvander bara 0160/0188 | Oandrat; de nya fem laggs som egna tester nar kommunkrav fylls | nej (test) |
| `tests/test_etjanst.py:245-255` | `test_okand_kommun_422_pilottext` anvander `0180` som 'okand' och forvantar PILOT-texten | Byt 'okand'-kommun till nagon som inte ar med (t.ex. 0191 Sigtuna) ELLER justera forvantad text | nej (test) |
| `tests/test_kommunnamn_241.py:9, 18-32, 60-99` | `_PILOT_NAMN`-dict och `_FASTIGHETER`-dict kraver exakt fem pilotkoder | Dito | nej (test) |

### Kommunkrav / bilagestruktur / e-tjanst URL

| fil:rad | vad | bygg for 2380/2580/0163/0123/0186 | finns i kartlaggning_<kod> |
|---------|-----|----------------------------------|---------------------------|
| `startklart/rules/kommunkrav.py:773-788` | `_KRAV` dict `{arendetyp: {kod: krav}}` — eldstad har 5 pilotkoder; rivning 2 koder; komplementbyggnad 1 kod | Lagg till eldstad-dict per ny kommun (fasad_rokkanal_typer, fasad_text, fasad_kalla, dop_skorsten, fasad_paverkas, kundguide_noter, bilagor) | ja (kartlaggningarna har bilagerubrikerna) |
| `startklart/rules/kommunkrav.py:310-351` | `_BILAGOR_DEFAULT_ELDSTAD` (fallback) | Falls back utan egen krav-dict — ger generisk default med 'kalla: None' och notering 'ej kartlagda'. De nya fem bor ha egna dicts, inte default | – |
| `startklart/rules/fasad.py:14-69` | `fasadritning_niva(kommun_kod, rokkanal_typ)` — laser `bilagor.falt` i data/byggr/{kod}.json; annars faller tillbaka pa `fasad_rokkanal_typer` i `_KRAV` | Nar data/byggr/{kod}.json finns och har 'fasad'-falt i `bilagor.falt`, racker det. Annars `fasad_rokkanal_typer` i _KRAV | ja (rubrikerna i kartlaggningarna racker; 0163 Sollentuna, 0123 Jarfalla, 0186 Lidingo har 'Fasadritning' som separat rubrik) |
| `startklart/data/byggr/*.json` | JSON per kommun med `_meta.login_url`, `bilagor.falt` (etikett, logiska_nycklar, lage, pbl_id), `steg`-ifyllnad for 409/411/425 etc. Finns bara for 0115/0117/0160/0162/0188 | Skapa ny JSON per ny kommun. 0163 och 0123 ar BlockPage.aspx-plattform (samma som Danderyd) — strukturen kan speglas. 0186 Lidingo ocksa. 2380 Ostersund ocksa. 2580 Lulea ar Open ePlatform (annan struktur, 8 steg) | ja (kartlaggningarna har page_id, steg-rubriker, falt) |
| `startklart/etjanst/byggr.py:339-382` | `bygg_ifyllnadsplan(kommun_kod, arendetyp, ...)` — dispatchar till `_bygg_plan_taby` eller `_bygg_plan_norrtalje` baserat pa selektorns struktur (`'steg'` vs `'bilagor'`) | 0163/0123/0186/2380 ar BlockPage.aspx — kan fiska in i taby-mallen med egna prefix (SOLL-BYGG-PBL, JA-BYGG-PBL, PBL, osv). 2580 Lulea ar Open ePlatform — nytt dispatcher-ben behovs, eftersom varken 'steg' eller 'bilagor' (BlockPage-struktur) passar. Alternativt: profilmallsmodell (forslag_kommunprofil.md) | – |
| `startklart/mejl/upload.py:354-370` | `etjanst_lank(kommun_kod)` laser `_meta.login_url` eller `login.idp_url` ur data/byggr/{kod}.json; faller tillbaka pa `krav_for().bilagor.kalla.url` | Satt `_meta.login_url` i varje ny kommuns byggr-JSON (eller `kalla.url` i kommunkrav.py) | ja (URL finns i kartlaggningarna) |
| `startklart/mejl/upload.py:17-28` | `_ROLL_KEYS` mappar rubriker ('Situationsplan', 'Planritning', 'Fasadritning', 'Kontrollplan', 'Marksektionsritning', 'Rivningsplan', 'Fotografi', 'SituationsplanKarta') till logiska nycklar | Oandrad; de nya fem kommunernas rubriker tacks (Situationsplan, Planritning, Fasadritning, Kontrollplan, Prestandadeklaration). 2380 har `KARTA SOM REDOVISAR SOKT BYGGNAD/OMRADE` — kan mappas via egen roll eller 'SituationsplanKarta'. 2380 har `PRODUKTBESKRIVNING` for CE-intyg eldstad+rokror — ny roll eller delat med 'Ovrigt'. 0186 har `Produktinformation` och `Prestandadeklaration` som separata rubriker (delat eller ny roll) | ja (kartlaggningarna lister rubrikerna) |
| `startklart/mejl/innehall.py:44-124` | `steg_lista(kommun_kod)` — if-kedja for 0160/0115/0162/0188/0117. Returnerar [] for okand kommun | Lagg till if-grenar for 2380/2580/0163/0123/0186 med deras unika steg (t.ex. 2580 har Kontaktuppgifter-first-steg; 2380 har kartklick + adresskryssning; 0186 har kartklick + adresskryssning; 0123 saknar kartklick; 0163 har autofyllt adress + ingen kartpunkt) | ja (fullt kartlagt per kommun) |
| `startklart/mejl/innehall.py:127-150` | `sokanderoll_steg(kommun_kod)` — tre varianter: 0160 (ensamt Sokanderoll), 0115/0117/0162/0188 (med alla falt), fallback (ej_ver=True) | 0163, 0123, 0186, 2380 passar in i '0115/0117/0162/0188'-varianten (samma BlockPage-text). 2580 Lulea har egen Open ePlatform med Kontaktuppgifter forst och Signera sist — behover ny gren (eller separat flode) | ja (kartlaggning visar skillnaden) |
| `startklart/mejl/innehall.py:23-27, 30-34` | `_eldstad_text(kommun_kod)`, `_frivilligtlov_rubrik(kommun_kod)` — laser ur data/byggr/{kod}.json | Fungerar automatiskt nar nya JSON-filer laggs till | – |
| `startklart/mejl/upload.py:41-46` | `ej_tillamplig_text` anvander `KOMMUNNAMN[kommun_kod]` | Krav att 0123/0163/2380/2580 laggs till i KOMMUNNAMN | – |
| `startklart/routes/eldstad.py:1457-1461` | Zip-filnamnet bygger pa `kommunnamn_slug(kommunnamn)` som kommer fran `fastighet.get('kommunnamn')` ur GPKG eller KOMMUNNAMN[kod] | Fungerar automatiskt nar KOMMUNNAMN har de fyra saknade koderna (0123/0163/2380/2580); 0186 har redan | – |
| `startklart/generators/fasadritning.py:619, 686, 2220, 2315` + `planritning_inomhus.py:31, 1425` + `kontrollplan.py:201` + `materialinventering.py:87` | Namnrutan 'Kommun' pa ritningarna anvander argumentet `kommunnamn` (kommer fran fastigheten eller KOMMUNNAMN-lookup). Falls till em-dash (U+2014) om tomt. 'Stockholm' far aldrig skrivas (test 538) | Fungerar automatiskt nar KOMMUNNAMN har de fyra saknade koderna; 0186 har redan | – |
| `startklart/generators/kundguide_rivning.py:11-30` | `_ETJANST`-dict med URL per kommun (rivning). `_AVGIFT = 'Avgift tas ut enligt kommunens taxa.'` | Rivning inte i piloten for nya fem; kan lamnas. (Vill man utoka: lagg till URL per kommun) | – |
| `startklart/generators/kundguide.py:174, 199` | Generella handlaggningstider + 'Kommunernas e-tjanster kan andras — StartKlart garanterar ...' | Oandrat | – |
| `startklart/routes/eldstad.py:424-426` (_BYGGNADSTYP_WL) | `{'enbostadshus', 'flerbostadshus', 'fritidshus', 'tvabostadshus', 'annat'}` | Tacker alla fem kommuners byggnadstypsval. 0123 saknar 'tvabostadshus' som UI-alternativ men WL-tabellen tar alla. Mappning till kommunens exakta text sker i byggr-JSON | ja |

### 422-texten

Hardkodad i:
- `startklart/config/__init__.py:41-42` (sanning)
- `tests/test_pilotkommuner_180.py:15-16` (duplikat)
- `tests/test_etjanst.py:253-255` (duplikat i assertion)

Texten lyder i dag: `'StartKlart finns i piloten bara for Danderyd, Norrtalje, Taby, Vallentuna och Osterakers.'` — maste skrivas om nar listan utokas. Forslag: generera dynamiskt fran `PILOTKOMMUNER` + `KOMMUNNAMN` for att inte halla tre duplikat i sync.

### Fasadregel per kommun (bara kodlasning)

- 0163 Sollentuna: eldstad-sidan har rubriken 'Fasadritning' som separat bilaga -> fasad kravs for alla tre rokkanal-typer nar `bilagor.falt` fylls i. Ingen hardkod behovs.
- 0123 Jarfalla: 'Fasadritning' som separat rubrik -> samma som ovan.
- 0186 Lidingo: 'Fasadritning' som separat rubrik -> samma.
- 2380 Ostersund: 'FASADRITNING' + 'FOTO/MONTAGE' (befintlig skorsten: foto i stallet) — ska mappas till `lage: 'kravs'` resp. ett fotofalt. Texten `'minst 1 meter over taktackning samt lagst upp till nock'` ar strangare an NVI 3000 fall 2 — flaggas med varning i resultatsidan/guiden (att besluta med Max).
- 2580 Lulea: 'Fasadritning' ar valfri (bara Planritning obligatorisk). `'bor mynna over nock'` — bor/ska-skillnad noterad (att besluta med Max).

## ANM — Kartdata och byggnadsdata

Status: OK

### Hur hamtas data och av vem

Flodet (`startklart/api/lantmateriet.py:91-121`):

```
LMClient._download_gpkg(url_tpl, kommun_kod, subdir)
  cache: DATA_DIR/<subdir>_<kod>/*.gpkg (ligger lokalt och ateranvands)
  nedladdningsurl:
    DL1_FI_URL      = dl1.lantmateriet.se/fastighet/fastighetsindelning_kn{kod}.zip
    DL1_BYGGNAD_URL = dl1.lantmateriet.se/byggnadsverk/byggnad_kn{kod}.zip
    DL1_TOPO50_URL  = dl1.lantmateriet.se/topografi50/topografi50_kn{kod}.zip
  auth: Bearer-token via LM_CLIENT_ID + LM_CLIENT_SECRET (OAuth2)
```

Kommunkod zero-paddad till 4 siffror (2380, 2580, 0163, 0123, 0186 ar alla giltiga).

Ortofoto: `find_ortofoto_tiles(bbox_wgs84)` -> STAC-sok mot `STAC_BILD_URL`. `read_ortofoto_mosaic(tiles, bounds_sweref)` oppnar varje ruta via `/vsicurl/`. Live-API, ingen lokal fil forcerad.

### Lokal cache i dag

```
$ bash scripts/k.sh ls data/
byggnad_0115  byggnad_0117  byggnad_0160  byggnad_0162  byggnad_0188
fi_0115  fi_0117  fi_0160  fi_0162  fi_0180  fi_0188  fi_9999
regler  storage  topo50_0160  topo50_0188

$ bash scripts/k.sh du -sh data/byggnad_*
 12M  data/byggnad_0115    (Vallentuna)
 19M  data/byggnad_0117    (Osteraker)
 13M  data/byggnad_0160    (Taby)
6.4M  data/byggnad_0162    (Danderyd)
 43M  data/byggnad_0188    (Norrtalje)
53M   data/fi_0117         (Osteraker, storst)
```

De nya fem saknar helt lokal cache. Ostersund (2380) och Lulea (2580) tacker stora ytor — vantar sig minst lika stora filer som 0188 (43 M) eller storre.

### Fungerar flodet utan lokala filer (live-API)?

Ja — `_download_gpkg` laddar ner och cachear forst nar en kommunkod begars forsta gangen (sker i run-tid). LM_CLIENT_ID/SECRET racker (ligger i .env). Inget manuellt steg.

**MEN:** nedladdningen kraver att Lantmateriets 'Fastighetsindelning Nedladdning, vektor', 'Byggnad Nedladdning, vektor' och 'Topografi 50 Nedladdning, vektor' ingar i det scope organisationen bestallt pa Geotorget. Session 107-note i `docs/ref/lantmateriet.md:37-40` listar scope-begransningarna. 'FRL-skyddade' (t.ex. Belagenhetsadress Direkt, Byggnad Direkt) kraver organisationsprenumeration; dl1-nedladdning tacker byggnad+fastighet utan FRL. Om StartKlarts nuvarande LM-konto redan har scope satt for de tre dl1-URL:erna, fungerar alla fem nya kommuner direkt i live-anropet.

**Max maste** (om inte redan gjort): kontrollera i Geotorget att dl1-byggnadsverk, dl1-fastighet, dl1-topografi50 ingar i det bestallda scope for det konto som StartKlart anvander. Om de saknas: bestalla pa Geotorget (detta ar ett klickmoment pa Max med BankID).

**Ko kan gora:** forsta anropet per kommun (kallt cache-miss) tar lite langre tid — inget manuellt steg.

### SWEREF 99 TM for Jamtland/Norrbotten

Alla dl1-filer ligger i EPSG:3006 (SWEREF 99 TM), som ar nationellt projicerat — tackning hela Sverige inklusive Jamtland och Norrbotten. Ingen kodandring. Ortofoto-rutorna ligger ocksa i SWEREF 99 TM.

Bara kodlasning — ingen natverksanrop gjorda.

## ANN — Tester och fixtures

Status: OK

### Tester som sparrar exakt dagens fem

| fil:rad | antagande | atgard i dagsession |
|---------|-----------|---------------------|
| `tests/test_pilotkommuner_180.py:17` `_PILOT_NAMN = ['Danderyd','Norrtalje','Taby','Vallentuna','Osteraker']` | Exakt fem namn, sorterade | Ersatt listan med den utokade; andra `_TEXT` till ny pilot-text |
| `tests/test_pilotkommuner_180.py:61, 72` test namn `test_eld_kommun_fem_alternativ_kundflode_1/0` | 'fem alternativ' i namnet och assertion `opts == _PILOT_NAMN` | Byt namnet och listan |
| `tests/test_pilotkommuner_180.py:90, 98` `test_generate_0180_ger_422` / `test_fasad_forhandsvisning_0180_ger_422` | Anvander 0180 som 'icke-pilot' | Oandrat sa lange 0180 inte lags in |
| `tests/test_rivning_pilot_223.py:24` `assert sorted(PILOTKOMMUNER) == ['0115','0117','0160','0162','0188']` | Exakt fem | Utoka listan |
| `tests/test_rivning_pilot_223.py:52` `assert r.json()['detail'] == PILOTKOMMUNER_TEXT` | Ingen antagande om innehall (anvander variabeln) | Automatiskt OK nar variabeln uppdateras |
| `tests/test_kommunnamn_241.py:18-32` `_PILOT_NAMN`-dict + `_FASTIGHETER`-dict kraver exakt 5 nycklar | Fem koder | Utoka dicten med fem nya koder + testfastighet per kommun |
| `tests/test_kommunnamn_241.py:60-99` `for kod in PILOTKOMMUNER: ... _FASTIGHETER[kod]` | Loopar i PILOTKOMMUNER; dict maste matcha | Konsekvens av ovan |
| `tests/test_etjanst.py:245-255` `test_okand_kommun_422_pilottext` | Anvander 0180 som okand; forvantar PILOT-texten ordagrant | Byt den forvantade strangen eller lag en separat lookup mot PILOTKOMMUNER_TEXT |
| Diverse `_KOMMUNER` / `_KODER = ['0115','0117','0160','0162','0188']` i tester (uppraknade nedan) — alla loopar per pilotkommun | Fem koder | Utoka list-konstanterna |

Lista med tester som har en hardkodad `_KODER`/`_KOMMUNER`/parameters-tabell med exakt dagens fem:
```
tests/test_etjanst_lank_x3.py:17   _KODER = ['0115','0117','0160','0162','0188']
tests/test_saknade_handlingar_h3.py:7
tests/test_mejl_vs_guide_x2.py:17
tests/test_zip_i_guide_och_mejl.py:22
tests/test_mejl_facit.py:20
tests/test_kommunkrav.py:38, 45, 106, 282 (`assert len(bilagor['falt']) == 5` — per-kommun antal falt, inte piloten)
tests/test_mejl_h4.py:59, 69, 95   parametrize('kod', [...])
tests/test_kundguide_j2.py:20
tests/test_slutbesked.py:127       parametrize('kommun_kod', [...])
tests/test_fasad_niva.py:14        KOMMUNER = (...)
tests/test_kundguide_z3.py:16
tests/test_kundguide_v4.py:19
tests/test_pilotklart.py:37        set(MATRIS.keys()) == {...}
tests/test_pilotklart.py:69, 289   loopar/parametrize
tests/test_handlingspaket_bort.py:16
tests/test_observera_vs_mejl.py:9
tests/test_saknade_per_handling.py:16
tests/test_bilagor_rakn_k4.py:18
tests/test_observera_ordning.py:32
scripts/g2_storlekstabell.py:19    KOMMUNER = ['0160','0188','0115','0162','0117']
scripts/baslinje_154.py:19         _KOMMUNER = [...]
scripts/regression_kommuner.py:19
```

Observera: `tests/test_kommunkrav.py:38, 45, 106, 282` antal falt = 5 ar **per bilagestruktur for en specifik kommun** (0188/0160 etc), inte antalet pilotkommuner. Rors inte av utokningen.

### Fixtures per pilotkommun

```
$ bash scripts/k.sh cat config/testfastigheter.csv
kommun_kod;fastighet;adress;godkand_av;datum
0160;LAHALL 12:9;;max;2026-09-26
0188;MARUM 8:32;;max;2026-09-27
0162;MENJA 6;Fenjavagen 5;max;2026-10-01
0117;MARGRETELUND 13:4;;max;2026-10-02
0115;HACKSTA 1:14;;max;2026-10-02
```

Krav for de nya fem (fran kartlaggningarna):

| kod | kommun | testfastighet (fran kartlaggning) | i CSV i dag |
|-----|--------|-----------------------------------|-------------|
| 2380 | Ostersund | MASEN 6 | nej |
| 2580 | Lulea | **saknas** — kartlaggningen namner HAMNEN 1:23 som exempel men inga faktiska data | nej |
| 0163 | Sollentuna | EREMITEN 20 | nej |
| 0123 | Jarfalla | VIKSJO 5:43 | nej |
| 0186 | Lidingo | JARVEN 3 | nej |

For att prod-koden ska kunna hamta GPKG, ritmotor kunna kora och end-to-end fungera: fastigheten maste finnas i `fastighetsindelning_kn{kod}.gpkg` och byggnader i `byggnad_kn{kod}.gpkg`. Det provas forst nar koden faktiskt anropar `find_fastighet_by_beteckning(gpkg_path, trakt, block, enhet)` med den beteckningen. Max mast valja testfastighet for Lulea innan 570.

`tests/test_testfastigheter.py:15-50` kraver minst 1 rad, 4-siffriga koder, unika koder, icke-tom godkand_av, 5 semikolonkolumner — klarar bada expansion till 10 rader utan andring.

### Mappning mot forslag_kommunprofil.md

`forslag_kommunprofil.md` foreslar ett profilformat per kommun (data/kommuner/<kod>.json) som ersatter/styr:

- `startklart/rules/kommunkrav.py::_KRAV['eldstad']` — profilens `bilagor` + `fasad_*` + `dop_skorsten` + `kundguide_noter` ersatter denna dict helt. Hela filen (idag 853 rader med Python-dicts) blir en tunn loader som laser JSON.
- `startklart/data/byggr/{kod}.json` — profilens `etjanst`-steg + `falt`-mappning ersatter dagens 'BlockPage-struktur'. 0160 Taby-strukturen (mest komplex) blir mall.
- `startklart/etjanst/byggr.py::_bygg_plan_taby` + `_bygg_plan_norrtalje` — profilens explicita steg-ordning + typ gor dispatcher onodig. En enda loop over profilens `steg[].falt[]` racker.
- `startklart/mejl/innehall.py::steg_lista` + `sokanderoll_steg` — profilens `steg` med rubrik/text/ej_ver bygger listan; if-kedjan tas bort.
- `startklart/mejl/upload.py::etjanst_lank` + `_ROLL_KEYS` — profilens `login_url` + `bilagor[].roll` tas direkt; `_ROLL_KEYS` blir profilens domman.
- `startklart/generators/kundguide_rivning.py::_ETJANST`, `_HANDLTID` — profilens falt.
- `static/js/kommuner.js:297` — profilsynkroniserad `PILOTKOMMUNER` (kan genereras fran `data/kommuner/*.json` vid byggtid eller laddas som JSON).
- `startklart/config/__init__.py::KOMMUNNAMN` + `PILOTKOMMUNER` + `PILOTKOMMUNER_TEXT` — ersatts av loader over `data/kommuner/*.json`.

Fas 2 (ombud): samma profil styr ocksa `startklart/etjanst/byggr.py::bygg_ifyllnadsplan` nar Playwright kor.

### Implementationssteg (ordning, uppskattad storlek, tester som mast andras)

1. Profilformat (`data/kommuner/<kod>.json`) + loader. Flytta 0160/0188/0162/0115/0117 till profiler utan beteendeandring. Spartest: samma zip + samma guide som idag (`tests/test_zip_i_guide_och_mejl.py`, `tests/test_mejl_facit.py`, `tests/test_kommunkrav.py`, `tests/test_etjanst.py`). Ingen expansion av PILOTKOMMUNER. Storlek: medel (loader + 5 JSON-filer + rebranch av kommunkrav.py). Testandringar: inga assertions byts, men test-konstanter som laddar `_KOMMUNER`-listan laser nu fran loader.
2. Lagg till profiler for 0163 Sollentuna, 0123 Jarfalla, 0186 Lidingo (alla BlockPage.aspx, lik 0160/0162). Satt `_meta.login_url`, mappa 8 steg + bilagerubriker. Storlek: liten per kommun (ca 300 rader JSON per kommun). Max maste valja testfastighet (CSV-rad). Testandringar: utoka `PILOTKOMMUNER`-konstanter i alla tester som har hardkodad lista (ca 20 filer enligt listan ovan); utoka `_PILOT_NAMN`, `_FASTIGHETER`, `PILOTKOMMUNER_TEXT`.
3. Lagg till profil for 2380 Ostersund (BlockPage.aspx med egen 'KARTA SOM REDOVISAR SOKT BYGGNAD'-rubrik, egen kontrollpunkt-kryssruta, strangare skorstenshojd-regel). Storlek: medel (ca 400 rader JSON + beslut om fasad-/skorstenshojds-varning). Max beslut: skorstenshojds-varning formuleras (kommunen stranger an NVI 3000).
4. Lagg till profil + ny dispatcher-gren for 2580 Lulea (Open ePlatform, 8 steg, Kontaktuppgifter forst, fastighetsbeteckning-fritext). Storlek: stor forsta gangen (ca 500 rader JSON + dispatcher-utbyggnad i `startklart/etjanst/byggr.py`; fasadskale-varning for 1:50 vs 1:100). Max beslut: fasadskala + bor/ska for skorstenshojd + Lulea-testfastighet.
5. Byt `PILOTKOMMUNER_TEXT` till dynamisk generering ur `PILOTKOMMUNER` + `KOMMUNNAMN` i samma andringsset som expansionen.

### Max maste (klick/BankID/bestallning)

1. Bekrafta att LM-kontot har scope for `dl1-byggnadsverk`, `dl1-fastighet`, `dl1-topografi50` for ALLA Sverige (inte bara Stockholmsregionen). Om ja: inget mer. Om nej: Geotorget-bestalling (BankID) av respektive 'Nedladdning vektor'-tjanst med Sverige-tackning.
2. Besluta och leverera testfastigheter:
   - 2380 MASEN 6 (klar enligt kartlaggning)
   - 2580 Lulea — testfastighet **saknas**, maste valjas
   - 0163 EREMITEN 20 (klar)
   - 0123 VIKSJO 5:43 (klar)
   - 0186 JARVEN 3 (klar)
3. Besluta varningar/texter:
   - Ostersund 'minst 1 m over taktackning samt lagst upp till nock' vs NVI 3000: varnings-text at montor.
   - Lulea 'bor mynna over nock' + skala 1:100 (vi ritar 1:50): varnings-text.
   - Guidens exakta stavning av fastighetsbeteckning for Lulea (fritext).
   - Ostersunds `KARTA SOM REDOVISAR SOKT BYGGNAD`-rubrik: var ska StartKlarts situationsplan ligga?
   - Ostersunds `PRODUKTBESKRIVNING` = CE-intyg for bade eldstad och rokror: var?
   - Luleas obligatoriska faktureringsreferens: hamtas fran formularet eller fastast strang?

## ANO — Avslut

Rapport skriven till output/korningar/569/rapport.md. Inga kodandringar, inga testandringar, inga commits. granska.py spars (ingen diff).

```
$ bash scripts/k.sh git rev-parse HEAD
573dfe94fb48f4e254af2cfedf89e9a4dd9f7af8

$ bash scripts/k.sh git rev-parse origin/natt/2026-11-20
573dfe94fb48f4e254af2cfedf89e9a4dd9f7af8

$ bash scripts/k.sh git rev-parse origin/main
573dfe94fb48f4e254af2cfedf89e9a4dd9f7af8
```

Arbetskopia lamnas pa `main`, ren. VPS ej kontrollerad.

## Forslag

- Flytta expansion till en profilmodell (data/kommuner/<kod>.json) i stallet for att bygga fem nya hardkodade dicts i `startklart/rules/kommunkrav.py`. Steg 1 enligt 'Implementationssteg' ovan — ingen beteendeandring, bara refaktorering med spartester. Detta gor steg 2-4 (en kommun per commit) trivialt.
- Byt `PILOTKOMMUNER_TEXT` till dynamiskt genererad strang ur `PILOTKOMMUNER` + `KOMMUNNAMN` sa att testen `test_pilotkommuner_180.py:15-16` inte laggar sanning. Da behover testerna inte uppdatera text, bara listan.
- 2580 Lulea har annan e-tjanstplattform (Open ePlatform, 8 steg) och annan inloggning (Norrbottens e-namnd via login.grandid.com). Playwright-origins ar redan patchat for login.grandid.com (session 47, memory). Dispatcher-grenen i `startklart/etjanst/byggr.py` kan generaliseras genom profilmodellen, sa att varje plattformstyp blir en profil, inte en Python-funktion.
- Lagg till Lulea-testfastighet till `config/testfastigheter.csv` sa snart Max valt — annars kommer e2e-test for 2580 blockera 570.
- Byggnadstyp 2380 saknar 'tvabostadshus' i e-tjansten men har 'Enbostadshus/Flerbostadshus/Fritidshus/Rad/kedjehus/Annan byggnad'. 0123 saknar bade 'tvabostadshus' och 'fritidshus'. Mappningen vart-dessa-ska-landa i e-tjansten maste ske per profil; `_BYGGNADSTYP_WL` i `startklart/routes/eldstad.py:423-426` tacker inkommande varden men inte utgaende text.

SAMLAT: OK
