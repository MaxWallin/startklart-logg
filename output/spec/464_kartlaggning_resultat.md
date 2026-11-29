# Session 464 — Kartlaggning: Ny invändig rökkanal

Fallet: Täby (0160), fastighet LAHÄLL 12:9, eldstad Contura i8 Cosi
(produkt_id 139), rökkanal "Ny invändig rökkanal". Dator 1440 och iPhone
390x844. Baskodrad HEAD 01c88e55a63579574cb2ec277ed71ac64157074a (main).

Skärmbilder: output/e2e_464/.

## 1. Baslinje — vilka steg/sektioner som visas

Stegmätaren (static/js/wizard.js:57 `eldStegmatareSynka`):

- KUNDFLODE=1: 5 steg = Fastighet · Uppgifter · Planritning · **Fasad** ·
  Handlingar. Fasad-steget visas bara om kommunen kräver/erbjuder
  fasadritning för vald rökkanal (static/js/eldstad.js:385 via
  `fasadritning_niva_per_rokkanal`).
- KUNDFLODE=0: 4 steg = Fastighet · Uppgifter · Planritning · Handlingar.
  Fasadritning laddas upp som fil i steg 2 (static/index.html:891).

Val av "Ny invändig rökkanal" (static/index.html:678-681,
static/js/eldstad.js:357 `eldUpdateRokkanal`) tänder:

- Skorstensektionen `eld-sk-section` (static/js/eldstad.js:399-403):
  Varumärke (skorsten) + Modell (skorsten); fält i manuellt läge:
  tillverkare, modell, innerdiameter, ytterdiameter, max rökgastemperatur,
  material, CE, DoP skorsten.
- Konstruktionshandling `eld-konstruktionshandling-sec` tänds endast vid
  utanpåliggande skorsten eller tung eldstad (>400 kg eller
  värmelagrande utan vikt) — invändig + lätt eldstad = dold
  (static/js/eldstad.js:410-431 `eldUpdateKonstruktionshandling`).
- Täby har `fasad_rokkanal_typer = ['invandig', 'utanpaliggande']`
  (startklart/rules/kommunkrav.py:450) → fasadregeln returnerar 'kravs'
  för invändig (startklart/rules/fasad.py:65-69). I KUNDFLODE=1 öppnas
  då steg 4 "Fasad" med takform + fasadskiss; i KUNDFLODE=0 visas
  uppladdningsfältet `eld-fasad-upload-sec` under rökkanal-rutan.

Entreprenörskortet (static/index.html:910-940):

- KUNDFLODE=1 (static/js/eldstad.js:2856-2875 `eldKundflodeApplyFalt`):
  dolda: `eld-montor-orgnr-wrap`, `eld-montor-kontakt-wrap`,
  `eld-montor-epost-wrap`, `eld-montor-rensa-wrap`, `eld-ovrigt-wrap`.
  Endast Företagsnamn syns och är obligatoriskt.
- KUNDFLODE=0: alla fält visas. Namn och telefon obligatoriska.

Server har samma regel (startklart/routes/eldstad.py:714-726): i
KUNDFLODE=1 kastas montor_namn/telefon/epost/orgnr bort.

Konstruktion + Förbränningsluft (static/js/eldstad.js:2814-2818):

- `_KUNDFLODE_OANVANDA['konstruktion'][0160] = false` → fältet visas.
- `_KUNDFLODE_OANVANDA['forbranningsluft'][0160] = false` → fältet visas.
- Rökrör (`eld-rokror-wrap`): dold eftersom i8 Cosi har värdet i
  registret (static/js/eldstad.js:2878-2887 `eldKundflodeApplyRegister`).

## 2. Fält för fält (Täby, Contura i8 Cosi, invändig)

