# Session 676 - Rapport

Kartlaggning Skydd C2d/C2e + C2f (ELD_KOMMUNKRAV-paloaden). Las-bart.

## BEU - inventering

### 1. Git-tillstand

```
$ bash scripts/k.sh git status
On branch main
Your branch is up to date with 'origin/main'.
nothing to commit, working tree clean

$ bash scripts/k.sh git log --oneline -5
4f4bf8c Skordare 673: PDF-filnamn som bilageindikation
80f71c6 docs: uppdatera CLAUDE.md och STATUS.md
bec139b Ko 671: C2b reservvag bort ur eldstad.js
11dd6bd Ko 670: Skydd C2b fasadval pa servern
a37c63e docs: uppdatera CLAUDE.md och STATUS.md

$ bash scripts/k.sh ls /Users/max/StartKlart/output/ko/675/
KLAR   (KLAR finns -> OK att fortsatta)
KOR
PAGAR
fortsatt.md
prompt.md
```

Ingen fil andras i denna session. Bara `output/korningar/676/` skrivs.

Status: OK

### 2. C2f - ELD_KOMMUNKRAV-paloaden

**Grep i `static/js/`:**

```
$ grep -En 'ELD_KOMMUNKRAV' static/js/
static/js/eldstad.js:6:  var ELD_KOMMUNKRAV = null;
static/js/eldstad.js:67:   ELD_KOMMUNKRAV = null;
static/js/eldstad.js:72:   if (data) { ELD_KOMMUNKRAV = data; eldUpdateRokkanal(); }

$ grep -En 'fasadritning_niva|fasad_rokkanal_typer|fasad_text|niva_per_rokkanal' static/js/
(No matches)

$ grep -En 'kommunkrav' static/js/
static/js/eldstad.js:69:   fetch(API + '/api/actions/kommunkrav/' + encodeURIComponent(kod))
```

Bekraftar 671-rapportens slutsats: `ELD_KOMMUNKRAV` satts (rad 6/67/72) men lases aldrig. Hela payloaden `{fasadritning_niva_per_rokkanal, fasad_rokkanal_typer, fasad_text}` har ingen klientlasare kvar. Enda sak JS gor med svaret ar att trigga `eldUpdateRokkanal()` som i sin tur anropar `/api/eldstad/fasadval` (via `eldFasadvalHamt`).

**Server-sidan som levererar paloaden:**

| fil:rad | roll |
|---|---|
| `startklart/routes/actions.py:62-71` | `GET /api/actions/kommunkrav/{kod}` returnerar `_filtrera(krav)` |
| `startklart/skydd/urval.py:12-17` | VITLISTA = `('fasadritning_niva_per_rokkanal', 'fasad_rokkanal_typer', 'fasad_text')` |
| `startklart/rules/fasad.py:72` | `fasadritning_niva_per_rokkanal()` lases av routen |
| `startklart/rules/kommunkrav.py:306-307` | default `fasad_rokkanal_typer`, `fasad_text` |

Routen finns, vitlistan finns, men ingen fronten lasare kvar. Routen laser fortfarande `_spar`/`_tak` (takbroms per pilotkod) - dvs blir en avslojande rate-limit-sond.

**Testfiler och scripts som fortfarande rakar `/api/actions/kommunkrav/`:**

Fulla filnamn (det finns fler under `scripts/` men de ar bara e2e-matning, inte kundflodet):

