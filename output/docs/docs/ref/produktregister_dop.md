# Produktregistret, prestandadeklarationer (DoP) och produktdata

> Flyttat ordagrant ur CLAUDE.md i session 100. Läses vid behov, se Referensfiler i CLAUDE.md.

## Produktregister (databas + storage)

**Databas:** Neon Postgres. Anslutning via `startklart/db.py` med `psycopg_pool.ConnectionPool` (lazy-initierad). Exponerar `query(sql, params, timeout=None) -> list[dict]`, `execute(sql, params)` och `transaction()` contextmanager (yield conn, commit/rollback). Ingen kod utanför `db.py` importerar psycopg direkt. `READ_TIMEOUT = 3.0` (exporterad konstant) — används av listendpoints som snabb-timeout för att undvika att Neon cold-start blockerar i 17+ sekunder; `psycopg.OperationalError`/`InterfaceError` konverteras automatiskt till `DatabaseUnavailable`.

**Tabeller** (`migrations/001_produktregister.sql`, `002_dop_standard.sql`, `003_varumarke.sql`):

| Tabell | Kolumner (urval) |
|--------|-----------------|
| `produkt` | id (uuid pk), typ (eldstad/skorsten/solpanel/vaxelriktare), varumarke, tillverkare, modell, specs (jsonb), status (skelett/kandidat/verifierad), kalla, verifierad_av, verifierad_datum, skapad |
| `dokument` | id (uuid pk), produkt_id (fk → produkt), doktyp (dop/manual/monteringsanvisning/ce), sha256, storage_key, filstorlek, kalla_url, giltig_fran, upplagd |

Unik constraint `produkt_unik_std`: `(varumarke, modell, typ, en_standard)` — migration 003. Index på `produkt(typ, tillverkare)`, `lower(modell)`, `lower(varumarke)`.

**Varumarke vs tillverkare:** `varumarke` är det varumärke montören söker på (t.ex. "Contura"), `tillverkare` är legal enhet enligt DoP (t.ex. "NIBE AB" — en enda tillverkare kan stå bakom 100+ DoP-dokument). Migration 003 lade till `varumarke`-kolumn och bytte unik constraint; backfill satte `varumarke = tillverkare` för befintliga poster. **Alla filter, sökningar och gruppurval ska använda `varumarke` — inte `tillverkare`.** Förväxlingen har orsakat tre buggar: (1) pre-flight sökte på fel nyckel; (2) anvisningsflikens rubrik visade juridisk tillverkare; (3) `skorda_anvisning.py` matchade på modellnamn utan varumarke och typ — Contura 130 eldstadens anvisning kopplades till Premodul 130 skorstenen. Matchning kräver alltid `(varumarke, modell, typ)`.

**produkt_id i JSONL är opålitlig:** `produkt_id`-fältet i anvisnings-JSONL skrevs av den felmatchande queryn i `skorda_anvisning.py` och ska inte användas som identitet. Matcha alltid på `(varumarke, modell, typ)` — aldrig på `produkt_id` ensamt.

**dop_meta med PDF-fallback (session 95c):** `bygg_dop_meta(reg, pdf_bytes=None)` i `startklart/rules/dop_val.py` bygger `dop_meta`-dict ur en registerad produkt och faller tillbaka till att parsa `dop_nummer` ur DoP-PDF:en när `specs.dop_nummer` saknas. `routes/eldstad.py` kallar helpern f\u00f6rst p\u00e5 specs, och efter att storage.get h\u00e4mtat `dop_eld_bytes` kallas den igen med PDF-byten om `dop_datum` fortfarande \u00e4r None. Konsekvens: Contura i8 EN 16510 (specs saknar `dop_nummer`, PDF:en inneh\u00e5ller `Nr Ci8-CPR-251015`) ger nu `dop_datum='2025-10-15'`. Parserns `_RE_DOP_NR` accepterar nu \u00e4ven `Nr <id>` utan punkt n\u00e4r id inneh\u00e5ller `-CPR-` (undviker false positive mot `F\u00d6RORDNING (EU) NR 305/2011`).

**Nummerformat i parsern (session 102):** `las_alla_dop_nummer(text)` och `_find_dop_nummer` l\u00e4ser fyra format: (A) `Nr`/`Nr.`/`DoP` + `<kod>-CPR-<6>` med valfritt `-<2 bokst\u00e4ver>-<1-2 siffror>` (kod t\u00e5l bokst\u00e4ver/siffror/mellanslag/`&`/`/` upp till 30 tecken; datumet \u00e4r YYMMDD, undantag J\u00f8tul); (B) `Nr`/`Nr.` + `CPR-<kod>-<8 siffror>`, datumet \u00e4r DDMMYYYY; (C) `SE-DOP <4>/<siffra>.<siffra>`, inget datum; (D) `<3>/<bokstav>-DOP-<\u00c5\u00c5\u00c5\u00c5-MM-DD>`. En rad med `Testrapport` eller `Test report` l\u00e4ses aldrig. `305/2011` \u00e4r aldrig ett nummer. F\u00f6re l\u00e4sning byts `\x03` mot mellanslag och U+0372 mot bindestreck. `parse_dop` l\u00e4gger `kallrad` (raden + n\u00e4sta rad separerade med ` | `) i `dop_nummer`-dicten. `extrahera_dop_datum(dop_nummer, varumarke=None)` i `dop_val.py` validerar 2011-01-01..idag; J\u00f8tul ger inget datum fr\u00e5n format A. `scripts/backfill_dop_nummer.py` och `scripts/ratta_dop_nummer.py` anv\u00e4nder `las_alla_dop_nummer` ist\u00e4llet f\u00f6r egna regex. Session 101-regex (format A/B) kvarst\u00e5r som delm\u00e4ngd av nuvarande regel.

