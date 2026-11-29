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

**Deploy-krav:** kör `migrations/004_mejl_utskick.sql` på VPS. Hemligheter i `/opt/startklart-secrets/mejl.env` (laddas av docker-compose.override.yml): `CF_EMAIL_TOKEN`, `CF_ACCOUNT_ID` (default `6d3d51c2e8e6a5c250dbe77c159a23a8`), `MEJL_AKTIV` (0/1). `MEJL_TRANSPORT=rest` är standard och behöver ej sättas explicit. **Deployt och aktivt sedan session 90 (2026-10-05).**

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