| Fil | Hur den anvander kommunkrav | Vad den satter/laser |
|---|---|---|
| tests/test_ad_fasad_136.py | `p.route('**/api/actions/kommunkrav/**')` + `ELD_KOMMUNKRAV = {...}` i `page.evaluate` | `fasad_text` |
| tests/test_befintlig_skorsten_424.py | `p.route` + direkt satter `ELD_KOMMUNKRAV` | `fasad_text`, `fasadritning_niva_per_rokkanal` |
| tests/test_steg4_rader_414.py | `p.route` + `ELD_KOMMUNKRAV = {...}` | `fasad_text`, `fasadritning_niva_per_rokkanal` |
| tests/test_skorsten_bredd_529.py | `p.route` + `ELD_KOMMUNKRAV = {...}` | `fasad_text`, `fasadritning_niva_per_rokkanal` |
| tests/test_fasad_steg2.py | `p.route` + `ELD_KOMMUNKRAV = {...}` | `fasad_text`, `fasadritning_niva_per_rokkanal` |
| tests/test_justeringar_376.py | `p.route` + `ELD_KOMMUNKRAV = {...}` | `fasad_text`, `fasadritning_niva_per_rokkanal` |
| tests/test_fasad_forhandsvisning_463.py | `p.route` + `ELD_KOMMUNKRAV = {...}` | `fasad_text`, `fasadritning_niva_per_rokkanal` |
| tests/test_fasadritning_vy138.py | `p.route` + `ELD_KOMMUNKRAV = {fasad_text, niva_per_rokkanal}` | ovanstaende |
| tests/test_stegmatare_rokkanal.py | `p.route` + `ELD_KOMMUNKRAV = {...}` | ovanstaende |
| tests/test_rattning_416.py | `p.route` + `ELD_KOMMUNKRAV = {...}` | ovanstaende |
| tests/test_rattning_425.py | `p.route` (satter ej globalen manuellt) | - |
| tests/test_genomforing_steg_577.py | `p.route` + `window.ELD_KOMMUNKRAV = {...}` | ovanstaende |
| tests/test_ag2_pilotrutan.py | `p.route` + routesvarsnycklar | `fasad_text`, `fasadritning_niva_per_rokkanal` |
| tests/test_skydd_632.py | `client.get('/api/actions/kommunkrav/...')` | testar att VITLISTA haller |
| tests/test_skydd_632b.py | samma | -"- |
| tests/test_kommunprofil_2321_615.py | `fasadritning_niva_per_rokkanal(_KOD, 'eldstad')` direkt mot servermodul | server-facit |
| tests/test_fasad_niva.py | `fasadritning_niva_per_rokkanal` direkt mot modul | server-facit |
| tests/test_js_regellogik.py | `_FORBJUDET` innehaller 'fasadritning_niva_per_rokkanal', 'niva_per_rokkanal', 'fasad_text' | sparr mot JS |
| scripts/e2e_*.py (ca 20 st) | `page.expect_request(lambda r: '/api/actions/kommunkrav/0160' in r.url)` | sync-punkt, laser inte body |
| scripts/bilder_424.py, 434.py, 472.py | `p.route` + `ELD_KOMMUNKRAV = {...}` | manuella bildtagningar |
| scripts/mat_264.py, sess284_shot.py, bilder_466.py, baslinje_466.py, bevis_265.py | `wait_for_function('ELD_KOMMUNKRAV !== null')` | sync-punkt |

Lassjalvligt pa pilot-tester (urval): tester som anvander globalen `ELD_KOMMUNKRAV` ar antingen (a) grannlat for att initieringen ska kora klart (via `wait_for_function`) eller (b) satter in en mockad `{fasad_text, niva_per_rokkanal}`-struktur fore egen interaktion. Ingen test laser faltet efter det, eftersom kodvagen ar dod.

**Kanda rester (STATUS.md):** Inga kundatester vantar pa payload-innehallet. Det ar sync-vantan som ar kanslig: om vi tar bort fetchen behovs annan sync-punkt (t.ex. `/api/eldstad/fasadval`).

Nyckelord: inventering

Status: OK

### 3. C2d - A-matt-grans + innervagg-steg + befintlig-hojd

**Nuvarande rader i `static/js/eldstad.js`:**