| steg | sektion | etikett | falt-id | typ | obligatoriskt | förifyllt / varifrån | finns i register men frågas? | vem vet | används i handling | krävs av kommunen (0160) | dubblett? |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Fastighet | Kommun | `eld-kommun` | select | ja (JS i eldSearch) | nej — användaren väljer | nej | kund | alla PDF:er (beteckning, nummer) + `/api/actions/kommunkrav` | ja (inlämnas i steg 1_fastighet) | nej |
| 1 | Fastighet | Trakt | `eld-trakt` | text | ja | nej | nej | kund | beteckning i alla PDF:er (startklart/generators/kontrollplan_eldstad.py:45) | ja (fastighet) | nej |
| 1 | Fastighet | Nummer (block:enhet) | `eld-nummer` | text | ja | nej | nej | kund | beteckning | ja | nej |
| 1 | Fastighet | (dolda) `eld-block`, `eld-enhet` | hidden | derivat | — | parse från "block:enhet" (static/js/wizard.js nummerFiltrera) | ja — härleds | — | beteckning | ja | ja (speglar nummer) |
| 1 | Fastighet | — | `eld-btn-sok` | knapp | — | — | — | — | hämtar byggnader från LM via `/api/eldstad/search` | — | — |
| 1 | Byggnad | (karta — klicka byggnad) | `eld-map` | leaflet-polygon | ja (eldSteg1Nasta säger "Välj byggnaden...") | lagret kommer från LM fastighet+byggnader | nej | kund | planritning_eldstad.py (polygon), situationsplan.py (hus på tomt), fasadritning via mått | ja (planritning kräver husets fotavtryck) | nej |
| 1 | Byggnad | Byggnadsarea (visas) | `eld-sel-bya-hint` | text | nej | LM-polygon area_kvm (routes/eldstad.py search) | nej | — | ej i PDF | nej | nej |
| 1 | Byggnad | Fastighetstyp | `eld-byggnadstyp` | radio | ja | enbostadshus default | delvis — LM `andamal1_beskrivning` finns men mappas ej automatiskt | kund | etjanst_falt `byggnadstyp` (TAB-BYGG-PBL_411_field) | ja (byggnadstyp) | nej |
| 1 | Byggnad | Antal våningar | `eld-antal-van` | seg | ja | 1 default | nej — frågas trots att LM-byggnad ofta har antal_vaningar (ej inhämtat) | kund | kundguiden (beteckning), ej PDF | nej (ej eget kommunfält) | nej |
| 2 | Åtgärd | Vad vill du göra | `eld-atgard` | seg | ja | Nyinstallation default | nej | kund | etjanst `atgard` (TAB-BYGG-PBL_409_field) | ja | nej |
| 2 | Eldstad | Typ av eldstad | `eld-typ` | select | ja (JS) | registret sätter det automatiskt när produkt vald — visas då **dölds** i KUNDFLODE=1 (static/js/eldstad.js:2880) | **ja** — registret har `typ` (routes/produkter.py) ändå frågas i KUNDFLODE=0 | kund | ej i PDF, inget kommunfält | nej | nej |
| 2 | Eldstad | Varumärke | `eld-brand-grid` | brand-card | ja | nej — användaren väljer | nej | kund | marke_modell (TAB-BYGG-PBL_482); kundguiden | ja (marke_modell) | nej |
| 2 | Eldstad | Modell | `eld-mod-sel` | select | ja | fylls efter varumärke från `/api/eldstad/modeller` | nej | kund | marke_modell | ja | nej |
| 2 | Eldstad | (faktaruta) Nominell effekt | `eld-matt-ruta` | text | — | **register**: produkt.specs.effekt_kw (routes/produkter.py:71) | — | — | **ingenstans** (inte i någon PDF, inte i e-tjänstfält) | nej | nej |
| 2 | Eldstad | (faktaruta) Verkningsgrad | `eld-matt-ruta` | text | — | **register**: verkningsgrad | — | — | **ingenstans** | nej | nej |
| 2 | Eldstad | (faktaruta) Rökgastemperatur | `eld-matt-ruta` | text | — | **register**: rokgas_temp_c | — | — | **ingenstans** | nej | nej |
| 2 | Eldstad | (faktaruta) Rökrörsdiameter | `eld-matt-ruta` | text | — | **register**: rokror_diameter_mm | — | — | **ingenstans** i PDF, **ingenstans** i e-tjänstfält | nej | nej |
| 2 | Eldstad | (faktaruta) Provad enligt | `eld-matt-ruta` | text | — | **register**: en_standard | — | — | **ingenstans** | nej | nej |
| 2 | Eldstad | (faktaruta) DoP-nummer | `eld-matt-ruta` | text | — | **register**: specs.dop_nummer | — | — | finns i DoP-PDF:en som bifogas | nej | nej |
| 2 | Eldstad (manuellt) | Tillverkare | `eld-tillverkare` | text | ja (manuellt läge) | tomt | — | kund | marke_modell | ja | ja (speglar Varumärke) |
| 2 | Eldstad (manuellt) | Modell | `eld-modell` | text | ja (manuellt) | tomt | — | kund | marke_modell | ja | ja (speglar Modell) |
| 2 | Eldstad (manuellt) | Typ | `eld-typ-produkt` | select | nej | — | — | kund | **ingenstans** | nej | ja (speglar `eld-typ`) |
| 2 | Eldstad (manuellt) | Effekt (kW) | `eld-effekt` | number | ja (manuellt) | tomt | — | kund/tillverkare | **ingenstans** | nej | nej |
| 2 | Eldstad (manuellt) | Rökgastemperatur °C | `eld-rokgas-temp` | number | ja (manuellt) | tomt | — | tillverkare | **ingenstans** | nej | nej |
| 2 | Eldstad (manuellt) | Verkningsgrad | `eld-verkningsgrad` | number | ja (manuellt) | tomt | — | tillverkare | **ingenstans** | nej | nej |
| 2 | Eldstad (manuellt) | Vikt (kg) | `eld-vikt` | number | ja (manuellt) | tomt | — | tillverkare | etjanst `vikt` (TAB-BYGG-PBL_483); styr `tung_eldstad` → konstruktionshandling (static/js/eldstad.js:410-431) | ja (vikt) | nej |
| 2 | Eldstad (manuellt) | Prestandadeklaration (DoP) | `eld-dop-eldstad` | file | ja (manuellt) | — | **ja** — nyaste DoP finns i register, men manuellt kräver fil | kund | bilaga `dop_eldstad` i ovriga | ja (ovriga bilagor) | nej |
| 2 | Eldstad | Rökrördiameter | `eld-rokror-diam-seg` | seg | ja (när register saknar) | dold när registret har värde (i8 Cosi: 150 mm) | — | kund | **ingenstans** | nej | nej |
| 2 | Eldstad | Konstruktion eldstad placeras på | `eld-barande-konstruktion` | select | ja (JS/server) | tomt | nej | kund | etjanst `konstruktion` (TAB-BYGG-PBL_484) + kontrollplan-kolumn | ja (konstruktion) | nej |
| 2 | Eldstad | ...fritext (vid "Annat") | `eld-barande-fritext` | text | ja om 'annat' | tomt | — | kund | följer konstruktion | nej | nej |
| 2 | Eldstad | Hur förbränningsluft tillförs | `eld-forbranningsluft` | select | ja (JS/server) | tomt | nej | kund | etjanst `forbranningsluft` (TAB-BYGG-PBL_486) | ja (forbranningsluft) | nej |
| 2 | Eldstad | ...fritext (vid "Annat") | `eld-forbrann-fritext` | text | ja om 'annat' | tomt | — | kund | följer forbranningsluft | nej | nej |
| 2 | Rökkanal | Rökkanal-typ | `name=rokkanal` | radio | ja | 'befintlig' default | nej | kund | påverkar `fasad_paverkas` (TAB-BYGG-PBL_425 mappning startklart/rules/kommunkrav.py:465-472), kontrollplan `rader_befintlig_tillagg` (kontrollplan_eldstad.py:60-61), filpaketets inkluderingar | indirekt (via fasad_paverkas) | nej |
| 2 | Skorsten | Varumärke (skorsten) | `sk-varu-sel` | select | ja (när ≠ befintlig) | tomt — användaren väljer | registret har varumärken (`/api/skorsten/varumarken`) | kund/montör | **enbart DoP-PDF**; e-tjänstens `marke_modell` är ett enda fält för både eldstad och rökkanal | nej (används ej direkt i kommunfält) | nej |
| 2 | Skorsten | Modell (skorsten) | `sk-mod-sel` | select | ja | tomt | registret har modeller per märke | kund/montör | **enbart DoP-PDF** | nej | nej |
| 2 | Skorsten (manuellt) | Tillverkare | `eld-sk-tillverkare` | text | ja | tomt | — | montör | **ingenstans** (endast validering i rules/produktdata.py:78) | nej | ja (speglar Varumärke skorsten) |
| 2 | Skorsten (manuellt) | Modell | `eld-sk-modell` | text | ja | tomt | — | montör | **ingenstans** | nej | ja (speglar Modell skorsten) |
| 2 | Skorsten (manuellt) | Innerdiameter (mm) | `eld-sk-inner-diam` | number | ja | tomt | — | montör | **ingenstans** (produktdata.py:95 validerar matchning mot eldstad) | nej | nej |
| 2 | Skorsten (manuellt) | Ytterdiameter (mm) | `eld-sk-ytter-diam` | number | nej | tomt | — | montör | **ingenstans** | nej | nej |
| 2 | Skorsten (manuellt) | Max rökgastemperatur °C | `eld-sk-max-temp` | number | nej | tomt | — | montör | **ingenstans** (produktdata.py:101 validerar temperaturmatchning) | nej | nej |
| 2 | Skorsten (manuellt) | Material | `eld-sk-material` | text | nej | tomt (plh "rostfritt stål") | — | montör | **ingenstans** | nej | nej |
| 2 | Skorsten (manuellt) | CE-märkt | `eld-sk-ce` | checkbox | — | checkat default | — | montör | **ingenstans** (produktdata.py:108 kastar fel om false) | nej | nej |
| 2 | Skorsten | Prestandadeklaration skorsten (DoP) | `eld-dop-skorsten` | file | **valfri för Täby** (kommunkrav `dop_skorsten.niva='valfri'`, rules/kommunkrav.py:457-463) | — | nej | kund/montör | bilaga `dop_skorsten` i ovriga | valfri | nej |
| 2 | Konstruktionshandling | Konstruktionshandling | `eld-konstruktionshandling` | file | ja om tung eldstad eller utanpåliggande | — | nej | kund | bilaga `konstruktionshandling` i ovriga | ja (ovriga) om tillämpligt | nej |
| 2 | Fasadritning (KUNDFLODE=0) | Fasadritning(ar) | `eld-fasadritning` | file (flera) | ja (Täby kräver vid invändig) | — | nej | kund | bilaga `fasad` | ja (fasad) | nej (ersätts av genererad ritning vid KUNDFLODE=1) |
| 2 | Entreprenör | Företagsnamn | `eld-montor-firma` | text | ja (båda flöden) | tomt (localStorage återställs via Rensa-knappen) | nej | kund | etjanst `installator` (TAB-BYGG-PBL_485); kundguide | ja (installator) | nej |
| 2 | Entreprenör | Org.nr | `eld-montor-orgnr` | text | nej (KUNDFLODE=0), DOLT (KUNDFLODE=1) | tomt | nej | kund | **ingenstans** i kommunfält, visas i kundguide-footer vid KUNDFLODE=0 | nej | nej |
| 2 | Entreprenör | Kontaktperson | `eld-montor-namn` | text | ja (KUNDFLODE=0) / DOLT (K=1) | tomt | nej | kund | kundguide-footer | nej | nej |
| 2 | Entreprenör | Telefon | `eld-montor-telefon` | tel | ja (K=0) / DOLT (K=1) | tomt | nej | kund | kundguide-footer | nej | nej |
| 2 | Entreprenör | E-post | `eld-montor-epost` | email | nej (K=0) / DOLT (K=1) | tomt | nej | kund | kundguide-footer | nej | nej |
| 2 | Övrigt | Foton | `eld-foton` | file | nej | — | nej | kund | **ingenstans** i bilagor (routes/eldstad.py sparar men filen bifogas ej automatiskt) | nej | nej |
| 3 | Planritning | Våning (botten/över) | `eld-vaning-seg` | seg | ja om ≥2 våningar | bottenvåning default | nej | kund | planritning_eldstad.py (vilken planritning som genereras) + kundguide | nej (eget kommunfält saknas) | nej |
| 3 | Planritning | Rum | `eld-rum-seg` + fritext | seg/text | ja | 'Vardagsrum' default | nej | kund | planritning (etikett), kundguide-text | nej | nej |
| 3 | Planritning | Rum på övervåning (om skorsten går igenom) | `eld-rum-ov-seg` | seg/text | ja om ≥2 våningar | 'Sovrum' default | nej | kund | planritning (etikett) | nej | nej |
| 3 | Planritning | Placering (klicka i ritningen) | `eld-canvas` | canvas-klick | ja | nej | nej | kund | planritning_eldstad.py (eldstads-symbol), fasadritning (skorstens läge längs tak), zonfrågor | nej (framgår av bifogad planritning) | nej |
| 3 | Planritning | Zonfrågor (innervägg, sidor, brännbart material) | `eld-zoner-fragor` | dynamiskt | ibland (skärpta krav vid närhet till vägg/hörn) | nej — frågas kontextuellt efter placering | nej | kund | planritning-noteringar, kontrollplan-noter | nej | nej |
| 4 | Fasad (KUNDFLODE=1) | Takform | `eld-takform-grid` | kort | ja | — (sadeltak standard-aktiverat vid förhandsvisning) | **delvis** — Lantmäteriet/topo50 har byggnadsdata, men takform härleds ej automatiskt | kund | fasadritning.py | ja (fasad) | nej |
| 4 | Fasad | Vägghöjd (m) | `eld-vagghojd-m` | text+range | ja (default 2,7) | 2,7 m standard | **delvis** — byggnads-/topodata känner takhöjd, men `vagghojd` härleds ej | kund | fasadritning.py `_rakna_nock`, `_validera` | ja (fasad) | nej |
| 4 | Fasad | Taklutning (grader) | `eld-taklutning-grader` | text+range | ja om ≠ platt (default 27°) | 27° standard | nej | kund | fasadritning.py | ja (fasad) | nej (väljs alternativt till nockhöjd) |
| 4 | Fasad | Nockhöjd (m) | `eld-nockhojd-m` | text+range | alternativ till taklutning | beräknas från vägghöjd + taklutning | nej | kund | fasadritning.py | ja (fasad) | ja (växel mot taklutning) |
| 4 | Fasad | Skorstenens höjd över tak (m) | `eld-skorsten-over-nock-m` | text+range | ja (default 1,0) | 1,0 m standard | nej | kund | fasadritning.py, NVI3000-kontroll | ja (fasad) + kontrollplan (branschstandard) | nej |
| 4 | Fasad | (vid befintlig) höjd över tak vid skorstenen | `eld-befintlig-hojd-m` | text+range | ja om befintlig | 1,0 m | nej | kund | fasadritning.py | ja | nej |
| 4 | Fasad | "Jag har en egen fasadritning" | `eld-fasad-upload-sec` fil | file | valfri | — | nej | kund | ersätter genererad fasad i bilaga `fasad` | ja (fasad) | nej |
| 5 (K=1) / 4 (K=0) | Handlingar | Ladda ner / mejla | — | knapp | — | — | — | — | hela handlingspaketet | — | — |

