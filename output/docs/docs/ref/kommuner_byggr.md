# Kommunkrav, ByggR-e-tjänsterna, åtgärdstyper och regelverk

> Flyttat ordagrant ur CLAUDE.md i session 100. Läses vid behov, se Referensfiler i CLAUDE.md.

## Kommunkrav (`startklart/rules/kommunkrav.py`)

`krav_for(kommun_kod, arendetyp) -> dict` — returnerar kommunspecifika krav. Default används om kommunen saknas i `_KRAV`-dict.

**Eldstad-dict:** `fasad_rokkanal_typer` (lista med rökkanaltyper som kräver fasadritning), `fasad_text` (visningstext för warning/extra\_notes), `fasad_kalla` (dict med url/sida/dokument, eller None för default).

**Default eldstad:** fasad krävs för `invandig` och `utanpaliggande` (och numera `befintlig` för pilotens fem kommuner — beslut 2026-10-12: fasadritning krävs i alla fem även vid befintlig skorsten; styrs via `bilagor.falt` i `data/byggr/<kod>.json`, läses av `startklart/rules/fasad.py:fasadritning_niva`).

**0117 Österåker:** fasad krävs för alla tre typer (`invandig`, `utanpaliggande`, `befintlig`); 5 bilagefält (planritning/fasadritning/fasad\_sektion/prestandadeklaration/ovriga); `fasad_sektion` (1161) har `dokument=[]` — StartKlart genererar ingen sektionsritning för eldstad; `fasad_paverkas` via OST-BYGG-PBL\_425; `kundguide_noter` inkl. sotarintyg (krävs för slutbesked) och prestandadeklaration (fält 1180).

**0188 Norrtälje:** fasad krävs även för `befintlig` — källa: `anmalan-pbl.pdf` sida 4: *"Minst 2 fasadritningar i skala 1:100. Ritningarna ska visa skorstenens placering och utformning."* Session 154: `etjanst_falt.eldstadstyp` har alternativ-mappning (bastukamin, braskamin, kassett_i_befintlig_oppen_spis, kalekugn, vedspis_koksspis, varmepanna, oppen_spis) ur kartläggningen 2026-10-15 (`output/spec/kartlaggning_0188_2026-10-15.md`); routes/eldstad.py bygger raden `Vilken typ av eldstad eller rökkanal gäller anmälan?` i tabellen när `eldstad_typer` är satt, annars fallback `Kryssa den typ som stämmer, t.ex. Braskamin`.

**dop_skorsten.niva** (session 97b, nytt per-kommun fält i `_KRAV['eldstad'][kod]`): `kravs` = kommunen listar DoP skorsten explicit; `valfri` = inte uttryckligen listad. Pilotkommuner: 0115 Vallentuna (`kravs`, egen VA-PBL_1159-rad), 0117 Österåker (`kravs`, OST-BYGG-PBL_1180 Prestandadeklaration), 0160 Täby (`valfri`, ligger i Övriga), 0162 Danderyd (`valfri`, nämns inte), 0188 Norrtälje (`valfri`, DoP nämns inte i checklistan). Används av `upload.py:_handling_niva` för per-handling-saknas-rader.

**Endpoint:** `GET /api/actions/kommunkrav/{kod}?arendetyp=eldstad` — exponeras till frontend; anropas i `eldstad.js` vid kommunbyte och lyckad fastighetssökning; styr synlighet för `eld-fasad-upload-sec` i `eldUpdateRokkanal()` via `ELD_KOMMUNKRAV.fasad_rokkanal_typer`. **Fasad-ledtext:** `eld-fasad-hint` (`.field-hint`-div) uppdateras i `eldUpdateRokkanal()`: rad 1 = "Kommunen begär: " + `ELD_KOMMUNKRAV.fasad_text`, rad 2 = generisk instruktion. Inga literala kommunnamn i JS — all kommunspecifik text kommer från servern.