```
588: var ELD_AMATT_MAX_M = 6.0;
819-821: dra-position klampas till L > ELD_AMATT_MAX_M -> dra till 6.0
1897: text-input klampas: if (v > ELD_AMATT_MAX_M) v = ELD_AMATT_MAX_M
1909: snap tillbaka inom poly -> Math.min(ELD_AMATT_MAX_M, ...)

877: var ELD_INNERV_AVST_DEFAULT_M = 0.50;
878: var ELD_INNERV_AVST_MIN_M = 0.05;
879: var ELD_INNERV_AVST_MAX_M = 0.95;
880: var ELD_INNERV_AVST_STEG_M = 0.05;
904-906: round steg + klampa min/max i _eldInnervRunda
930/939/1109: default 0.50 nar sidor ar kanda
1124-1125: +/- knappar disable vid grans
1193/1197: stega ett steg i _eldJusteraInnervAvst

4558: ['eld-befintlig-hojd-m', 'eld-befintlig-hojd-r', 0.3, 5.0]  (klamp i range<->text)
```

**I DOM (`static/index.html`):**

```
882: <input id='eld-befintlig-hojd-r' type='range' min='0.3' max='5.0' step='0.1' ...>
1047-1048: eld-amatt-m (text) - INGEN min/max HTML-attribut
```

Innervagg-stegen har *inte* egna HTML-attribut i index.html (sattset i JS via `_eldInnervRunda`).

**Servervalidering (fil:rad):**

| JS-grans | Server-motpart | Samma varden? |
|---|---|---|
| `ELD_AMATT_MAX_M = 6.0` (eldstad.js:588) | ingen | **Nej** - `startklart/routes/eldstad.py:350-374` beraknar `_amatt_m` fran geometri men validerar inte mot 6.0. Gransen ligger enbart pa klienten. |
| `ELD_INNERV_AVST_MIN/MAX = 0.05/0.95` (877-879) | `startklart/routes/eldstad.py:524-528` (`_parse_innervagg_avstand_m`): `if sf < 0.05 - 1e-6 or sf > 0.95 + 1e-6: raise 400` + steg via `round(sf * 20.0) / 20.0` | **Ja** - dubblerad validering. |
| `0.3..5.0` for `eld-befintlig-hojd-m` (eldstad.js:4558 + index.html:882) | `startklart/routes/eldstad.py:297-300`: `if not 0.3 <= float(befintlig_skorsten_hojd_over_tak_m) <= 5.0: raise 400 'befintlig_skorsten_hojd_over_tak_m: 0,3-5,0 m'` | **Ja** - dubblerad. HTML-attributen `min=0.3 max=5.0` syns andra i DOM. |

Status: OK

### 4. C2e - skorstenbredd-markering

Nuvarande rader i `static/js/eldstad.js`:

```
2893: var _eldSkorstenYtterMatt = null;
2574, 2885-2886, 3024, 3137: lases/satts fran produktdata (ytterbredd)
2825: _eldFasadJust = { ..., skorstenbredd: false } (lokal dict for om rutan ar justerad)
3020-3030:
  var sbTxt = String(sbEl.value || '').replace('.', ',');
  var harYtterMatt = (_eldSkorstenYtterMatt && typeof _eldSkorstenYtterMatt === 'number');
  var sbMark;
  if (_eldFasadJust.skorstenbredd) sbMark = 'justerat';
  else if (harYtterMatt) sbMark = 'tillverkarens uppgift';
  else sbMark = 'standardm\u00e5tt';
  sbRad.textContent = 'Skorstenens bredd ' + sbTxt + ' m (' + sbMark + ')';
  if (sbHint) sbHint.style.display = (!_eldFasadJust.skorstenbredd && !harYtterMatt) ? '' : 'none';
4358, 4366, 4428: _eldSkorstenYtterMatt sattsan/nollas vid produktval
```

**I DOM (`static/index.html`):**

```
859: Skorstenens bredd 0,25 m (standardmått)       (fallback-text)
869: <div class='field-hint' id='eld-skorstenbredd-standardhint'>Standardmått – justera till verkligt mått</div>
```

Standard-matten (0,25 m) och texten "Standardmått"/"standardmått" ligger i HTML-filen som fallback. Texten "tillverkarens uppgift" och "justerat" sammans stalls i JS. Reglerna bakom markeringen bestar av tva JS-flaggor (`_eldFasadJust.skorstenbredd`, `_eldSkorstenYtterMatt` ar num).