## 3. Observationer

### Fält som frågas men inte används någonstans

- **Skorstensfält i manuellt läge** (tillverkare, modell, innerdiameter,
  ytterdiameter, max rökgastemp, material, CE) används bara för
  validering mot eldstad (rules/produktdata.py:78-108). Värdena skrivs
  varken in i någon genererad PDF eller i Täbys e-tjänstfält
  (data/byggr/0160.json:53-99). Enda vägen till kommunen är via
  DoP-skorsten-PDF:en som bifogas när kunden laddar upp den.
- **Rökrördiameter**, **Max rökgastemperatur**, **Verkningsgrad**,
  **Rökgastemperatur** (eldstad) — visas i faktarutan när registret har
  värdet, men syns inte i någon genererad PDF och mappas inte till något
  kommunfält. Information till kunden, inte till kommunen.
- **Foton** (`eld-foton`) sparas men bifogas inte handlingspaketet
  (routes/eldstad.py — ingen `_FOTON_entries`).
- **Typ av eldstad** (`eld-typ`) används varken i PDF eller e-tjänstfält
  — bara för rimlighetskontroll och för att välja rätt DoP-mall i
  registret.
- **Tilluftsintag på grannhus** (TAB-BYGG-PBL_487 i Täbys e-tjänst)
  frågas aldrig i UI:t men ingår i kommunens formulär. Kommentar
  `Tilluft grannhus — avstandsbaserat` (static/js/eldstad.js:3589)
  antyder att det var tänkt men inte implementerat.

