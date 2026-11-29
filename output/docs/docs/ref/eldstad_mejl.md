# Eldstadsflödet, mejlleveransen och handlingarna

> Flyttat ordagrant ur CLAUDE.md i session 100. Läses vid behov, se Referensfiler i CLAUDE.md.

## Mejlleverans (`startklart/mejl/`)

Modulen hanterar utskick av handlingar via e-post direkt till kunden (fastighetsägaren) på uppdrag av montören.

**GDPR-roller:** Montören är personuppgiftsansvarig för kund-epost. StartKlart är personuppgiftsbiträde. Kund-epostadressen lagras **aldrig** i DB — enbart maskad variant (an***@domain.se) i `mejl_utskick`.

**Filer:**

| Fil | Roll |
|-----|------|
| `startklart/mejl/innehall.py` | Delad källa för mejl och kundguide: `steg_lista(kommun_kod)` returnerar `[(rubrik, text, ej_ver)]` med `<b>`-markup för kommunspecifika navigeringssteg; `etjanst_url(kommun_kod)` finns kvar för bakåtkompatibilitet men `upload.etjanst_lank()` är nu kanonisk källa. |
| `startklart/mejl/upload.py` | **Session 93g:** gemensam källa för uppladdningstabellen i mejl och guide. `upload_rader(kommun_kod, arendetyp, dokument, arcname_map, rokkanal_typ=None)` → `([{etikett, filer, lage, ej_verifierad, logiska_nycklar, saknade_handlingar}], ej_ver_page)` ur `data/byggr/{kod}.json`. Guiden (`kundguide._bilagor_steg` → `upload_rader`), mejltext och mejl-HTML (`byggare._bilagor_rader` → `upload_rader`) anropar denna och ingen annan. Filtrerar `lage=ej_tillamplig`, `belagg_typ=internt`, `valfri+tom`. Filnamn kommer från `arcname_map` (basename → arcname i zip) som byggs av routes.eldstad.`_plan_zip_entries`. Marksektionsritning (0160, belagg_typ=internt) visas aldrig för kunden. `etjanst_lank(kommun_kod)` returnerar e-tjänstens direkta adress ur `_meta.login_url`, fallback kommunens informationssida ur `kommunkrav.bilagor.kalla.url`. **Session 97b:** `saknade_handlingar(..., rokkanal_typ)` räknas per handling, inte per falt. `_injicera_saknade` loopar `('fasad', 'dop_skorsten')`, kollar `_handling_niva(nyckel, rokkanal_typ)` mot kommunens `fasad_rokkanal_typer` / `dop_skorsten.niva`, och lägger till en saknas-dict `{text, saknas, niva, etikett, nyckel}` i första fält vars `logiska_nycklar` innehåller handlingens nyckel OCH som redan har filer. 'kravs' visas i Observera (`<etikett> saknas` + fasad_text), mejlet (`<etikett>: saknas, kontakta din montör`) och guiden (dict med `saknas=True`). 'valfri' visas endast i Observera (`Valfritt: <etikett> saknas`). Byggr-filer laddas eager vid modul-import till `_BYGGR_CACHE` (undviker brutna läsningar i tester som patchar `builtins.open`). |
| `startklart/mejl/urval.py` | `bygg_mejlurval(zip_path)` → `[(arcname, bytes), ...]`; `bygg_mejlurval_meta(zip_path)` → `[{arcname, bytes}, ...]` — läser zip-filens medlemmar direkt; `_skala_bild` kvar för test\_mejl\_g4.py |
| `startklart/mejl/byggare.py` | `bygg_mejl` / `bygg_kopia` — EmailMessage med text/plain + text/html; Reply-To; `_sanera_firma` (inga CR/LF/`<>`); URL via `upload.etjanst_lank()`, navigeringssteg via `innehall.steg_lista`; `_bilagor_rader(kommun_kod, dokument, arcname_map)` delegeras till `upload.upload_rader` — mejlets rader står i samma ordning som guidens tabell. handlingspaket.pdf → "Samlat handlingspaket, laddas inte upp"; kundguide.pdf → "steg-för-steg-guiden, laddas inte upp". |
| `startklart/mejl/utskick.py` | `skicka_mejl(token, kund_msg, kopia_msg)` — dispatcher: väljer REST (default) eller SMTP baserat på `MEJL_TRANSPORT`. `skicka_mejl_smtp` — SMTP\_SSL `smtp.mx.cloudflare.net:465`, login `('api_token', token)`, retry vid 421/451, `MejlFel` exkluderar token; reservtransport (port 465 blockeras av Hetzner). |
| `startklart/mejl/rest.py` | `skicka_mejl_rest(account_id, token, kund_msg, kopia_msg)` — primärtransport; POST till `https://api.cloudflare.com/client/v4/accounts/{CF_ACCOUNT_ID}/email/sending/send`; base64-bilagor; retry 429/5xx; permanent\_bounces → MejlFel(550); certifi SSL-kontext (macOS); message\_id ur CF-svar; returnerar `{kund_message_id, kopia_message_id, kund_svar_250, kopia_svar_250}`. |
| `startklart/mejl/validering.py` | `validera_namn` → `(ok, fel)`; `validera_epost` → `(ok, fel, varning)` med typo-varningar (gmial→gmail etc.) |
| `startklart/mejl/storlek.py` | `mata_mejl(msg)`, `bygg_lank_token()` → `(token, sha256)`, `maska_epost(epost)` |
| `startklart/mejl/logg.py` | `skapa_rad` / `uppdatera_rad` / `rakna_per_arende` / `rakna_per_dygn` i `mejl_utskick`-tabellen |
| `startklart/routes/mejl.py` | `GET /api/mejl/status`, `POST /api/mejl/forhandsvisa`, `POST /api/mejl/skicka`, `GET /h/{token}` (410 vid utgången länk) |
| `migrations/004_mejl_utskick.sql` | Tabell `mejl_utskick`: run_id, kund_epost_maskad, leveranssatt, bytes_total, status, message_id, lank_token_sha256, lank_utgar |
| `scripts/rensa_mejl.py` | Rensar utgångna länkposter (dry-run default, `--apply --bekrafta N`) |