**Servermotpart:** ingen - servern kanner bara till det skickade varde (`skorstenbredd_m`). Ingen `justerat/tillverkarens uppgift/standardm` text byggs i servern.

Status: OK

### 5. Testfiler per delsteg

**C2f (ELD_KOMMUNKRAV-paloaden flyttas/tas bort):** tests/test_ad_fasad_136.py, tests/test_befintlig_skorsten_424.py, tests/test_steg4_rader_414.py, tests/test_skorsten_bredd_529.py, tests/test_fasad_steg2.py, tests/test_justeringar_376.py, tests/test_fasad_forhandsvisning_463.py, tests/test_fasadritning_vy138.py, tests/test_stegmatare_rokkanal.py, tests/test_rattning_416.py, tests/test_rattning_425.py, tests/test_genomforing_steg_577.py, tests/test_ag2_pilotrutan.py, tests/test_skydd_632.py, tests/test_skydd_632b.py, tests/test_js_regellogik.py; i tests ovan plus: tests/test_rokror_forifyllning_211.py, tests/test_handlingar_spinner_kundflode_186.py, tests/test_skorstenar_ofiltrerade_500.py, tests/test_paket_a_466.py, tests/test_skorstenslista_ofiltrerad_512.py, tests/test_visa_skorsten_472.py, tests/test_matt_ruta_189.py, tests/test_stosledtext_219.py, tests/test_ordning_steg3_284.py, tests/test_rokror_stos150_282.py, tests/test_faktaruta_rokror_387.py, tests/test_skorsten_ren_473.py vantar pa `wait_for_function('ELD_KOMMUNKRAV !== null')`.

**C2d (A-matt-grans + innervagg-steg + befintlig-hojd):** tests/test_befintlig_skorsten_424.py, tests/test_hojdreglage_449.py, tests/test_matt_ruta_189.py, tests/test_stegmatare_rokkanal.py, tests/test_handlingar_spinner_kundflode_186.py, tests/test_rattning_425.py, tests/test_mejl_kund_541_playwright.py (eld-befintlig-hojd); A-matt-gransen testas ej med namn, kommer slas i `tests/test_genomforing_steg_577.py` vid drag.

**C2e (skorstenbredd-markering):** tests/test_skorsten_bredd_529.py (primart), tests/test_not_under_nock_618.py, tests/test_fasadvarning_varfor_589.py, tests/test_matpunkt_546.py.

Status: OK

## BEV - plan och rekommendation

### C2f - ELD_KOMMUNKRAV-paloaden

(a) **Vad som flyttas/tas bort:** 
- Ta bort `var ELD_KOMMUNKRAV` + fetchen i `eldstad.js:6-75` (`eldFetchKommunkrav`). Byt callsite `startEldstad` (rad 85-95 omkring) mot direkt `eldUpdateRokkanal()`-triggning efter kommunbyte (eller ta bort anropet - allt som `eldUpdateRokkanal()` anvander laser `/api/eldstad/fasadval`, inte den globala).
- Ta bort routen `/api/actions/kommunkrav/{kod}` i `startklart/routes/actions.py:62-71`.
- Ta bort `startklart/skydd/urval.py` + importer. VITLISTA behovs inte langre.
- Tester som mockar `p.route('**/api/actions/kommunkrav/**')` ska stroppas och `wait_for_function('ELD_KOMMUNKRAV !== null')` bytas mot `wait_for_function('typeof eldFasadvalHamt === "function"')` eller lamplig fasadval-sync.

(b) **Facit-metod (som 638/663):** Ingen regelfacit behovs - paloaden ar inte langre last. Testfacit = "endpoint ger 404". Lagg till `tests/test_skydd_676_kommunkrav_borttagen.py` som verifierar `GET /api/actions/kommunkrav/0160 -> 404` + att inga JS laser `ELD_KOMMUNKRAV` (utoka `_FORBJUDET` i `test_js_regellogik.py` med `ELD_KOMMUNKRAV`, `/api/actions/kommunkrav`).