### Fält där registret har värdet men användaren får skriva

- **Antal våningar** — Lantmäteriets byggnadsdata innehåller normalt
  antal våningar (`antal_vaningar`-flaggan) men hämtas inte från LM.
- **Takform / Vägghöjd / Nockhöjd** — topo50 och byggnadsdata har
  takhöjd och fotavtryck; takformen härleds inte automatiskt. Kunden
  klampar på standardvärden 2,7 m / sadeltak / 27°.
- **Fastighetstyp** — LM-byggnad har `andamal1_beskrivning` men värdet
  mappas inte till eldstads-flödet, användaren klickar manuellt
  Enbostadshus/Fritidshus/Flerbostadshus.
- **Typ av eldstad i KUNDFLODE=0** — registret sätter värdet men fältet
  visas ändå (manuellt läge kräver det).

### Fält som visas för invändig men hör till ett annat fall

- Hela fasadritnings-uppladdningen `eld-fasad-upload-sec` visas när
  fasad krävs — Täby kräver fasad även för invändig, så här är det
  korrekt.
- I KUNDFLODE=1 är uppladdningen dold (ersätts av steg 4).
- `eld-utanpa-falt` (position längs fasad etc.) hör bara till
  utanpåliggande och döljs korrekt vid invändig
  (static/js/eldstad.js:365-371).