**Env-variabler:** `CF_EMAIL_TOKEN` (Cloudflare Email API-token), `CF_ACCOUNT_ID` (default `6d3d51c2e8e6a5c250dbe77c159a23a8`), `MEJL_TRANSPORT` (rest/smtp, default rest), `MEJL_AKTIV` (0/1, default 0), `MEJL_FRAN` (avsändaradress), `MEJL_MAX_BYTES` (filgräns, default 4 800 000), `MEJL_LANK_DAGAR` (länklivslängd, default 30), `MEJL_MAX_PER_ARENDE` (max utskick per run_id, default 3), `MEJL_MAX_PER_DYGN` (global dagsgräns, default 100), `VILLKOR_VERSION` (datum för aktuella villkor, default `2026-10-04`).

**Spärrar i `/api/mejl/skicka`:** `MEJL_AKTIV=False` → 503; `bekraftat=False` → 400; fel `villkor_version` → 400; ogiltig epost/namn → 400; per-arende ≥ `MEJL_MAX_PER_ARENDE` → 429; per-dygn ≥ `MEJL_MAX_PER_DYGN` → 429; DB otillgänglig → 503.

**`text_plain` i svaren (session 112):** `POST /api/mejl/forhandsvisa` och `POST /api/mejl/skicka` returnerar `text_plain` — exakt den `text/plain`-del som `bygg_mejl` bygger for utskicket. Routen anvander hjalparen `_bygg_text_plain(req, krav, ...)` som anropar `bygg_mejl` med dokument + arcname_map ur run_dir och plockar ut text/plain med `msg.get_body(preferencelist=('plain',)).get_content()`. Ingen egen sammansattning gors i routen, och texten loggas eller lagras aldrig. `scripts/e2e_prod.py` sparar `mejl_fulltext.txt` ur `forhandsvis['text_plain']`, `mejl_skickad_text.txt` ur `skicka['text_plain']`, och skriver `MEJLTEXT_LIKA: ja/nej` efter utskick.