(c) **Tester for raden 'Tillatna testandringar':** 25-30 testfiler enligt listan ovan + alla `scripts/e2e_*.py` som vantar pa `/api/actions/kommunkrav/<kod>` (ca 20 st). Scripts behover inte alltid uppdateras om de inte kors i CI, men det ska namnas explicit.

(d) **Risk:** Medel-hog. Paverkar enormt manga testfiler, varav flera ar riktade (bild-tagningstester, 136/424/529/577 osv). Ny sync-metod maste visa sig fungera i wait-logiken.

(e) **Skyddsvarde:** Medel. Nagot av vardet ar att ta bort en route som konkurrent kan skrapa (fasad_text per 290 kommuner). I nulaget ar den ocksa en rate-limit-sond via `_tak.rakna_kommun`. Fasad_text syns dock andra i `/api/eldstad/fasadval`-svaret (via `fasadval._hint_text`) -- "Kommunen begar: " + text visas i hint. Sa den egentliga regeltextet syns andra. Skyddsvarde sanks till **lagt-medel**: routen ar en alternativ ingang, men infon syns via andra vagen om man gissar rokkanal + kommun.

(f) **Uppskattad storlek:** Ca 10 rader JS bort, ca 15 rader Python bort (routes/actions.py + skydd/urval.py), ca 30 testfiler justerade (sync-mocks). Tangrat ~1 session (stor diff pa grund av tester, liten pa produkt).

### C2d - A-matt-grans + innervagg-steg + befintlig-hojd

(a) **Vad som flyttas/tas bort:**
- `ELD_AMATT_MAX_M = 6.0` kan stanna (det ar ett UX-max), men valideringen bor flyttas till servern (lagg till `if _amatt_m > 6.0: _amatt_m = 6.0` i `startklart/routes/eldstad.py:360` eller fel 400). Dvs: lat JS klampa i drag (UX) men lita INTE pa klienten.
- `ELD_INNERV_AVST_*` kan stanna (UX-stega), servern validerar redan.
- `0.3..5.0` for befintlig hojd finns redan i server + HTML-attribut; `eldstad.js:4558`-tabellen kan tas bort (eller lamnas som UX-klampa).

(b) **Facit-metod:** Tva server-facit (`tests/test_676_amatt_grans.py`, `tests/test_676_innervagg_grans.py`): matris av inkommande varden -> accepterat/400 med exakt felmeddelande. Kor direkt mot `/api/generate/eldstad` eller `/api/eldstad/forvarm` via `TestClient`.

(c) **Tester for 'Tillatna testandringar':** tester under punkt 5 ovan + ny test_676_*.

(d) **Risk:** Lag. A-matt-gransen i servern ar en ny begransning, men geometriskt kommer inte dra-positionen klampas utanfor polygonen anda. Innervagg + befintlig hojd ar redan server-validerad - bara JS-dubbletten tas bort.

(e) **Skyddsvarde:** **Lagt**. Gransvardena syns i DOM (`min/max/step` pa range-inputs) eller i servens felsvar. Att flytta gransen avslojar fortfarande samma varde om en ovanlig varde provas. **Men** att saknad serverkontroll pa A-matt (`6.0 m`) ar en liten riktig lucka: servern godtar idag `a_matt_m > 6.0` fran klienten. Lonar sig som enkel sakerhetsfix.

(f) **Uppskattad storlek:** ~5 rader Python (A-matt-klamp), ~30 rader JS orort (bara UX), ~40 rader test. Delsession.

### C2e - skorstenbredd-markering

(a) **Vad som flyttas/tas bort:**
- `sbMark`-logiken pa eldstad.js:3024-3029 ar en tre-vags-UI-text. Tag bort till servern: lat `/api/eldstad/fasadval` (eller `/api/eldstad/fasad_forhandsvisning`) returnera `skorstenbredd_rad_text` som stranget "Skorstenens bredd X,XX m (markering)". Det kraver dock att servern kanner `_eldFasadJust.skorstenbredd` - **som bara finns pa klienten**. Dvs: skicka in `justerat: true/false` till servern och lat den gora texten.
- `_eldSkorstenYtterMatt` kan stanna pa klienten (ren produktkontextvarible).