### Fält som dubblerar varandra

- **Nummer** i steg 1 skrivs som "block:enhet" och delas sedan upp i
  hidden `eld-block` och `eld-enhet` — speglingsdubblett men oskadlig.
- **Varumärke/Modell** (register) och **Tillverkare/Modell** (manuellt)
  speglar varandra. Kundguide/e-tjänst använder alltid de senare — JS
  kopierar värdena vid "Min modell finns inte".
- **Taklutning** och **Nockhöjd** är två sätt att ange samma geometri
  och är korrekt alternativ (segmented switch i `eld-tak-val`).

### Ordning som kan förvirra

- **Konstruktion eldstad placeras på** frågas i steg 2 innan kunden
  valt placering i planritningen (steg 3) — vissa svar (t.ex.
  "träbjälklag" vs "betongplatta på mark") beror på vilken våning
  eldstaden hamnar på. Frågan borde flyttas till steg 3 eller få
  bottenvåning/övervåning som förifyllt kontextual hint.
- **Rum** frågas i steg 3 (planritning) — användaren vet oftast rummet
  redan i steg 1/2. Inte fel men kunde flyttas för att gruppera
  kundens beslut (steg 2 är redan långt).
- **Ny invändig / utanpåliggande / befintlig** väljs efter att eldstad
  är vald men bestämmer vilka fält som dyker upp — hoppar placering
  mellan eldstads- och skorstensvarumärke.