**Migrationer:** `scripts/migrate.py` kör SQL-filer ur `migrations/` i namnordning, håller `schema_migrations`-tabell — idempotent. `--dry-run` listar okörda utan att köra dem.

**Storage** (`startklart/storage.py`): dubbel backend bakom samma gränssnitt `put/get/exists/delete`. Backend styrs av `STORAGE_BACKEND` (r2/local/auto, default auto). I **produktion** sätt `STORAGE_BACKEND=r2`; lokalt räcker `auto` (faller tillbaka på lokal disk om nycklar saknas). `STORAGE_BACKEND=r2` utan nycklar kastar `RuntimeError` vid modulstart. Nyckelformat för DoP-filer: `dop/{sha256}.pdf`. Hjälpfunktion: `sha256_bytes(data) -> str`. Backend loggas på INFO vid initiering.

**R2-bucket** ligger i EU-jurisdiktion och kräver `.eu.` i endpointen. Sätt `R2_ENDPOINT=https://{account_id}.eu.r2.cloudflarestorage.com` — utan den används den globala endpointen som ger 403 mot EU-bucket. `R2_ACCOUNT_ID` behövs bara om `R2_ENDPOINT` inte är satt.

## DoP-skördeflöde

**Syfte:** Ladda ner och granska prestandadeklarationer (DoP) från tillverkares webbplatser och mata in dem i produktregistret.

**Moduler:**