**Deploy-krav:** kör `migrations/004_mejl_utskick.sql` på VPS. Hemligheter i `/opt/startklart-secrets/mejl.env` (laddas av docker-compose.override.yml): `CF_EMAIL_TOKEN`, `CF_ACCOUNT_ID` (default `6d3d51c2e8e6a5c250dbe77c159a23a8`), `MEJL_AKTIV` (0/1). `MEJL_TRANSPORT=rest` är standard och behöver ej sättas explicit. **Deployt och aktivt sedan session 90 (2026-10-05).**

## Fasadritning: namngivning (session 100)

Flera uppladdade fasadritningar (bild eller PDF) namnges `fasadritning_1`, `fasadritning_2`, `fasadritning_3` ur samma funktion i `startklart/routes/eldstad.py` och `generators/situationsplan.py`. Ingen s\u00e4rskillnad g\u00f6rs mellan bild- och PDF-uppladning. Vid en enda fil anv\u00e4nds `fasadritning` (utan suffix). Zip-filen inneh\u00e5ller `3_Fasadritning_1.pdf`, `3_Fasadritning_2.pdf` osv.

## Knapp 'Skickat' efter utskick (session 100)

I `static/js/eldstad.js` s\u00e4tts `#eld-btn-mejl` till `disabled=true` med texten `Skickat` efter lyckat svar fr\u00e5n `/api/mejl/skicka`. L\u00e4nken `#eld-mejl-igen` (text `Skicka igen`) visas d\u00e5. Klick p\u00e5 l\u00e4nken (`eldMejlIgen`) \u00e5terst\u00e4ller knappen till texten `Skicka underlaget till kunden` och g\u00f6r den aktiv igen. F\u00e4lt-\u00e4ndringar i `#eld-kund-namn`, `#eld-kund-epost` eller `#eld-mejl-msg` triggar `_eldMejlFaltAndrat` som \u00e5teraktiverar knappen om `_eldMejlSkickat=true`. Visuell kontroll i session 101 via `scripts/e2e_101_webb.py` med Playwright route-mock f\u00f6r `/api/mejl/skicka`.

## Uppladdningsvalidering (`startklart/rules/uppladdning.py`)

`validera_uppladdning(raw, handling_namn, tillatna) -> ext` — gemensam funktion för alla fyra filfält i eldstadsrutten (dop_eldstad, dop_skorsten, fasadritning, konstruktionshandling). Kallas INNAN disk skrivs. Krav: ≥1000 bytes, PDF börjar med `%PDF` + öppnas med pypdf + ≥1 sida + ej krypterad; PNG börjar med magisk header + Pillow verify; JPEG börjar med `\xff\xd8\xff` + Pillow verify. Bild tillåts enbart för fasadritning; övriga kräver PDF. Vid fel: `UppladdningFel` med svenskt meddelande som nämner handlingen (t.ex. "Fasadritning: filen är inte en giltig PDF- eller bildfil. Välj en annan fil."). Returnerar extension (`.pdf`/`.png`/`.jpg`) baserat på innehåll — inte filnamn. Routen fångar `UppladdningFel` och höjer `HTTPException(400)`; när validera_uppladdning kastar har inget skrivits till disk och ingen ny mapp finns under `output/`. Testbas i `tests/_pdf_hjalp.py` (`GILTIG_PDF`, `GILTIG_PNG`, `GILTIG_JPEG`) används i `test_uppladdning.py` + alla eldstad-TestClient-tester som tidigare använde en 13-byte-fake-PDF.

## Observera-ordning (`startklart/rules/observera.py`)

`sortera_observera(rader) -> rader` — stabil sortering i tre buckets:
1. Krävda handlingar — rader med `saknas` som INTE börjar med `Valfritt:`
2. Valfri-rader — börjar med `Valfritt:`
3. Övriga varningar — flygbildsfel, filstorlek m.fl.