(b) **Facit:** `tests/test_676_skorstenbredd_mark.py`: (harYtterMatt, justerat) -> text ("justerat"/"tillverkarens uppgift"/"standardm\u00e5tt").

(c) **Tester for 'Tillatna testandringar':** test_skorsten_bredd_529.py plus ny test_676_*.

(d) **Risk:** Medel. Visningstext ligger djupt in i `eldFasadForhandsvisa`-renderingen; byts klient-logik mot serverfalt maste ordningen (text kommer i fasad_forhandsvisning-svaret) bevisas.

(e) **Skyddsvarde:** **Lagt**. Texten ar kosmetisk, avslojar bara intern tillverkar/standard-sortering. Standard-fallback-texten "Standardmått – justera till verkligt mått" ligger andra i `index.html:869` och kan last av vem som helst.

(f) **Uppskattad storlek:** ~15 rader JS, ~20 rader Python, ~30 rader test. Mindre delsession.

### Rekommenderad ordning

1. **C2d A-matt-grans sakerhetsfix** - 5 rader Python, inget UI-brott. Enkelt forsta steg.
2. **C2f ELD_KOMMUNKRAV-paload bort** - storst skyddsvinst (route + payload borttagen), men stor diff i tester. Gor efter C2d men fore minifiering.
3. **C2e skorstenbredd-markering** - lag risk, lag vinst. Gor sist.
4. **C2d innervagg + befintlig-hojd** - rent UX-dupletter; valfria att rora. Kan lamnas eftersom servern redan validerar.

**Lonar sig C2d och C2e fore minifiering?**
- **C2d: Nej**. Vardena (0.3, 5.0, 6.0, 0.05, 0.95) syns ovriga vagar (DOM-attribut, 400-svar). Minifiering doljer symbolnamnet (`ELD_AMATT_MAX_M`), inte talet. Skyddsvinsten av att flytta ar laga. Enda vinsten ar sakerhetsfixen pa A-matt som ar en halv dags Python.
- **C2e: Nej**. Textkonstanten "tillverkarens uppgift"/"standardmått" syns oavsett minifiering (strangar minifieras inte). Flytt ger medelvinst.
- **C2f: Ja**. Enda som ger direkt vinst eftersom route + nyckelnamn + text per kommun forsvinner helt. Minifiering hjalper inte - strangen `fasad_text` far endast skyddas genom att faktiskt sluta skickas.

**Sammanfattande rekommendation:** Gor C2f forst (storsta skyddsvinsten), C2d sakerhetsfix (lag, snabb), skippa C2e tills efter minifieringen. Sedan minifiering.

Nyckelord: SAMLAT

Status: OK

## Forslag

- Borja C2f med en enkelt steg: ta bort fetchen + globalen i `eldstad.js` **utan** att ta bort routen. Da gar tester enskilt att uppdatera utan risk att servern faller. Ta bort routen i foljande session nar sync-metoden ar etablerad.
- Innan C2f: utoka `tests/test_js_regellogik.py:_FORBJUDET` med `ELD_KOMMUNKRAV` och `/api/actions/kommunkrav` sa regresskyddet raknar.
- A-matt-sakerhetsfixen (servervalidering `a_matt_m <= 6.0`) kan rullas som egen kort delsession utan JS-andring. Inget kundflode paverkas.
- Inte ratt att satsa resurser pa C2d innervagg + befintlig-hojd eller C2e innan minifiering. Vardet dar ar kosmetiskt.

## Slut

```
HEAD main   : 4f4bf8c084c2a584edfecb4b5db99320cdad1e4e
origin/main : 4f4bf8c084c2a584edfecb4b5db99320cdad1e4e
git status  : nothing to commit, working tree clean
```

VPS ej kontrollerad.

SAMLAT