**bilagor** (`dict['bilagor']`): generell bilagemodell — `{format, notering, falt, samlad_etikett, filtyper, max_mb, kalla}`. `format` = `'separata'` | `'samlad'` | `'bada'`. Varje fält har `{id, etikett, dokument: [logiska nycklar], skalor: [int]|None}`. `notering` (valfri sträng) visas i etjanst-svaret och i etjanst_underlag.pdf. Logiska nycklar: `situationsplan`, `planritning`, `fasad`, `dop_eldstad`, `dop_skorsten`, `kontrollplan`, `konstruktionshandling`, `handlingspaket`, `etjanst_underlag`, `rivningsplan`, `fasad_foto`. `handlingspaket` och `etjanst_underlag` är reserverade — hamnar aldrig i separata fält. Nyckel→filnamn-mappning i `startklart/rules/bilagor.py` (`_DOKUMENT_FILNAMN`). `bygg_bilagor(bilagekrav, dokument)` → `(alternativ_lista, warnings)` — returnerar `[{'alternativ': str, 'falt': [...], 'hint'?: str}]`. `format='separata'`: 1 alternativ. `format='samlad'`: 1 alternativ med alla filer. `format='bada'`: 2 alternativ — separata (individuella filer) och samlad (exakt 1 fil: handlingspaket.pdf); hint = `'Välj ETT av alternativen — ladda inte upp båda'`. Skalor från bilagekrav skickas till `generate_situationsplan_pdf(skalor=)` och `generate_planritning_inomhus_pdf(skala=)`; inga hårdkodade skalvärden i route eller PDF-generator. **Ny kommun:** lägg till post i `_KRAV[kod]` med `'bilagor': {...}` och `'kalla'`-hänvisning; ingen kodändring krävs i routes eller JS.

**`pbl_id` är per ByggR-installation — återanvänd aldrig mellan kommuner.** Samma numeriska suffix (t.ex. 1160) kan ha helt olika etiketter: Norrtälje `PBL_1160` = "Kontrollplan", Täby `TAB-BYGG-PBL_1160_field` = "Fotografi" (verifierat session 54). Varje kommuns bilagekrav måste hämtas via `browser_evaluate` på live `attachments_page` i respektive e-tjänst. `pbl_id=None` är tillåtet som platshållare tills browser_evaluate körts — men sätt alltid `pbl_id_anmarkning` som förklaring. Borttag av `pbl_id_anmarkning` signalerar att ID:t är verifierat.

## ByggR-ifyllnad

`startklart/etjanst/byggr.py` exporterar `bygg_ifyllnadsplan(kommun_kod, arendetyp, etjanst_data, filer) -> list[steg]`.

**Live-ifyllnad kräver:**
(a) GDPR-beslut tagna av Max (se docs/gdpr_utredning.md)
(b) Maxs uttryckliga OK per session — ett mål i en sammanfattning är inte ett godkännande
(c) Max utför BankID-inloggning manuellt
(d) Aldrig Skicka/Signera/Bekräfta/Spara utkast — dessa är förbjudna steg och avvisas av valideraren
(e) Filuppladdning endast efter separat OK per session

**selektor-filer:** `startklart/data/byggr/{kod}.json` — versionerade; uppdateras bara efter ny live-kartläggning med BankID.
**Personnummer i testläge:** sätt BYGGR_TESTLAGE=1; accepterar 191212-1212 och 194909-XXXX. Riktiga personnummer avvisas i testläge.
**fieldDefId:** per ByggR-installation — återanvänd ALDRIG mellan kommuner.