Routen anropar funktionen precis innan svaret byggs. Testat per kommun × rökkanaltyp (5 × 3 = 15 kombinationer) via verklig `upload_rader` + `saknade_handlingar`. Fixar session 97b-regressionen där `Valfritt: Prestandadeklaration skorsten saknas` låg före krävd Fasadritning i 0160/0162/0188.

## pilotklart zip-kontroll

`scripts/pilotklart.py:valider_zip` kontrollerar nu varje zip-medlem: ≥1000 bytes, giltig PDF (via `validera_uppladdning`). Jämför också `zip_count` i svar mot faktiskt antal medlemmar. Fel per medlem: `zip-medlem <namn> ar <N> bytes (<1000)`; `zip_count=<X> men ZIP har <Y> medlemmar`.

## Genererade handlingar

Situationsplan (PNG), planritning (PNG), 4 fasadritningar (PNG), sektionsritning (PNG), kontrollplan (PDF), teknisk beskrivning (PDF), fullmakt (PDF). För rivning: rivningsplan (PDF), kontrollplan_rivning (PDF), situationsplan med rivningsmarkering, fasad_foto_* (valfri uppladdning PDF/PNG/JPG; saknas → warning + extra\_notes). För eldstad: situationsplan.pdf (skalenlig, `_choose_scale_paper_situ`), planritning_inomhus.pdf (1:100, `_choose_paper_planritning`), planritning_inomhus.png (befintlig), kontrollplan_eldstad.pdf, fasad_*.png/pdf (uppladdning; krävs vid utanpåliggande och invändig rökkanal; befintlig → inget krav), prestandadeklaration_eldstad.pdf (obligatorisk uppladdning), prestandadeklaration_skorsten.pdf (valfri uppladdning); `etjanst_underlag.pdf` returneras separat (ej i handlingspaket). För solceller: takplansritning (PNG), situationsplan (PNG).

## Handlingspaket (merge)

`startklart/merge.py` innehåller `merge_handlingspaket(proj_dir, files, fastighet='', arendetyp='', legal_type='') -> str`.

Skapar `handlingspaket.pdf` i `proj_dir`:
- Sida 1: försättsblad med StartKlart-rubrik, fastighet, ärendetyp, datum, numrerad TOC med prickade ledare
- Övriga sidor: varje fil i `files`-listan (PNG → A4-sida via reportlab, PDF → inkl. med pypdf)

Filamn→visningsnamn-mappning finns i `_DISPLAY_NAMES`-dict; fallback = filnamn utan ext, `_`→mellanslag, capitalize.

Routes lägger till `'handlingspaket'`-nyckel i svaret med relativ sökväg.

## Namngivning av output-mappar

`startklart/paths.py` innehåller `proj_slug(trakt, block, enhet)` — normaliserar trakt till lowercase ASCII (NFKD + encode-ignore) och returnerar `trakt_block_enhet`. `run_dir(prefix, trakt, block, enhet, run_id=None)` genererar `prefix + proj_slug + '_' + uuid[:8]` — unik mapp per körning; alla 4 routes använder `run_dir`. Original Unicode behålls för visning i PDF/UI.

Routes prefixar: attefall (inget prefix), eldstad → `eldstad_`, solceller → `solceller_`, rivning → `rivning_`. Rivning: alla 3 endpoints delar `session_id` (genereras av JS, skickas i JSON-body / FormData) → samma `proj_dir` per wizard-körning.

## Mejl + guide — texter session 117