## 4. Förslag

Sorterade efter störst nytta för kunden.

### Förslag 1 — Dölj hela manuellt-läget för skorsten när Täby inte behöver fälten

- **Vad:** När DoP skorsten är `valfri` (Täby, rules/kommunkrav.py:
  457-463) och användaren väljer "Min modell finns inte i registret" så
  samla bara `sk_tillverkare` + `sk_modell` + `sk_inner_diameter_mm`
  (mm-matchning mot eldstadens stos). Dölj ytterdiameter, max temp,
  material och CE.
- **Varför:** Tabellens rader 34-39 visar att `sk_ytter_diameter_mm`,
  `sk_max_rokgas_temp_c`, `sk_material`, `sk_ce_markt` aldrig når PDF
  eller e-tjänstfält — bara rimlighetsvalidering.
- **Effekt:** 4 obligatoriska/valfria fält färre för kunden.
- **Kräver Max beslut:** nej (ändrar bara UI-synlighet, inga regel-/
  handlingsändringar).
- **Storlek:** S.
- **Risk:** Låg. Grep på `eld-sk-ytter-diam`, `eld-sk-max-temp`,
  `eld-sk-material`, `eld-sk-ce` ger träffar i static/index.html:
  756-773, static/js/eldstad.js (sk-flöde) och eldstad_prep.py.
  Tester i tests/test_produktdata*.py (produktdata.py:78-108) kan
  påverkas — de kör på fält som finns i payload oavsett UI.

