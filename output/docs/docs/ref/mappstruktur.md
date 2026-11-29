# Mappar och filer i repot

> Flyttat ordagrant ur CLAUDE.md i session 100. Läses vid behov, se Referensfiler i CLAUDE.md.

## Mappstruktur

```
startklart/
  server.py           FastAPI app-instans, CORS, StaticFiles, include_router()
  deps.py             Delade beroenden: lm-instans, OUTPUT_DIR, fetch_vagar(), fetch_ortofoto()
  db.py               Neon-anslutning (psycopg_pool), query(), execute(), DatabaseUnavailable
  storage.py          Dual-backend storage: R2 (boto3) eller lokal disk; put/get/exists/delete
  config.py           Konstanter, URL:er, env-variabler
  routes/             APIRouter-moduler (en per domän)
    core.py             GET / (HTMLResponse, ersätter ?v=20260824 med startup-time token för cache-busting), GET /health
    fastighet.py        POST /fastighet/search, GET /ortofoto
    actions.py          GET /api/actions, POST /api/actions/resolve
    attefall.py         POST /validate, POST /generate, POST /submit/prepare
    rivning.py          POST /api/generate/rivningsplan, kontrollplan_rivning, situationsplan_rivning (async multipart, fasad_foto)
    eldstad.py          POST /api/generate/eldstad (multipart/form-data med DoP-uppladdning)
    solceller.py        POST /api/generate/solceller
  actions/            ACTION_REGISTRY + resolver för åtgärdstyper
  api/                Externa API-klienter
    auth.py             Token-hantering
    lantmateriet.py     LMClient (STAC, dl1, ortofoto)
  generators/         PDF/PNG-generatorer
    situationsplan.py       Inkl. `kartram_bounds(fastighet_bounds, skalor, marginal)` som ger SWEREF-utsnittet f\u00f6r kartramen (A4@1:500 = 148.5 \u00d7 105 m). Anv\u00e4nds av routes/eldstad.py for att h\u00e4mta ortofoto som fyller ramen.
    kundguide.py            `generate_kundguide(...)` bygger dict + anropar `rita_kundguide`. Signatur of\u00f6r\u00e4ndrad; all layoutkod flyttad till `kundguide_layout.py`. Session 95.
    kundguide_layout.py     Ritar guiden med reportlab canvas + Inter-typsnitt; krymper avstand/text stegvis for att rymma pa en sida (lagsta skala 0.82). Fran spec (output/spec/95b_guide/), ren ASCII, of\u00f6r\u00e4ndrad.
    fonts/                  Inter-Regular/Medium/SemiBold/Bold.ttf + OFL.txt (SIL Open Font License).
    planritning.py
    planritning_inomhus.py  Eldstad-placering inomhus (klick-canvas)
    fasadritningar.py
    sektionsritning.py
    kontrollplan.py
    kontrollplan_eldstad.py
    kontrollplan_rivning.py
    rivningsplan.py
    takplansritning.py      Takplan uppifrån med solpaneler
    teknisk_beskrivning.py
  dop/                DoP-skördeflöde (prestandadeklarationer)
    parser.py           parse_dop(pdf_bytes) -> dict med konfidens per fält; _dela_modeller; _strip_tillverkare
    katalog.py          hamta_katalog/hamta_anvisningar -> list[dict]; _KALLOR-dict med källor
    anvisning.py        parse_anvisning(pdf_bytes) -> dict med rokror_diameter_mm, vikt_kg
    klassificering.py   finn_kollisioner, prim_orsak, ar_grupperbar
    standard.py         er_stod_standard, grupp_fran_en_standard, KATALOG/VARIANT_SUFFIX_TOKENS
  rules/              Regelmotor (PBL-validering)
    attefall.py
    brandskydd.py
    produktdata.py      Validering av eldstad/skorsten-data (gränsvärden, normalisering, varningar)
    kommunkrav.py       krav_for(kommun_kod, arendetyp) → dict med kommunspecifika krav; default + override per kod
  utils/
    coordinates.py    SWEREF↔WGS84-transformering
migrations/           SQL-migrationer (kors med scripts/migrate.py)
scripts/
  migrate.py                Kör migrations/ i ordning, idempotent; --dry-run listar okörda
  skorda_dop.py             CLI: ladda ner DoP-PDF:er, sha256-dedup, JSONL-logg
  skorda_anvisning.py       CLI: ladda ner monteringsanvisningar, uppdatera kandidat-rader i DB
  varm_kartdata.py          Varmar fastighetsindelning + byggnader for alla kommuner med byggr-selektorfil (session 100)
  dop_textrader.py          Las-only: visar 25 forsta rader + nyckelord ur AVVISAD-dokument i dop_nummer_forslag.csv (session 100)
  parser_mot_register.py    Las-only: jamfor dop_nummer-parsern mot registret, skriver output/e2e_101/parser_mot_register.csv (session 101)
  e2e_100_webb.py           Playwright: webbflode for 0160 LAHALL 12:9 inkl. forhandsvisning (session 100)
  e2e_101_webb.py           Playwright: synlig kontroll av knappen 'Skickat' med route-mock for /api/mejl/skicka (session 101)
  backfill_en_standarder.py Engångsskript: fyllde en_standarder/kalla_falt i specs för 71 rader
  backfill_verifierad_av.py Engångsskript: verifierad_av + datum för 193 historiska rader; benamning-fix f532b978; --apply kräver
  kontrollera_integritet.py Läs-only: 17 kontroller (R2-täckning, sha256, dubbletter, obligatoriska fält, validate_produktdata, verifierad_av, rokror ej ytterdiameter, kalla_falt, soknamn-kollisioner, kandidat-status)
  omvardera_status.py       Dry-run/apply: kandidat→verifierad enligt _status_for; --apply --bekrafta N; nedgradering sker aldrig
  skapa_permeter_rader.py   SMOOTH (5 rader, kördes 2026-09-19) + AIR (6 rader, kördes 2026-09-19); --variant [smooth|smooth-air|both]; dry-run default
  fixa_ytterdiameter.py     Engångsmigration (kördes): 118 rader ytterdiameter → stos_ytterdiameter_mm
  stada_modellnamn.py       Engångsskript: split av 9 Contura-multimodell-rader + omdöpning av i8 i8g cosi → i8 Cosi; dry-run default, --apply kräver
  granska_dop.py            ⚠️ DEPRECATED — ersatt av admin-UI; saknar ar_grupperbar-filter
static/
  index.html          Frontend (enbart HTML-markup + link/script-taggar)
  css/
    main.css          All CSS
  js/
    ui.js             Gemensamma UI-hjälpare, CATS-data, showCats/showActions
    api.js            API-basURL (var API)
    kommuner.js       KOMMUNER-array (290 kommuner, kod+namn), sorterade A-Ö, populerar alla kommun-selects vid load (förvalt 0160 Täby)
    map.js            Leaflet-initiering, lager, byggnadsselektion
    wizard.js         Wizard-navigation (wizStep, kbWizStep, eldWizStep, solWizStep)
    attefall.js       Komplementbyggnad-logik (kbSearch, kbGenerate)
    eldstad.js        Eldstad-logik (eldGenerate, eldReset, canvas, manuell produktinmatning)
    rivning.js        Rivnings-logik (rvSearch, doGenerate)
    solceller.js      Solceller-logik (canvas, drag-drop, solGenerate)
data/                 Cache (GeoPackages) — ignorerad av git
output/               Genererade handlingar — ignorerad av git
```