**Guiden (`startklart/generators/kundguide.py`):**
- Steg 1: `Enklast på en dator, eftersom filerna ska laddas upp. Logga in med BankID.`
- Sökanderollsteget placeras efter `Ladda upp handlingar` — `fulla_steg` + `_bygg_steg` använder `startklart.mejl.innehall.sokanderoll_steg(kommun_kod)` som returneras separat från `steg_lista`. Datan i `startklart/data/byggr/{kod}.json` visar att `privatorforetag` (sökanderoll) kommer efter `attachments_page` i alla fem kommuner.
- Åtgärdsstegets `t.ex.` är borta; alternativets exakta namn ur `data/byggr` skrivs ut (`Eldstad` för Täby/Norrtälje/Österåker, `Eldstad, installation eller väsentlig ändring` för Vallentuna, `Eldstad, installation eller ändring` för Danderyd).
- Noter prependeras universellt av `_bygg_noter(arendetyp, kommunens_noter)`: `Installationen får inte börja...` + (vid anmälan) `Kommunen ska ge besked inom fyra veckor...` + (om inget `slutbesked` i kommunens noter) `Elda inte förrän du har fått slutbesked.`
- Tidslinjen: `Anmälan inlämnad`, `Startbesked`, `Montören installerar`, `Sotaren besiktar`, `Slutbesked`.

**Mejlet (`startklart/mejl/byggare.py`):** avsnittet `SÅ HÄR GÖR DU` + numrerade steg är borttaget ur både text/plain och HTML. Mellan hälsningsstycket och e-tjanstlänken står nu en rad: `Öppna kundguide.pdf först och följ stegen där.`. Bilagerader (`BILAGOR`), `BRA ATT VETA` (kommunens egna noter), `FRÅGOR?`, avsändarraden och integritetslänken är oförändrade.

## Uppladdning i Observera-rutan och spärr före utskick (session 120)

**Observera-rader med upload-knapp (`static/js/eldstad.js`):**
`/api/generate/eldstad` returnerar `saknade: [{nyckel, etikett, niva, text}]` för de handlingar montören kan ladda upp på resultatsidan: `fasad` och `dop_skorsten` (ur `saknade_handlingar()`) samt `konstruktionshandling` (när krävd men saknas, lagt till i routen vid samma plats som varningsraden skapas). Texten är exakt den sträng som också står i `warnings`. JS renderar Observera via `_eldRenderObservera(genRes)`; för varje rad vars text matchar en saknad läggs en knapp `Ladda upp <etikett>` + en dold file-input. Fasadritning har `multiple`-flaggan och accepterar flera filer; övriga tar en PDF. Vid filval bygger `_eldByggGenFd` om FormData från DOM (ingenting fylls i igen) och lägger till den nya filen; `_eldLaddaUppIObservera` POSTar till `/api/generate/eldstad`; sida 4 ritas om med `_eldRenderStep4(res.d)` vid 200, och vid 400 skrivs serverns feltext under raden utan att något annat ändras. Raden försvinner då ur Observera, och filen står bland handlingarna, i mejlets bilagor och i guidens tabell.

**saknas_kravs och bekraftat_saknas (`startklart/routes/mejl.py`):**
- `POST /api/mejl/forhandsvisa` lämnar ut `saknas_kravs: [etikett]` — exakt etiketterna för de `niva=kravs`-handlingar som saknas (ur `saknade_handlingar()`, filtrerat på kravs). Valfria ingår inte.
- `POST /api/mejl/skicka` tar emot `bekraftat_saknas: bool` (default `False`) och svarar 400 med `En handling som kommunen kräver saknas. Bekräfta att du vill skicka ändå.` när `saknas_kravs` inte är tom och `bekraftat_saknas` inte är `True`. Kontrollen görs före räknarna och före utskicket, så ingen rad läggs in i `mejl_utskick` för ett avvisat försök. Om `_hittа_run_dir` inte hittar run_dir vid den tidiga kontrollen hoppas spärren över och 404 fås senare — det bevarar beteendet när DB-räknarna felas (503) utan att en falsk 404 slår till först.
- Saknas ingen krävd handling har `bekraftat_saknas` ingen betydelse.
- Rutan `Bekräfta utskick` (`#eld-mejl-bekr-info`) visar en amber-ruta med raderna `<etikett> saknas. Kommunen kräver den, och kunden kan inte lämna in en komplett anmälan utan den.` följt av en kryssruta `Skicka ändå. Jag ordnar det som saknas med kunden.` Skicka-knappen är disabled tills kryssrutan är ikryssad; `_eldSaknasToggle()` styr `#eld-btn-bekr-skicka.disabled`.