**Gemensamma system-fält i ByggR:** Sökande/ombud-fält (569–577, 556–589, 566, 567, 951, 1095) har **identiska** fieldDefId-nummer i alla kartlagda installationer (Täby TAB-BYGG-PBL_, Vallentuna VA-PBL_, Danderyd DAN_PBL_, Norrtälje PBL_). Dessa är sannolikt plattformsgemensamma — enbart prefix skiljer. Eldstad-specifika fält (åtgärd, fasad, byggnadstyp m.fl.) har unika nummer per installation. **Undantag: Österåker (OST-BYGG-PBL_) avviker** — sökande-fält nr 1–9 istf 569–577; ombud-fält (copyDinaUppgifter-sidan) ej kartlagda.

**Vallentuna (0115) bilagor:** Generisk konfiguration med 4 fält: Fasad/planritning (VA-PBL_1157), Fasadritningar med marklinjer (VA-PBL_1159), Övrigt (VA-PBL_1173), Förslag till kontrollplan (VA-PBL_1177). Situationsplan och DoP har inga egna fält — laddas i Övrigt. Jämfört med Täby (13+ specifika fält) är Vallentuna betydligt enklare.

**Vallentuna (0115) fasad-fråga:** `eldstad_typeOfBuilding` frågar "Påverkas fasad?" (VA-PBL_425, Ja/Nej) istället för rökkanal-typ. Inget rökkanal-typ-fält finns på sidan. Fältet styrs av `fasad_paverkas`-regeln i `kommunkrav.py`: utanpåliggande → "Ja", invändig → "Nej", befintlig → "Nej". Mappningen baseras på VA-PBL_425-hjälptexten; fasadritning kräver kommunen oavsett rökkanal-typ (fasad_rokkanal_typer=['invandig','utanpaliggande','befintlig']).

**ByggR-fastighetssökning via Playwright:** Fastighetsbeteckningssökning (RealEstateFieldDataProvider) kräver att hidden `TableResult`-fält populeras via jQuery-callback. Playwright kan ej trigga jQuery UI autocomplete `select`-event reliabelt → använd adresssökning (AddressFieldDataProvider) som fallback — validering passerar serverside utan TableResult.

**Danderyd (0162) ByggR:** IdP = GrandID (`login.grandid.com`) — AVVIKELSE vs Täby/Vallentuna/Norrtälje (CGI `eid-connect.funktionstjanster.se`). GrandID-origins (login.grandid.com, cdn.grandid.com, saml2.grandid.com) redan tillagda i `playwright_origins_bas.txt` (session 47). Danderyds-unikt steg `frivilligtLov` (PageId) visas direkt efter inloggning. `choosetypeofaction` använder SELECT-dropdown (DAN_PBL_1244, 43 alternativ, value `"Eldstad, installation eller ändring|eld"`) — AVVIKELSE vs radio-grupper i Täby/Vallentuna. Fastighet kräver plain-text-variant (DAN_PBL_1153 beteckning + DAN_PBL_1154 adress) via "Starta om e-tjänsten". Session 154 (kartläggning 2026-10-15): autocomplete finns på beteckningsfältet, så guiden instruerar `välj din fastighet i listan när förslagen visas` (ej `inget autocomplete`). `eldstad_typeOfBuilding` saknar fält 482–486 (märke/modell/vikt/konstruktion/installatör/förbränningsluft) — session 154: routes/eldstad.py bygger därför bara rader för fält som finns i `etjanst_falt`-mappningen, så tabellen `Fyll i uppgifter` visar enbart Vad vill du göra, Byggnadstyp, Påverkas fasad, Tilluftsintag för 0162. `byggnadstyp.alternativ.fritidshus = 'Annan byggnad'` (Max beslut 2026-10-15 18:00 — fritidshus saknas i Danderyds radio). Bilagor: 5 fält — Planritning (1158), Fasadritning (1160), Kontrollplan (1172), **Broschyr** (1181, logisk nyckel dop_eldstad/dop_skorsten — kommunen godkänner produktblad), Övrigt (1185). ChooseRole.aspx EJ FUNNEN — rollval sker via `privatorforetag`-sidan som i Täby/Vallentuna.