### Förslag 2 — Fyll i vägghöjd/takform/nockhöjd från Lantmäteriet

- **Vad:** Fasadsteg 4 hämtar takform och nock från topo50/
  byggnadsdata i LM när tillgängligt. Visa "Lantmäteriet:
  X,Y m — Justera om fel".
- **Varför:** Tabellen visar att dessa klampar på standardvärden
  (2,7 m / sadeltak / 27°) som kunden sällan ändrar.
- **Effekt:** Förhandsvisningen stämmer oftare direkt; kunden slipper
  mäta eller gissa.
- **Kräver Max beslut:** nej (ingen regel, ingen ny handling).
- **Storlek:** M (ny LM-fråga + fallback om saknas).
- **Risk:** Medel. Tester: tests/test_eldstad_fasad_*.py +
  test_fasad_payload.py läser standardvärdena. Kvarstår fallback-
  värdena i HTML.

### Förslag 3 — Flytta "Konstruktion eldstad placeras på" till steg 3

- **Vad:** Fältet `eld-barande-konstruktion` flyttas från steg 2 till
  steg 3 (efter våningsvalet).
- **Varför:** Svaret beror på var eldstaden står. I dag frågas det
  innan kunden valt våning eller placering.
- **Effekt:** Kunden kan svara med facit framför sig.
- **Kräver Max beslut:** nej (ej regel).
- **Storlek:** S.
- **Risk:** Låg. Tester: inga som jag sett läser steget direkt;
  payload till `/api/eldstad/generate` behöver bara fältet med vid
  generering.

### Förslag 4 — Göm "Typ av eldstad" helt i KUNDFLODE=1

- **Vad:** `eld-typ-wrap` döljs även när manuellt läge används i
  KUNDFLODE=1, eftersom e-tjänsten (Täby) inte har fält för typ.
  Frågas bara när flöde kräver typ för att välja genererad DoP-mall.
- **Varför:** Fältet används aldrig i PDF eller kommunfält (tabell
  rad 10). Bara i KUNDFLODE=0 kan det vara användbart.
- **Effekt:** 1 fält färre i steg 2.
- **Kräver Max beslut:** nej.
- **Storlek:** S.
- **Risk:** Låg. Grep: static/js/eldstad.js:2880 reglerar redan
  synligheten; utöka till att alltid dölja när register-produkt.

### Förslag 5 — Antal våningar från Lantmäteriet

- **Vad:** Hämta antal_vaningar från LM-byggnad och förifyll segmentet
  i steg 1. Ta bort frågan om bara ett värde kan vara rätt
  (fritidshus/enplans).
- **Varför:** Tabell rad 8 visar att kunden skriver in något som
  redan finns i LM.
- **Effekt:** 1 fält mindre i hälften av fallen.
- **Kräver Max beslut:** nej.
- **Storlek:** M (ny inhämtning + fallback).
- **Risk:** Låg-medel. Tests kring eldstad_search + wizard-validering.

### Förslag 6 — Lägg till "Tilluftsintag på grannhus"-frågan