Tester: `tests/test_sparr_saknad_m2m3.py` (6 route-tester) och `tests/test_frontend_m2_m3.py` (4 Playwright-tester).

## Guidens stegordning och åtgärdens namn (session 118)

**Stegens ordning speglar e-tjänstens sidor** (de ligger som egna poster i `startklart/data/byggr/{kod}.json` under nyckeln `steg`, eller `intro_steg` för 0188). För 0115/0117/0162 bygger `startklart/mejl/innehall.py:steg_lista` sin lista i samma ordning som datan:

- `frivilligtLov` → ett eget steg med sidans rubrik ur datan och texten `Välj alternativet Lov- eller anmälningspliktig åtgärd. Klicka Nästa.` (session 154 — radiotexten är kartlagd ordagrant för 0117 och 0162).
- `fastighet`/`Fastighet` → `Sök fastighet` med kommunens egen text. Där datan har sidan `propertyinfo` (0115, 0117, 0188) läggs en kortmening sist i steget som beskriver vad Information om fastigheten kräver (session 154 — texter ur kartläggningarna 2026-10-15: för 0115 kontrollera adress + peka ut byggnad på kartan; för 0117 kryssa adressen och klicka på huset i kartan eller kryssa `Jag har inte möjlighet att ange punkt i kartan`; för 0188 kryssa fastighetens adress).
- `choosetypeofaction` → `Välj åtgärd`.

0160 och 0188 har egna hårdkodade listor och ändras inte här. `tests/test_kundguide_k2.py` läser `data/byggr/{kod}.json` direkt och verifierar för alla fem kommuner att guidens steg står i datans inbördes ordning (frivilligtLov, fastighet, åtgärd, uppgifter, bilagor, sökanderoll) och att varje `frivilligtLov`-sida i datan har ett eget steg i guiden. Session 154 AVVIKELSE: `test_propertyinfo_mening_i_0115_och_0117` faller eftersom meningen numera står utan `markerat med *`-formuleringen — testet orört enligt spec; chatten beslutar.

**Åtgärdens namn** kommer ur `data/byggr/{kod}.json` via `_eldstad_text(kommun_kod)` — en enda källa. Det fält som används är `eldstad_text` på åtgärdssteget (`choosetypeofaction`). I dag: 0115 `Eldstad`, 0117 `Eldstad`, 0160 `Eldstad` (saknas i json, faller tillbaka på `Eldstad`), 0162 `Eldstad, installation eller ändring`, 0188 `Eldstad` (saknas i json, faller tillbaka). Guiden skriver `Välj <b>%s</b> i listan. Klicka Nästa.` oberoende av kommun. Tidigare `Eldstad, installation eller väsentlig ändring` för 0115 kom in i session 93e utan källa; `0115.json` har `eldstad_text='Eldstad'`, så den texten är rättad.

## Fasadritningens krav ur en funktion (session 126)

`startklart/rules/fasad.py:fasadritning_niva(kommun_kod, rokkanal_typ, arendetyp)` är enda stället som avgör om kommunen kräver fasadritning. Funktionen läser kommunens `bilagor.falt` i `data/byggr/<kod>.json` (eller `_BILAGOR_*_ELDSTAD` i `rules/kommunkrav.py`): har fältet `fasad` i `logiska_nycklar`/`roll` och `lage=kravs/valfri` så returneras det, oavsett rökkanal. Finns inget sådant fält faller funktionen tillbaka på `fasad_rokkanal_typer`. `startklart/mejl/upload.py:_handling_niva` och `startklart/routes/eldstad.py` (fasad-zip-blocket) delegeras till funktionen. `/api/actions/kommunkrav/{kod}` returnerar också `fasadritning_niva_per_rokkanal` (dict rokkanal→'kravs'/null); `static/js/eldstad.js` läser dict:en först och visar/döljer fasadfältet i steg 2 utifrån den. Tester: `tests/test_fasad_niva.py` (5).