| Fil | Roll |
|-----|------|
| `startklart/dop/parser.py` | `parse_dop(pdf_bytes) -> dict` — extraherar fält med regex, returnerar `{fältnamn: {value, confidence}}` |
| `startklart/dop/katalog.py` | `hamta_katalog(tillverkare) -> list[dict]` — skrapar tillverkarens DoP-sida; `hamta_anvisningar(tillverkare) -> list[dict]` — monteringsanvisningar |
| `startklart/dop/anvisning.py` | `parse_anvisning(pdf_bytes) -> dict` — extraherar rokror\_diameter\_mm, vikt\_kg, stos\_ytterdiameter\_mm och anslutning\_alternativ ur monteringsanvisning; "utvändigt"-guard i `_hitta_diameter` förhindrar att ytterdiameter lagras som invändigt mått; OD/ID-fraser med "alternativt" → `anslutning_alternativ` (ej rokror); svensk sektion isoleras i flerspråkiga PDF:er; `kollapsa_glesad()` normaliserar letter-spaced text (t.ex. Schiedel-PDFer) — kollapsar sekvenser av ≥4 enskilda bokstäver separerade med mellanslag; 0 differenser på 20 Contura-anvisningar (bevisat 2026-09-23); flera viktkandidater → `flaggor=['flera_varden']` |
| `startklart/dop/browser.py` | `hamta_katalog_browser(tillverkare, delay_s) -> list[dict]` — headless Chrome (playwright, `channel='chrome'`) för JS-renderade tillverkarwebbplatser; `_parse_nordpeis_html(html)` för nätverksfri testbarhet; `_origin_ok(url, allowed_origins)` guard; `_TILLVERKARE_PARAMS` per tillverkare; anropas av `hamta_katalog` när `_KALLOR[tillverkare]['kraver_browser']=True` |
| `startklart/dop/klassificering.py` | `finn_kollisioner(rader)`, `prim_orsak(rad, koll)`, `ar_grupperbar(rad, koll)` — klassificerar varje post; se nedan |
| `startklart/dop/standard.py` | `er_stod_standard(en_std)`, `grupp_fran_en_standard(en_std)`, `KATALOG_PREFIX_TOKENS`, `VARIANT_SUFFIX_TOKENS` |
| `scripts/skorda_dop.py` | CLI: `--tillverkare contura --ut inbox/dop/contura [--delay 1.0] [--limit N]` — laddar ner DoP-PDFer, sha256-dedupar, parsar, skriver JSONL; inga DB-skrivningar |
| `scripts/skorda_anvisning.py` | CLI: `--tillverkare contura --ut inbox/dop/contura` — laddar ner monteringsanvisningar, parsar rokrördiameter och vikt, skriver JSONL; matchar på `(varumarke, modell, typ='eldstad')` och accepterar status `kandidat` eller `verifierad`; skriver ej till DB — använd `backfill_anvisningsdata.py` för det steget; `_matcha_produkt` delar sammansatta länktexter på ` & ` och ` / ` (skydd: alla delar ≤ 15 tecken, annars betraktas det som en tillbehörsrubrik och delas ej); stödjer per-kalla `lanktext_extrahera`-funktion i `_KALLOR` — om angiven anropas den på länktexten och returnerar modellnamn direkt (Contura-path oförändrat) |
| `scripts/backfill_anvisningsdata.py` | CLI: `--jsonl <path> --varumarke Contura [--apply]` — backfill av `rokror_diameter_mm` och `vikt_kg` från anvisnings-JSONL till `produkt.specs`; matchar på `(varumarke, modell)` med `typ='eldstad'`; uppdaterar båda `en_standard`-raderna per modell; kräver `--apply` (default dry-run); skriver aldrig `stos_ytterdiameter_mm` som invändigt mått; lämnar konflikter orörda |
| `scripts/backfill_dop_nummer.py` | CLI (session 97, uppdaterad 102): backfill av `specs.dop_nummer` for rader utan nummer. Dry-run: laser rader utan `specs.dop_nummer`, hamtar DoP ur R2, verifierar sha256, delegerar nummer+kallrad till `las_alla_dop_nummer` i parsern, racknar datum via `extrahera_dop_datum`. Skriver `output/e2e_102/dop_nummer_forslag.csv`. FORSLAG kraver sha256-match, exakt ett nummer, datum 2011-01-01..idag. AVVISAD-orsaker som tidigare + `delat_nummer`. `--apply --bekrafta N`: skriver endast FORSLAG-rader i en transaktion. Tester: `tests/test_backfill_dop_nummer.py` (9 tester). |
| `scripts/ratta_dop_nummer.py` | CLI (session 102): jamfor parserns och registrets `specs.dop_nummer`. Dry-run: laser rader med dop_nummer + R2-dokument, klassar atgard LIKA/ERSATT/RENSA/GRANSKA, skriver `output/e2e_102/ratta_dop_nummer.csv` (ink. kallrad fran parsern och registerrad fran PDF-texten). `--apply --bekrafta N`: skriver ERSATT (satt nytt varde) + RENSA (ta bort nyckeln) i transaktion, sparar gamla vardet i `specs.manuella_andringar.dop_nummer`. GRANSKA skrivs aldrig. Tester: `tests/test_ratta_dop_nummer.py` (6 tester). |
| `scripts/granska_dop.py` | ⚠️ **DEPRECATED** — ersatt av admin-UI (`/admin_dop.html`); saknar `ar_grupperbar`-filter; använd ej |
| `scripts/backfill_verifierad_av.py` | Engångsskript: sätter `verifierad_av='backfill:status_kriterier'` + datum för historiska verifierade-rader med NULL; rättar specs.benamning för f532b978 (`'Contura i8 Cosi'` → `'Vedeldad insats'`); dry-run default, `--apply` kräver |
| `scripts/fixa_ytterdiameter.py` | Engångsmigration (kördes 2026-09-19): flyttade 118 rader med felaktig ytterdiameter ur `rokror_diameter_mm` → `stos_ytterdiameter_mm`; satte `flaggor=['endast_ytterdiameter']`; dry-run default |
| `scripts/fixa_jotul_modellnamn.py` | Rättar 3 Jøtul-modellnamn: F 171/174 ZENSORIC → Zensoric (versalisering), F 370 Advance (F371 Advance → F 370 Advance (ostängd parentes); sätter `specs['manuella_andringar']['modell']` med gammal, sha12, citat, datum; dry-run default, `--apply --bekrafta 3` kräver `STORAGE_BACKEND=r2` |
| `scripts/dela_jotul_modeller.py` | Delar multi-modell-DoP-rader i Jøtul-registret: UPDATE första modell (bevarar id/dokument-FK), INSERT övriga; `--bekrafta N` = totalt antal DB-skrivningar = `2*M−1` per SPLIT-DoP; `_bygg_specs` sätter `kalla_falt['vikt_kg']='katalog'` + `vikt_kg_kalla={sha256,sida,url}` för PDF-hämtad vikt; `_VIKT_CSV_SHA12` avgränsar lagg\_till\_vikt-scope till de 2 F305/F105-DoP; dry-run default |
| `scripts/ratta_jotul_vikt_kalla.py` | Rättar `vikt_kg_kalla`-format för Jøtul-rader med gammalt URL-sträng-format → `{typ,url,citat,hamtad}`; lägger till vikt från produktsida för tomma rader inom `_VIKT_CSV_SHA12`-scope; `_EXKLUDERA_LAGG_TILL={'F 105 B'}` (produktsida 113 kg, utanför manualen 94–107 kg); dry-run default, `--apply --bekrafta N` kräver exakt N = antal planerade UPDATE |
| `scripts/hamta_saknad_vikt.py` | Hämtar `vikt_kg` för verifierade eldstadsrader som saknar det; källprioritetsordning: (1) befintlig anvisnings-JSONL i `inbox/dop/`, (2) Contura online anvisning (parse\_anvisning på PDF), (3) Jøtul produktsida (regex på double-escaped JSON `atrproductweight-weight-kg...\"value\":\"<N>\"`); steg 4 (återförsäljare) ej implementerat; robots.txt-koll per domän; skriver `inbox/vikt/forslag.csv` med FORSLAG/EJ\_HITTAD/AVVISAD-status; `_komplettera_fran_annan_std()` kopierar FORSLAG mellan en\_standard-rader med flagga `vikt_annan_standard`; avvisar `flera_varden`, vikt utanför 20–2000 kg, None-värden; dry-run default, `--apply --bekrafta N` skriver `specs.vikt_kg`, `kalla_falt.vikt_kg`, `vikt_kg_kalla`, `manuella_andringar` i transaktion; `--csv <path>` läser från befintlig CSV istället för nätverkshämtning; `--endast-verifierad` filtrerar apply till rader med `verifiering=VERIFIERAD` (kräver `verifiering`-kolumn i CSV); anvisning\_pdf-matchning via partialmatch har känd bugg: "51" ⊂ "510style" → modell 51 och 52 mappas fel (FEL-status i verifierad.csv); `tests/test_hamta_saknad_vikt.py` (18 tester) |
| `scripts/kontrollera_integritet.py` | Läs-only: 17 kontroller (R2-täckning, sha256, dubbletter, obligatoriska fält, rokgas-källfält, validate\_produktdata, dop\_nummer-kollisioner, verifierad\_av ej null, rokror ej ytterdiameter, eldstad/skorsten-kollision, stos ej anslutning\_alternativ, kalla\_falt obligatoriska fält, diam kalla\_falt=modellnamn/katalog, soknamn-kollisioner, kandidat-status). Exit 0 = OK, 1 = fel. **Kör efter varje granskningsomgång.** |
| `scripts/omvardera_status.py` | Dry-run: jämför lagrad `status` mot `_status_for`-beräknad; listar uppgraderingar (kandidat→verifierad) och nedgraderingar (skippas alltid). `--apply --bekrafta N` kräver exakt N = antal planerade UPDATE; skriver `verifierad_av='omvardering:status_for'` + datum. Nedgradering sker aldrig automatiskt. |
| `scripts/skapa_permeter_rader.py` | Skapar PERMETER SMOOTH (5 rader, DN 130–200) och/eller PERMETER SMOOTH AIR (6 rader, DN 120–200, T400/T450/T600) i produktregistret; `--variant [smooth\|smooth-air\|both]`; `kalla_falt='katalog'` för diameter (produktsidan), `'dop'` för T-klasser/tryck/beteckningar; dry-run default, `--apply` kräver |
| `scripts/ladda_upp_dop_r2.py` | Laddar upp DoP-PDF:er till R2 retroaktivt — hittar lokala filer i `inbox/dop/**` via sha256[:12]-prefix, verifierar sha256 innan och efter, hoppar över nyckar som redan finns i R2; kräver `STORAGE_BACKEND=r2` för `--apply`; dry-run default |
| `scripts/verifiera_premodul.py` | Verifierar Premodul 130/150/200 skorsten-rader: hämtar installationsanvisnings-URL:er dynamiskt från `premodul.com/se/ladda-ner`, verifierar att PDF-text innehåller 'invändig' + diameter, ändrar `kalla_falt.rokror_diameter_mm` → `'katalog'`, sparar `specs.rokror_diameter_kalla {sha256,sida,url}`, sätter `soknamn` (130→['130 AIR'], 150→['150 TL'], 200→['200 AIR']), laddar upp PDF som `anvisning/{sha256}.pdf`, kör `_status_for`-guard; dry-run default, `--apply` kräver `STORAGE_BACKEND=r2` |

**Konfidenspoäng:** 1.0 = direktträff via regex, <1.0 = heuristik eller inte hittat. Parsersignaturen = sorterad tupel av fält med konfidens 1.0. Rader med obligatoriskt fält <1.0 hamnar i enskild granskning.

**Obligatoriska fält och statuskriterium (`_status_for` i `admin.py`):**
- Eldstad: tillverkare, varumarke, modell, typ, en\_standard, effekt\_kw, verkningsgrad, rokgas\_temp\_c — alla med `value` satt
- Skorsten: tillverkare, varumarke, modell, typ, en\_standard, rokror\_diameter\_mm — alla med `value` satt
- Härlett fält (`kalla_falt='modellnamn'`) hindrar `verifierad` oavsett värde
- `varumarke` kontrolleras separat i `_status_for` — varumarke har alltid `kalla_falt='katalog'` och ingår inte i `mandatory_for`/`prim_orsak` (annars utlöses `kalla_falt=katalog`-grenar för alla poster)
- `rokror_diameter_mm`, `vikt_kg`, `stos_ytterdiameter_mm` och `anslutning_alternativ` är **kompletterande anvisningsdata** — inte statuskrav för eldstad; värdena skördas via `skorda_anvisning.py` (JSONL) och skrivs till DB via `backfill_anvisningsdata.py`; `anvisningsdata_komplett` togs bort (inga konsumenter, 0 rader hade True)

**kalla\_falt-värden och tillförlitlighet:**
- `'dop'` — hämtat direkt ur prestandadeklaration; högst tillförlitlighet
- `'katalog'` — härlett ur kataloglänktext eller produktsida; tillåtet för obligatoriska fält men tvingar enskild granskning
- `'modellnamn'` — härlett ur modellnamnet; blockerar `verifierad`-status
- `'stos'` / `'nominell'` — underkälla för `rokgas_temp_c`
- `'aterforsaljare'` — hämtat från återförsäljarens produktsida (t.ex. eldabutiken.se); **lägre tillförlitlighet än 'dop'**; **tillåtet enbart för icke-obligatoriska fält** (vikt\_kg, stos\_ytterdiameter\_mm, anslutning\_alternativ); blockerar aldrig `verifierad`-status; lagras med sidokälla i `kalla_falt['vikt_kg_kalla']`

**`vikt_kg_kalla`-format** (i `specs`): sidokälla för `vikt_kg`; två giltiga former — båda accepteras av `_kalla_ok()`:
- Produktsida: `{'typ': 'produktsida', 'url': '...', 'citat': 'Vikt (kg): N', 'hamtad': 'YYYY-MM-DD'}`
- Anvisning (PDF): `{'sha256': '...', 'sida': N, 'url': '...'}` (inget `typ`-fält — äldre format från `dela_jotul_modeller.py`)

`_kalla_ok(specs)` returnerar True om `kalla_falt['vikt_kg']=='katalog'` **och** `vikt_kg_kalla` är dict med antingen `'typ'` **eller** `'sha256'`-nyckel. Saknas båda → `behovar_fix=True` → `ratta_jotul_vikt_kalla.py` rättar.

**rokror\_diameter\_mm saknas alltid i eldstads-DoP:** EN 16510 kräver inte rökrörsdimension. Fältet hämtas från monteringsanvisning, sparas i specs men påverkar inte status.

**Contura anger genomgående utvändigt mått i monteringsanvisningar:** Anslutningsstösens diameter anges alltid som utvändigt (Ø) — aldrig invändigt. Konsekvens: `rokror_diameter_mm` (invändigt mått) kan sällan fyllas automatiskt ur Contura-anvisningar; fältet är ett permanent manuellt inmatningsfält i wizarden, inte ett tillfälligt glapp. Ytterdiameter lagras som `stos_ytterdiameter_mm` och visas som ledtråd för montören.

**Schiedels DoP — 'Lastkapacitet':** Fältet (rad 8 i EN 16510-2-tabellen, Säkerhet och tillgänglighet) är inte eldstadens egenvikt. Förhållandet till verklig vikt är oklart: Fornax deklarerar 120 kg men säljs som 180 kg; Proteus deklarerar 200 kg men säljs som 180 kg.

**Schiedels svenska DoP-layout (eldstäder):** Schiedel använder andra etiketter än Contura. Tre regex-tillägg behövdes: `'Effekt till rummet X kW'` (→ `effekt_kw`), `'Effektivitet-effektivitet X %'` (→ `verkningsgrad`), `'Temperatur vid avgasanslutningen X °C'` (→ `rokgas_temp_c`). pypdf-kvirk: radslut läggs inte till mellan "°C" och nästa ord — extraherad text ser ut som `"327 °CLägsta"`. `\b`-ordgräns fungerar inte i dessa fall; använd icke-ankarad matchning eller exkludera `\b` i mönster som fångar °C-suffixt.

**Schiedel modell och tillverkare (parser.py):** Ytterligare två regex tillagda 2026-09-20, provas **efter** befintliga mönster:
- `_RE_SCHIEDEL_TILLV`: matchar `"Tillverkare / varumärke Schiedel GmbH..."` i normtext → `tillverkare='Schiedel GmbH'`, konfidens 1.0. Används av `_find_tillverkare`.
- `_RE_SCHIEDEL_MODELL`: matchar modellnamnet (ALLCAPS-rad) direkt efter SE-DOP-nummersraden i normtext, t.ex. `"SE- DOP 0050 / 1.1 2025-11-01 SARGAS 1 Deklarerad"` → `'SARGAS 1'`, konfidens 0.9, source `'schiedel_titel'`. Hanterar `SARGAS 3 (LAS)` som ett orört token (parentes-whitelist-fix gör att `(LAS)` inte splittas). Noll falskt positiva på befintliga Contura-PDF:er.

**Skorstens-DoP med diameterspann:** En skorstens-DoP täcker typiskt ett DN-spann (t.ex. DN 130–200). Parsern ger `value=None` och flaggar `diameter_span` för `rokror_diameter_mm`. Enskilda rader skapas manuellt ur produktkatalogen med `kalla_falt='katalog'` — aldrig `'dop'`. Kontroll 14 accepterar `'katalog'` och `'modellnamn'` som giltiga källfält för diameter på dessa rader.

**Skrapbarhet per tillverkare:**

| Tillverkare | Struktur | Backend |
|-------------|----------|---------|
| Contura | Statisk HTML, `<h3>`-sektioner per standard, `href="/download/...pdf"` | `_parse_html` (requests) |
| Schiedel | Statisk HTML, `/downloads/sv-SE/Prestandadeklaration/` (plural), `filter_path` i `_KALLOR` avgränsar till rätt undermapp | `_parse_html` (requests) |
| Nordpeis | JS-renderade produktsidor, DoP på `assetstore.nordpeis.com/hcms/v2.4/entity/document/…` utan `.pdf`-suffix | `hamta_katalog_browser` (playwright, `kraver_browser=True`); skelett klart, ej testat live |
| Jøtul | Next.js (JavaScript-renderad); `robots.txt` blockerar enbart `/api`-stigen — produktsidor är ej blockerade; men ingen öppen DoP-lista, ny site saknar `intl.jotul.com`, dealer-extranät kräver inloggning | **Parkerad** — ej robots.txt-blockad; ingen öppen DoP-lista; dealer-extranät kräver inloggning |
| NVI | InDesign-viewer blockerar direkt PDF-länk — response är HTML, inte binär PDF | **Blockerad** av viewer; parkerad |
| Jeremias | Ingen nordisk produktsida; engelska/tyska DoP:er ej applicerbara | Ej relevant för svensk marknad |

Nordpeis: `_KALLOR['nordpeis']['kraver_browser'] = True` → `hamta_katalog` delegerar till `browser.py:hamta_katalog_browser`. Jøtul, NVI och Jeremias är medvetet parkerade; prioriteras om pilotdata visar att märkena återkommer i Norrtälje-piloter.

**Klassificering** (`startklart/dop/klassificering.py`):
- `finn_kollisioner(rader) -> set[str]` — returnerar sha256[:12] för sha-par som delar (varumarke, modell, typ) men har olika en\_standard
- `prim_orsak(rad, koll) -> str` — returnerar kategori: `'grupperbar'`, `'kalla_falt=katalog'`, `'modell_avviker'`, `'lag_konfidens'`, `'kollision'`, `'katalog_utan_modell'`, `'utanfor_scope'`
- `ar_grupperbar(rad, koll) -> bool` — `prim_orsak == 'grupperbar'`
- `_grupp_index(alla)` i `admin.py` — enda källan för gruppurval; anropas av både `GET /ko` och `POST /godkann-grupp`; säkrar att POST aldrig godkänner fler rader än GET visar

**Produktstandarder vs stödstandarder** (`startklart/dop/standard.py`):
- Produktstandarder (certifierbara): EN 13240, EN 13229, EN 15250, EN 16510-2-x, EN 1856-1/2
- Stödstandarder (beräknings-/designstandarder — exkluderas från `standard_tvetydig`-kontrollen): EN 16510-1, EN 13384-x, EN 1443, EN 12809, EN 13216
- `er_stod_standard(en_std)` returnerar True för stödstandarder
- Typstyrd prioritet: `grupp_fran_en_standard` ger `en16510` för eldstäder, `en1856` för skorstenar

**Katalogharledning** (`standard.py`, `parser.py`):
- `KATALOG_PREFIX_TOKENS`: MyCube-prefix härleds ur kataloglänktext (t.ex. "MyCube 45")
- `VARIANT_SUFFIX_TOKENS`: Style, Classic, Profile, T, TL, AG m.fl. härleds ur kataloglänktext
- i-prefix (Contura i1, i30, i50): härleds ur kataloglänktext när DoP saknar prefixet
- `kalla_falt='katalog'` tvingar enskild granskning — konfidensen höjs aldrig, även om värdet matchar

**Modellsplit** (`_dela_modeller` i `parser.py`):
- Prefixarv fungerar **över `/`** men **inte över `,`**: `'510/520 Style'` → `['510', '520 Style']` (prefix-arvning kräver att första token börjar med bokstäver); `'510, 520 Style'` → `['510', '520 Style']`
- `&`-separator: `'510 & 520 Style'` → `['510', '520 Style']` — samma semantik som `,`
- Parentes-suffix: `'X (T)'` → `['X', 'XT']` (base + base+suffix) — **whitelist-styrt**: split sker bara om suffixet finns i `VARIANT_SUFFIX_TOKENS` (t.ex. T, TL, AIR). Okänt suffix (t.ex. LAS) bevarar modellen orört: `'SARGAS 3 (LAS)'` → `['SARGAS 3 (LAS)']`.
- **Komma inuti parenteser splittas ej**: `_komma_split_utanfor_parens()` håller parentesdjup-räknare; komman med djup > 0 ignoreras. `'F 370 Advance (F371 Advance, F373 Advance)'` ger ett enda token. Rotsak till Jøtul F 370-buggen (fixad session 69).
- Split sker även vid **godkännande** (multimodell-path `_spara_multimodell`) — inte bara vid skörd; `_spara_multimodell` itererar `_FALTNAMN` (aldrig hårdkodad fältlista) för att undvika att nya fält tappas

**Unik nyckel:** `(varumarke, modell, typ, en_standard)` — constraint `produkt_unik_std` (migration 003). Samma modell kan ha separata poster för EN 16510 och EN 13240 eftersom installationsåret avgör vilken standard som gäller. `modell` är det fält entreprenören söker på — håll det konsistent och utan prefix.

**Modellnamnskonvention:** `modell`-fältet innehåller enbart modellidentifieraren utan varumärkesprefix — `_strip_tillverkare(benamning, tillverkare)` tar bort ledande brand-prefix (Contura/Premodul/Nibe/Heta/Jotul/Morso) vid ordgräns: `'Contura i1'` → `'i1'`, `'Contura 510 Style'` → `'510 Style'`, `'Premodul 130'` → `'130'`. Full benämning sparas i `specs['benamning']`. Om strippningen ger tom sträng behålls originalet.

**Temperaturklasser (skorsten):** `specs['temperaturklasser']` = lista med T-klasser (T450, T600 etc.) för skorsten-produkter. Premodul-DoP:er täcker ofta T450 och T600 i samma dokument — båda lagras, inget tyst val görs.

**Premodul EN 1856-beteckning — G50/G75/G100 är INTE diameter:** Suffixen G50, G75, G100 i EN 1856-1-beteckningen (t.ex. `T600 N1 W V2 L50050 G50`) anger *avstånd till brännbart material* (mm), inte invändig diameter. Premodul-DoP:ar anger alltså ingen diameter alls — parsern ger `value=None` och `kalla_falt='modellnamn'` för `rokror_diameter_mm`. Det invändiga måttet (130/150/200 mm) hämtas ur installationsanvisningarna på premodul.com via `scripts/verifiera_premodul.py`: `kalla_falt='katalog'`, `specs.rokror_diameter_kalla={sha256,sida,url}`, PDF-dokument lagras med `doktyp='monteringsanvisning'`.

**Premodul AIR/TL — soknamn-varianter:** Premodul 130 AIR och 150 TL är marknadsnamn för varianter som delar DoP och invändigt mått med basmodellerna 130 resp. 150. De lagras som `specs['soknamn']` på basraden (ej egna produktrader) och expanderas till alias-poster i `/api/produkter/skorsten/modeller`-endpoint.

**Rokgastemperatur:** parsern extraherar `rokgas_temp_nominell_c` (märkeffekt) och `rokgas_temp_stos_c` (vid stos) separat. `rokgas_temp_c` sätts till stos-värdet om det finns, annars nominellt (`kalla_falt='stos'` resp. `'nominell'`). Stos-temperaturen styr skorstens temperaturklass (T-klass).

**DoP-nummer:** `specs['dop_nummer']` sparas om parsern hittar det — används för att skilja revisioner av samma modell. Krockar inte med unik constraint men bör kontrolleras vid N+1-imports.

**Dolda produkter (`specs.dold`, session 112):** En produkt dolds genom att skriva `specs.dold = {datum, orsak}`. Dolda rader ligger kvar i registret med sina dokument men filtreras bort fran montorens flode:
- `GET /api/produkter/eldstad|skorsten/varumarken|modeller` filtrerar `AND NOT (specs ? 'dold')`.
- `POST /api/generate/eldstad` returnerar 400 nar `produkt_id` pekar pa en dold rad (behandlas som okand produkt).
- `scripts/backfill_dop_nummer.py:_hamta_rader` och `scripts/kontrollera_integritet.py:kontroll_dop_nummer_kollision` + `kontroll_parser_vs_register` raknar inte dolda rader nar de letar efter delade nummer.
- `GET /admin/produkter/dolda` listar alla dolda rader (id, varumarke, modell, typ, en\_standard, dold\_datum, dold\_orsak).
- Skriptet `scripts/dolj_produkt.py --produkt-id <id> --orsak <text>` kor dry-run default (SELECT + print). `--apply --bekrafta 1` skriver `specs.dold` i en transaktion. Avbryter om raden saknas, redan ar dold, eller `bekrafta != 1`.

**Avvisningsmekanism:** avvisade poster markeras i JSONL med `avvisad: true`, `avvisa_skal`, `avvisad_av`, `avvisad_datum`. Avvisade poster hoppas över av `_ladda_jsonl()` och kan aldrig godkännas — de syns inte i kön.

**Rördiameter-konvention:** registret lagrar **invändigt mått** (`rokror_diameter_mm`). Monteringsanvisningar anger ofta utvändigt (Ø125 utv. = 110 mm inv.). Om bara utvändigt mått hittas i anvisningen lagras det som `stos_ytterdiameter_mm` och flaggas med `endast_ytterdiameter` — gransskarvet aldrig automatiskt till invändigt mått.

**anslutning\_alternativ:** när en anvisning anger *två alternativa* anslutningstyper (t.ex. "utvändig Ø125 mm alternativt invändigt Ø150 mm") är det INTE ett OD/ID-par för samma rör utan två oberoende alternativ. Parsern detekterar "alternativt" i kombinationen och returnerar `{_anslutning_alternativ: True, ytterdiameter_mm, kanal_invandigt_mm}` istf att populera `rokror_diameter_mm`. Backfill skriver `specs.anslutning_alternativ = [{ytterdiameter_mm:125}, {kanal_invandigt_mm:150}]` och sätter `flaggor=['anslutningsalternativ']`. Varken `rokror_diameter_mm` eller `anvisningsdata_komplett` sätts för dessa rader. Frontend-hinten visar vilka alternativ montören kan välja mellan.

**Inga N+1-queries i listendpoints:** `get_anvisning_ko` och liknande endpoints använder `WHERE id = ANY(%s)` för batch-query med `timeout=READ_TIMEOUT` (3.0 s). Loopar med individuella queries per rad är förbjudna i list-paths.

**URL-timestamps är instabila:** Contura ändrar download-URL:er utan förvarning. sha256 är den stabila identiteten — samma PDF med ny URL ger samma sha256 och hoppar över nedladdning om filen redan finns lokalt.

**Källkod:** Källorna definieras i `_KALLOR`-dict i `katalog.py`. Lägg till ny tillverkare där med `url` och `base`.

## Registeruppslag i eldstadsflödet

**Produktliste-endpoints** (`startklart/routes/produkter.py`, prefix `/api/produkter`):
- `GET /api/produkter/eldstad/varumarken` — returnerar distinct `varumarke` för `typ='eldstad'` och `status='verifierad'`, ordnat A-Ö; inkluderar `tung_eldstad_kg` (= `TUNG_ELDSTAD_KG`) som frontend använder för att avgöra KH-synlighet och uppdatera ledtexten dynamiskt
- `GET /api/produkter/eldstad/modeller?varumarke=X` — returnerar alla rader för angivet varumarke (typ=eldstad, status=verifierad); inkluderar `tung_eldstad` (True om `vikt_kg is None or vikt_kg > TUNG_ELDSTAD_KG`) och `saknar_rokror` (True om `rokror_diameter_mm is None`) per rad; expanderar även `specs['soknamn']` till alias-poster (se nedan)
- Samtliga endpoints använder `timeout=READ_TIMEOUT` (3.0 s) och returnerar 503 vid `DatabaseUnavailable`
- Registrerad i `server.py` bredvid övriga routrar

**soknamn-konvention** (`specs['soknamn']`, lista med strängar):
- Används när en tillverkare marknadsför varianter under andra namn men utan separata DoP:er — alla varianter delar samma brännkammare och prestanda.
- Exempel: Schiedel Fornax M och Fornax L är hörnmodeller med samma insats som Fornax; DoP 0052 täcker insatsen; `specs['soknamn'] = ['Fornax M', 'Fornax L']` sätts på Fornax-raden.
- **Serverside-expansion**: endpoint expanderar varje söknamn till ett extra objekt i `modeller`-listan med: `ar_alias=True`, `visningsnamn=<söknamnet>`, `ce_modell=<basradens modell>`, `produkt_id=<basradens id>`. Baspraden får `ar_alias=False`.
- Alias-poster sorteras in alfabetiskt bland basprader (på `visningsnamn`). Alias-poster har **inget** `id`-fält — bara `produkt_id` för att undvika förväxling.
- `tung_eldstad` och `saknar_rokror` räknas om per aliasrad från basens `vikt_kg` och `rokror_diameter_mm` med `TUNG_ELDSTAD_KG` — aldrig kopierade som färdigberäknade värden.
- Frontend (`eldstad.js`): dropdown-alternativet visar ren text (`'Fornax M'`). Option-värdet är arrayindex i `ELD_MODELLER`; `eldModChange` extraherar `produkt_id` från objektet och lägger i hidden `eld-produkt-id`. Vid alias visas `eld-alias-hint`: `'Deklareras som <ce_modell> — prestandadeklarationen avser samma insats.'`
- **Kontroll 16** i `kontrollera_integritet.py`: inget söknamn får matcha fler än ett `produkt.id` inom samma `(varumarke, typ)` över alla `en_standard`-rader; inget söknamn får heller matcha en annan rads `modell` inom samma grupp. Exit 1 vid träff.
- Engångsskript `scripts/satt_fornax_soknamn.py`: sätter `soknamn=['Fornax M','Fornax L']` på Fornax-raden (Schiedel, eldstad). Avbryter om raden saknas. Dry-run default, `--apply` kräver.

**Produkt-id i eldstadsgenerering** (`startklart/routes/eldstad.py`):
- Nytt valfritt formfält `produkt_id: Optional[str] = Form(None)`
- När `produkt_id` är satt: SELECT på `id AND typ='eldstad' AND status='verifierad'` → 400 om ej hittas eller ej verifierad
- Registerspecs **vinner** över inskickade formfält för `effekt_kw`, `verkningsgrad`, `rokgas_temp_c`, `vikt_kg` — loggas INFO vid override
- `rokror_diameter_mm`: registervärde används om satt; annars manuellt inskickat värde; om **båda** saknar → 400; `stos_ytterdiameter_mm` härleds **aldrig** till invändigt mått
- DoP hämtas ur `dokument`-tabellen via `storage.get(storage_key)` och ersätter uppladdningskrav; om registret saknar DoP-dokument faller flödet tillbaka på uppladdad fil; om ingen av dem finns → 400
- 503 vid DB-fel i produkt-lookup eller dokument-lookup; 503 vid storage-fel
- `effekt_kw`, `rokgas_temp_c`, `verkningsgrad` är numera `Optional` i formuläret — de krävs bara om `produkt_id` saknas (eller om registret inte täcker dem)
- **Endast `status='verifierad'`** tillåts — kandidat-rader med ofullständiga specs kan aldrig användas i handlingar till kommunen

## Produktdata (`startklart/rules/produktdata.py`)

`validate_produktdata(data) -> {'errors': [...], 'warnings': [...]}` — validerar och normaliserar eldstad/skorsten-data.

**Permissiv normalisering** (`_normalize_verkningsgrad`, internt): verkningsgrad accepterar 0.80, 80, "80%", "0,80" — normaliseras alltid till 0.0–1.0. Används av admin-flödet och skörd.

**Strikt normalisering** (`normalize_verkningsgrad_strict`, exporterad): för användarinmatning i `routes/eldstad.py`. Accepterar 0.40–1.00 (decimal) och 40–100 (procent → /100). Kastar `ValueError` med läsbart meddelande för 1.01–39.99 (tvetydigt) och >100 (out of range) — aldrig tyst division. Registerspecs hoppar över strict (`_vgr_from_registry`-flagga i `eldstad.py`).

Gränsvärden (ger `errors`): effekt_kw (1–30), rokror_diameter_mm (80–350), rokgas_temp_c (100–500), verkningsgrad (0.40–1.00), vikt_kg (20–2000).

Varningar (ger `warnings`): diametermismatch eldstad/skorsten, skorstenstemperatur under rökgastemperatur, skorsten utan CE-märkning, tung eldstad >400 kg.

`TUNG_ELDSTAD_KG = 400.0` — exporterad konstant, importeras av `eldstad.py` och `actions.py`. Tröskeln ska aldrig vara hårdkodad. **Okänd vikt räknas alltid som tung** — `tung_eldstad = vikt_kg is None or vikt_kg > TUNG_ELDSTAD_KG`. Servern beräknar `tung_eldstad` ur `vikt_kg` i `ResolveRequest`; klientens `tung_eldstad`-flagga ignoreras när `vikt_kg` är känd.

`GRANNHUS_TILLUFT_M = 10.0` — exporterad konstant. Tröskel för tilluftskrav vid grannhus: om `narmaste_bostad_m < GRANNHUS_TILLUFT_M` för en on-property byggnad visas tilluft-sektionen i wizarden. Beräknas serverside i `fastighet.py` via shapely-distance mot off-property bostad-polygoner (andamal börjar med 'bostad'). Garage/komplementbyggnad räknas aldrig som bostad.

`.gitignore` — `/data/` (rotnivå GeoPackage-cache) blockerade `startklart/data/`; fixat till `/data/`.