- **Vad:** Ny fråga i steg 2 "Finns tilluftsintag på grannhus som kan
  störas av röken?" (ja/nej + fritext) och mappa till
  TAB-BYGG-PBL_487_field (data/byggr/0160.json:96-99).
- **Varför:** Täbys e-tjänst har fältet, StartKlart lämnar det tomt.
- **Effekt:** Komplett e-tjänstinlämning utan manuella tillägg från
  kunden.
- **Kräver Max beslut:** ja — ändrar kundens handlingar (ny
  obligatorisk fråga).
- **Storlek:** S.
- **Risk:** Låg. Nya tester behövs men ingen bryts.

### Förslag 7 — Ta bort foton-fältet, eller bifoga foton automatiskt

- **Vad:** Antingen dölj `eld-foton` (det används inte i bilagorna),
  eller lägg till bifogning av foton i bilagan "Övriga".
- **Varför:** Tabell rad 46 visar att foton sparas men inte skickas
  med.
- **Effekt:** Kunden slipper undra varför det inte syns, eller får
  skicka med bilder som faktiskt behövs.
- **Kräver Max beslut:** nej (dölj) / ja (bifoga som bilaga).
- **Storlek:** S/M.
- **Risk:** Låg.

### Förslag 8 — Byt faktaruta från 6 rader till "Hämtat ur registret" sammandrag

- **Vad:** När en produkt väljs, visa kort "Ur registret: 7 kW,
  verkningsgrad 77%, EN 13229:2001, DoP Ci8 Cosi-CPR-220901" i en
  rad istället för tabell.
- **Varför:** Faktarutan visar värden som varken går till kommun
  eller används i PDF (bara till DoP:en som redan är bifogad). Kunden
  behöver signalen "vi vet det" utan att studera tabellen.
- **Effekt:** Mindre kognitivt fält i steg 2, snabbare att läsa.
- **Kräver Max beslut:** nej.
- **Storlek:** S.
- **Risk:** Låg. Tests kring `eld-matt-ruta` syns i Playwright-svit.

### Förslag 9 — Mappning Fastighetstyp från Lantmäteriets ändamål

- **Vad:** Om LM-byggnad har `andamal1_beskrivning` i
  (Småhus/Fritidshus/Flerbostadshus/…) — förifyll fastighetstypen
  och visa "Lantmäteriet: X — Ändra om fel".
- **Varför:** Tabell rad 7 visar att användaren klickar något som
  ofta redan är känt.
- **Effekt:** 1 fält förifyllt.
- **Kräver Max beslut:** nej.
- **Storlek:** S.
- **Risk:** Låg.

### Förslag 10 — Enhetlig "Varumärke/Modell"-benämning

- **Vad:** Byt "Tillverkare" (manuellt läge) till "Varumärke" i både
  eldstad och skorsten. Server-API behåller sin kolumn.
- **Varför:** Reglerna säger "matcha på (varumarke, modell, typ)"
  (CLAUDE.md "Filter och matchning i produktregistret") men UI
  blandar "Varumärke" i register-läge och "Tillverkare" i manuellt
  läge.
- **Effekt:** Konsistent terminologi, mindre förvirring.
- **Kräver Max beslut:** nej.
- **Storlek:** S.
- **Risk:** Låg. Grep: `eld-tillverkare`, `eld-sk-tillverkare` syns
  bara i HTML + eldstad.js.

## Föreslagen ny stegordning för invändig rökkanal (kort)

1. Fastighet + byggnad (Lantmäteriet fyller fastighetstyp, antal
   våningar, takhöjd).
2. Eldstad: åtgärd + varumärke/modell (register först, manuellt fält
   bara vid behov). DoP från register — ingen fil.
3. Skorsten: varumärke/modell + ev. DoP-fil (ingen inner/ytter/temp/
   material/CE när Täby inte kräver dem).
4. Placering: våning → rum → klick i planritningen → **konstruktion
   eldstaden placeras på** (nu med kontext).
5. Fasad (genereras): takform/höjd förifyllda från LM, kund justerar
   vid behov. Tilluftsintag grannhus. Entreprenör.
6. Handlingar.