**Österåker (0117) ByggR:** URL `minut.osteraker.se/OST-BYGG-PBL`. IdP = Nexus (`idp2.osteraker.se`) — AVVIKELSE vs alla övriga (CGI/GrandID). Steg `frivilligtLov` (samma som Danderyd). `choosetypeofaction` använder **radio-knappar** (ej SELECT som Danderyd) — 10 åtgärder, "Eldstad" är ett av dem. Fastighetssökning via autocomplete fungerar direkt — TableResult populeras korrekt; ingen plain-text-variant behövs (avvikelse vs Danderyd). `eldstad_typeOfBuilding` steg 15: fält 409 (åtgärd), 425 (fasad Ja/Nej), 410 (fritext), 482–487 (märke/modell, vikt, konstruktion, installatör, förbränningsluft, tilluft); **Byggnadstyp 411 EJ funnet**. Bilagor steg 22: 4 filfält — Planritning (1157), Fasadritning (1160), Fasad- och sektionsritning (1161), Prestandadeklaration (1180), Övriga filtyper (1121) + Övriga upplysningar textarea (1152). `privatorforetag` steg 26: fält 118 (roll) + 1646 (Bolagsverkets Mina ombud, dolt för privatperson). Sökande-fält steg 28 (DinaUppgifter): fält 1–9 + 54 + 389 + 1094 — **AVVIKELSE**: nr 1–9 istf 569–577 som i Vallentuna/Danderyd; troligen äldre ByggR-konfiguration. Ombudsflödet (copyDinaUppgifter) ej kartlagt. Kommunen kräver: planritning, fasadritning, prestandadeklaration, kontrollplan; situationsplan ej nämnt. Sotarintyg/slutbesked: "Godkänt protokoll från sotaren (skorstensfejarmästaren)" → slutbesked. Selektor-fil: `startklart/data/byggr/0117.json`.

## Åtgärdstyper

**Filer:** `startklart/actions/__init__.py` (ACTION_REGISTRY, ACTION_MAP), `startklart/actions/resolver.py` (resolve_legal_type).

**ACTION_REGISTRY** — lista med dicts per åtgärd:
- `id`, `label`, `category`
- `legal_type` (lovfri/anmalan/bygglov)
- `conditions` (korttext om regler)
- `required_documents`, `optional_documents`
- `reuses_pipeline` (bool)
- `version` (v1/v2/v3)
- `enabled` (bool)

**resolve_legal_type(action_id, inom_detaljplan, area, avstand_grans, ny_skorsten, tung_eldstad, fasadandring_vasentlig, kulturhistorisk, paverkar_barande, paverkar_brandskydd, inom_skyddsomrade, rokkanal_typ) → dict:**
Justerar legal_type beroende på area, avstånd och planstatus.

Åtgärdsspecifik logik:
- **eldstad**: `rokkanal_typ` styr logiken — `'utanpaliggande'` sätter ny_skorsten=True och (om inom detaljplan) fasadandring_vasentlig=True → bygglov (PBL 9 kap 2 §); `'invandig'` → anmalan; `'befintlig'` → anmalan (beslut 2026-10-12: fasadritning krävs även här i piloten; se `startklart/rules/fasad.py:fasadritning_niva`); tung_eldstad lägger till konstruktionshandling. **KH-regel (2026-10-01):** KH krävs när `rokkanal='utanpaliggande'` ELLER eldstaden är tung (vikt > TUNG_ELDSTAD_KG eller okänd vikt). Frontend: `eldUpdateKonstruktionshandling()` i `eldstad.js` — döljer KH tills skäl finns; `_viktBlurrad`-flagga styr manuellt läge (KH visas ej medan montören skriver, bara vid blur+tom). KH-sektionen (`eld-konstruktionshandling-sec`) är ett eget wiz-card placerat direkt efter RÖKKANAL-sektionen (ej inuti ELDSTAD). Tröskel hämtas från server via `tung_eldstad_kg` i varumarken-svaret, lagras i `ELD_TUNG_ELDSTAD_KG`.
- **solceller**: kulturhistorisk/inom_skyddsomrade → bygglov; paverkar_barande/paverkar_brandskydd → anmalan; annars lovfri (Lag 2025:974 fr.o.m. 2025-12-01)
- **attefall_kompl/till/bostad**: area-gränser 15/9/15 kvm; avstand_grans < 4,5 m → grannemedgivande