## Danderyd — situationsplan i zip och guide (session 126–129)

`startklart/routes/eldstad.py:_plan_zip_entries` reserverar inte längre dokumentpaths för fält med `lage=ej_tillamplig` i `used_paths`; dokumenten tas i stället med av fallback-loopen i samma funktion. `startklart/mejl/upload.py:upload_rader` inkluderar `ej_tillamplig`-fält som har filer, så mejlets bilagor-rader motsvarar fortfarande zip-filens medlemmar. Konkret för 0162: situationsplanen tas med i zip:en som `4_Situationsplan.pdf` och i mejlets bilagor-tabell, trots att `0162.json:54-61` har `situationsplan.lage=ej_tillamplig`. **Session 128** tar bort `_EJ_TILLAMPLIG_ETIKETT`-mappningen och exporterar `startklart/mejl/upload.py:ej_tillamplig_text(etikett, kommun_kod)` som bygger texten `'<Etikett> finns i zip-filen men behöver inte laddas upp. <Kommunnamn>s e-tjänst har inget fält för den.'`. **Session 129**: `generators/kundguide.py:_ladda_upp_tabell` returnerar nu `(tabell, notis)`; fält med `lage=ej_tillamplig` som har filer utelämnas ur tabellens rader och deras `ej_tillamplig_text` samlas i `notis`-listan. `_bygg_steg` lägger till ett `Observera`-steg efter `Ladda upp handlingar` för varje notis-text. `generate_kundguide` räknar `antal_etjanst` från `upload_rader`-rader där `lage != 'ej_tillamplig'` och använder den till pillret `'N filer att ladda upp'`. 0162 befintlig: tabellen har 4 rader (Planritning, Fasadritning, Kontrollplan, Broschyr) och ett `Observera`-steg med situationsplan-texten. Mejlet (`mejl/byggare.py:_bilagor_rader`) och `upload_rader` är oförändrade.

## Guidens texter under KUNDFLODE=1 (session 129)

`generators/kundguide.py:generate_kundguide(kundflode=True, montor_firma=…)` räknar `firma_ren = (montor_firma or 'firman').strip() or 'firman'` och byter texter som annars innehåller `mont\u00f6r`/`mejlet` till `du`/`firman`-varianter:

- `_ladda_upp_tabell(bilagor, kundflode=True, firma=…)`: tabellens högra rubrik blir `'Fil i zip-filen'` (annars `'Fil fr\u00e5n mejlet'`). För rader med `'fasad'` i `logiska_nycklar` byts saknas-raden till `'Saknas \u2014 du beh\u00f6ver ta fram en fasadritning. Fr\u00e5ga <firma> om du beh\u00f6ver hj\u00e4lp.'` oavsett om saknas-raden kom från `_injicera_saknade` (`'Fasadritning saknas \u2014 kontakta din mont\u00f6r'`) eller från en tom lage=kravs-fält. Rader med `'kontakta din mont\u00f6r'` i andra fält (t.ex. `\u00d6vrigt`/`Prestandadeklaration`/`Kontrollplan`) ändras inte.
- `_bygg_noter(arendetyp, kommun_noter, firma=firma_ren)`: byter `_NOT_STARTBESKED` till `'Installationen f\u00e5r inte b\u00f6rja f\u00f6rr\u00e4n kommunen har gett startbesked. Skicka startbeskedet vidare till <firma>.'` när `firma` har värde.
- Tidslinjen `d['tidslinje']` byts från `[..., 'Mont\u00f6ren installerar', ...]` till `[..., '<firma> installerar', ...]`.
- `d['texter']`-override (sedan session 128): `'fatt': 'Det h\u00e4r finns i zip-filen du laddade ner'`, `'fragor': 'Fr\u00e5gor? Kontakta <firma>'`.

Montörsflödet (KUNDFLODE=0) är oförändrat. Tester: `tests/test_w3_montortexter.py` (8) + `tests/test_w4_danderyd_notis.py` (4).
