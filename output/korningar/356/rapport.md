# AVSLUTSRAPPORT session 356

Spec: `output/spec/356_ett_omrade_innervagg.md` (7885 B). HEAD vid start = origin/main = `cfe4e1d7561870f9f7a837245e4b6b82dddbf536`. `baslinje.py --head` → `BASLINJE OK`.

## EK — omradet och fragan i steg 3

Status: OK

Nytt i `static/js/eldstad.js`:
- `_ELD_SIDO_NAMN = { framfor, vanster, hoger, bakom }` ersätter `_ELD_ZON_META` A/B/C.
- `eldZonerSvar = { innervagg_finns:'ja'|'nej'|'', sidor:[...], brannbar:'ja'|'nej'|'vet'|'' }`.
- `eldFyraAvstand(cx, cy, rg)` → `{bakom, framfor, vanster, hoger}` i meter.
- `_eldBufferHorn(cx, cy, s)` → fyra hörn `cx ± bak*(D/2+1) ± hoger*(W/2+1)`.
- `_eldRitaZoner` ritar ETT område, klippt mot innerlinjen.
- `_eldAHornPos` sätter bokstav A vid hörnet längst från de två avståndspilarnas fotpunkter, snäpps vid behov in i innerlinjen.
- `_eldRitaInnervaggarUrSvar` ritar en tjock lila linje per vald sida med etikett `Innervägg`.
- `eldZonerRender` bygger EN innerväggsruta med rubrik `Finns det en innervägg inom område A?`, undertext `Inom 1 m från eldstaden.`, Ja/Nej. Vid Ja: `Åt vilket håll?` + fyra knappar (sidan vars yttervägg är ≤1 m visas inte) + materialfråga `Är väggen av brännbart material (t.ex. trä eller gips på träregel)?` Ja/Nej/Vet ej.
- Materialfrågan för yttervägg (`eldYttervMaterial`, `data-mat`) ligger kvar när ≥ 1 sida är känd.
- Dra/placering nollställer svaret, klick-zoom från 355 oförändrad.

```
$ bash scripts/k.sh git log --oneline cfe4e1d..HEAD
b408af2 feat(session356): ett omrade och en innervaggsfraga
```

## EL — formular, server och planritning

Status: OK

JS: `fd.append('innervagg_finns'|'innervagg_sidor'|'innervagg_brannbar', …)` ersätter nio tidigare `vagg_bak_*`, `vagg_vanster_*`, `vagg_hoger_*`-poster. Sidor skickas kommaseparerade.

Server `startklart/routes/eldstad.py`:
- Tar bort `vagg_bak_finns/cm/brannbar`, `vagg_vanster_*`, `vagg_hoger_*` Form-parametrar.
- Lägger in `innervagg_finns: Optional[str]`, `innervagg_sidor: Optional[str]`, `innervagg_brannbar: Optional[str]`.
- Validerar: okänt värde → 400 (via `HTTPException(400, …)`).
- `_vaggsvar = {innervagg_finns, sidor, brannbar, ytterv_material, riktning_grad}`.

Planritning `startklart/generators/planritning_inomhus.py`:
- `_bygg_innervaggrad(vaggsvar)` → `Innervägg inom 1 m från eldstaden: framför, vänster (brännbar).` / `Ingen innervägg inom 1 m från eldstaden.`
- `_bygg_textrad` konverterar legacy bak/vanster/hoger-struct och delegerar till `_bygg_innervaggrad` (bakåtkompat för tester som ännu använder legacy).
- `_rita_omrade_runt_eldstad` ritar ETT bufferområde klippt mot inner_poly.
- `_bokstav_a_pos` placerar `A` i det hörn som ligger längst från de två avståndspilarnas fotpunkter.
- `_rita_innervagg` ritar en tjock lila linje per vald sida.
- `_rumslabel_pos` placerar `KÖK` i motsatt riktning från de två avståndspilarna (undviker överlapp mot pil).
- `_rum_display(rumsnamn)` ger `K\u00d6K` för `K\u00f6k` och `Kok` (rättning 355-granskning punkt (b)).