**API-endpoints:**
- `GET /api/actions` — returnerar enabled actions
- `POST /api/actions/resolve` — body: `{action_id, inom_detaljplan, area, avstand_grans, rokkanal_typ, ...}`
- `POST /api/generate/solceller` — body: `SolcellerRequest` (se server.py)
- `POST /api/generate/eldstad` — multipart/form-data. Obligatoriska fält alltid: `kommun_kod`, `trakt`, `block`, `enhet`. Valfritt: `produkt_id` (UUID) — om satt hämtas `tillverkare`, `modell`, `effekt_kw`, `verkningsgrad`, `rokgas_temp_c`, `vikt_kg`, `rokror_diameter_mm` ur registret (formfälten ignoreras/åsidosätts). Utan `produkt_id` krävs `tillverkare`, `modell`, `effekt_kw`, `rokgas_temp_c`, `verkningsgrad` i formuläret. `rokror_diameter_mm` krävs om registret inte täcker det. `placement_x`/`placement_y` (float) krävs om LM-data innehåller en byggnad på fastigheten; saknas byggnad → valfria (planritning genereras ej). Övriga valfria fält: `typ`, `in_detaljplan`, `eldstad_typ`, `antal_vaningar`, `eldstad_vaning`, `rum`, `rokkanal_typ`, `rokkanal_fasad`, `rokkanal_position`, `vikt_kg`, `building_lat`/`building_lon`. Skorstenfält (`sk_tillverkare`, `sk_modell`, `sk_inner_diameter_mm`, `sk_ytter_diameter_mm`, `sk_max_rokgas_temp_c`, `sk_material`, `sk_ce_markt`) skickas om `rokkanal_typ != 'befintlig'`. Filuppladdningar: `dop_eldstad` (PDF, krävs om registret saknar DoP), `dop_skorsten` (PDF, valfri), `fasadritning` (PDF/PNG, multipel, krävs per kommunkrav), `konstruktionshandling` (PDF, valfri). Nya fält för genererad fasadritning (session 134, läses ur `request._form`): `takform` (sadeltak/pulpettak/valmat/platt), `vagghojd_m` (2,0–8,0), `taklutning_grader` (0–60) eller `nockhojd_m` (≤ 15), `skorsten_over_nock_m` (0,3–3,0; standard 1,0), `skorsten_beskrivning` (≤ 80 tecken). Finns `takform`+`vagghojd_m` och ingen uppladdad `fasadritning`, ritar servern `fasadritning_1.pdf` ur `target_poly` + `placement_x/y`. Uppladdad fasad vinner. Svar: `{files, handlingspaket, warnings}`.
- `POST /generate` — genererar handlingspaket för kompl/eldstad/rivning (se `GenerateRequest` i server.py)

## Regelverk (PBL)

Sedan **1 december 2025** (Lag 2025:974):
- Anmälningsplikten för lovfria komplementbyggnader är borttagen
- Areagränser: 45 m² total (max 30 m² per byggnad) inom detaljplan, 65 m²/50 m² utanför
- Termer "Friggebod" och "Attefallshus" ersatta med "komplementbyggnad" och "komplementbostadshus"
- Anmälningsplikt KVARSTÅR för tekniska installationer (VA, ventilation, eldstad)

**Brandskydd:**
- Avstånd < 8 m mellan byggnader → brandklass EI 30 krävs
- Yttervägg/tak inom 2 m från gräns → särskilda krav