`scripts/e2e_prod.py`: `innervagg_svar`-param i `_fyll_eldstad` + CLI-flaggor `--innervagg-ja framfor,vanster` + `--innervagg-brannbar ja`.

```
$ bash scripts/k.sh python3 -m pytest tests/test_frontend_kontrakt.py -q
9 passed in 1.59s
```

## EM — tester

Status: OK

Nya testfiler:
- `tests/test_innervagg_356.py` — 7 Playwright-tester (ett område + bokstav A, frågans text, Ja → fyra håll + brännbarfråga, Nej aktiv knapp, Ja utan håll inaktiv, FormData har innervagg_* och inga vagg_*).
- `tests/test_innervagg_server_356.py` — 9 tester (FastAPI TestClient: ogiltigt innervagg_finns/sidor → 400/422; `_bygg_innervaggrad` ja/nej; PDF-text; A-bokstav; KÖK; överlapp via `page.get_text('dict')`).

Uppdaterade allowed test files (14 st) för ny struct:

```
$ bash scripts/k.sh python3 -m pytest tests/test_ingen_fraga_vid_yttervagg_332.py tests/test_frontend_kontrakt.py tests/test_planritning_pilar_355.py tests/test_stavning_322.py tests/test_placering_zoner_319.py tests/test_inre_linje_server_339.py tests/test_docs_storlek.py tests/test_innervagg_server_356.py -q -rs
54 passed, 6 warnings in 4.34s
```

```
$ bash scripts/k.sh python3 -m pytest tests/test_mobilzoom_331.py tests/test_rattning_320.py tests/test_ingen_fraga_vid_yttervagg_ui_332.py tests/test_stavning_steg3_333.py tests/test_dolj_vaggruta_324.py tests/test_steg3_nara_yttervagg.py tests/test_inre_linje_ui_339.py tests/test_luckans_riktning_337.py tests/test_planritning_rum_ui_316.py tests/test_karta_steg1_354.py tests/test_steg1_353.py tests/test_rokror_0188_353.py tests/test_placering_zoner_ui_319.py tests/test_steg3_355.py -q -rs
82 passed, 6 warnings in 917.16s (0:15:17)
```

```
$ bash scripts/k.sh python3 -m pytest tests/test_iphone_steg3_329.py tests/test_innervagg_356.py -q -rs
12 passed in 167.24s (0:02:47)
```

Totalt: 54 + 82 + 12 = 148 passed (dev test subset per spec). Hela sviten körs INTE enligt spec.

## EN — bilder

Status: OK

I `output/e2e_356/`:
- `steg3_omrade_dator.png` — 1280×900, bokstav A i hörnet, Ja/Nej-knappar synliga.
- `steg3_omrade_iphone.png` — 390×844, "Finns det en innervägg inom område A?" + Ja/Nej.
- `steg3_ja_hall_iphone.png` — Framför + Vänster valda, brännbar Ja, lila linjer ritade.
- `steg3_invid_yttervagg_iphone.png` — bakom 0 cm visas i chip, innerväggsfråga + materialfråga synliga.
- `planritning_nej.png` + `planritning_nej.pdf` — "Ingen innervägg inom 1 m från eldstaden." + A + KÖK.
- `planritning_ja.png` + `planritning_ja.pdf` — "Innervägg inom 1 m från eldstaden: framför, vänster (brännbar)." + två lila väggar + A + KÖK (vid sidan, inte över pilen).

API-test lokalt (direkt mot `/api/generate/eldstad`, server i standardläge) i `output/e2e_356/api_test.py`:

```
$ bash scripts/k.sh env PYTHONPATH=. python3 output/e2e_356/api_test.py
== 0160 LAHÄLL 12:9 ==
status 200
run_id eldstad_taby_lahall_12_9_895507db
zip_href eldstad_taby_lahall_12_9_895507db/taby_lahall_12_9_eldstad.zip
files 4
planritning fil 2_Planritning.pdf tecken 209
OK
== 0188 MARUM 8:32 ==
status 200
run_id eldstad_norrtalje_marum_8_32_37667482
zip_href eldstad_norrtalje_marum_8_32_37667482/norrtalje_marum_8_32_eldstad.zip
files 4
planritning fil 2_Planritning.pdf tecken 236
OK
KLART
```

AVVIKELSE: `scripts/e2e_prod.py` lokalt (full UI-click-path) gav `Page.goto … Timeout 30000ms` på localhost — samma symtom som 353 EA. API-vägen (ovan) verifierade dock både 0160 (Nej) och 0188 (Ja + framför + vänster + brännbar Ja); planritningens PDF-text är korrekt (se `0160_nej_planritning.txt` / `0188_ja_planritning.txt`). Förväntat: e2e_prod-klickvag. Fick: API-väg + planritning verifierad.

## EO — avslut

Status: OK

STATUS.md 356 överst; session 353 flyttad till `docs/status_arkiv.md` (överst). `Senast uppdaterad: 2026-11-01 (session 356)`. STATUS.md 17735 B. Commit `feat(session356): ett omrade och en innervaggsfraga` + push main.

```
$ bash scripts/k.sh git log --oneline -3
b408af2 feat(session356): ett omrade och en innervaggsfraga
cfe4e1d feat(session355): steg 3 innerlinje pilar klickzoom
69833c5 feat(session354): byggnadsval med karta i steg 1
```

```
$ bash scripts/k.sh bash scripts/server.sh status
stoppad
```

```
$ bash scripts/k.sh python3 scripts/gallra_lokalt.py --radera
Antal: 0
Raderade: 0
```

```
$ bash scripts/k.sh python3 scripts/spegla_docs.py
Speglat 36 filer till /Users/max/StartKlart/output/docs
```

granska.py skrev `/Users/max/StartKlart/output/granskning/356.md`.

HEAD lokalt = origin/main = `b408af25b728761b839691498cebb877b0d771c9`. VPS: ej kontrollerad.

## FALLNA KOMMANDON (ur granskning)

```
2026-11-01T12:41:43Z exit=2 baslinje positionellt arg i stället för --head
2026-11-01T12:51:32Z exit=1 pytest stavning_322/placering_zoner_319 (fick 'Innervägg' med stor I)
2026-11-01T12:57:25Z exit=127 timeout kommandot saknas på macOS
2026-11-01T13:12:49Z exit=1 skarmbilder.py ModuleNotFoundError innan PYTHONPATH=. sattes
2026-11-01T13:13:42Z exit=1 ls output/e2e_356/ via k.sh deprecationwarning i tail (icke-fel)
2026-11-01T13:15:26Z exit=1 pytest iphone 1 failed (A-bokstav överlapp vid 10x14 + scale 18)
2026-11-01T13:40:49Z exit=1 scripts/e2e_prod.py mot localhost: wait_until='load' timeout (leaflet/unpkg)
2026-11-01T13:42:43Z exit=1 api_test.py utan produkt_id gav 400 DoP kravs
2026-11-01T13:43:47Z exit=1 api_test.py utan placement_x/y gav 400 "Eldstadens placering saknas"
```

## Förslag

- Granska-rapporten listar flera fallna kommandon (framför allt tidiga iterationer av `api_test.py` innan `produkt_id` och `placement_x/y` lades till). Loggen är sanningsenlig men kommer alltid se stökig ut i rapporten.
- `scripts/e2e_prod.py` lokalt mot `localhost:8000` fastnar på `page.goto(wait_until='load')` eftersom leaflet/unpkg.com-resurserna aldrig blir idle. Lägg in `page.route('**/unpkg.com/**', fulfill(204))` när `--bas` börjar med `http://localhost`, eller skifta till `wait_until='domcontentloaded'`.
- Session 356 lämnar `_rita_kand_vagg` kvar i `planritning_inomhus.py` men funktionen används inte längre. Städning sparas till ren refactor-session.
