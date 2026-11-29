# Utredning: Sök på adress i steg 1 (session 160)

> Syfte: utreda hur steg 1 i eldstadsflödet kan erbjuda ett val "Adress" vid sidan av "Fastighetsbeteckning" så att en fastighetsägare kan skriva sin adress istället för trakt/block/enhet. Ingen kod ändras i denna session. Beslutet om att införa ligger kvar hos Max.

Datum: 2026-10-16. Prio 3 från Max 2026-10-15.

## BH — baslinje och dagens fastighetssök

- HEAD lokalt vid utredning: `9636214`. `python3 scripts/baslinje.py --head 9636214` → `BASLINJE OK`.
- Dagens steg 1 i eldstadsflödet frågar fyra fält: `Kommun`, `Trakt`, `Block`, `Enhet` (`static/index.html:381-399`). Kommunlistan fylls från `KOMMUN_KOD` (`static/js/kommuner.js:299`).
- Söket drivs av `eldSearch()` i `static/js/eldstad.js:199-247`. Den gör `POST /fastighet/search` med `{kommun_kod, trakt, block, enhet}` (`static/js/eldstad.js:206-214`). Samma mönster finns för rivning, attefall och solceller.
- Routen är `startklart/routes/fastighet.py:40-110`. Den kallar `lm.download_fastighetsindelning(kommun_kod)` (`startklart/api/lantmateriet.py:114`) och sedan `lm.find_fastighet_by_beteckning(gpkg_path, trakt, block, enhet)` (`startklart/api/lantmateriet.py:123-148`), som läser lagret `registerenhetsomradesyta` ur GeoPackage-filen för kommunens fastighetsindelning. Matchningen är på kolumnerna `trakt`, `block`, `enhet` (sv tecken-matchning: exakt Unicode först, ASCII-fallback).
- Lantmäteritjänsten som används i dag: `Fastighetsindelning Nedladdning, vektor` (`https://dl1.lantmateriet.se/fastighet/fastighetsindelning_kn{kod}.zip`, `startklart/api/lantmateriet.py` via `_download_gpkg`). Enligt `docs/ref/lantmateriet.md:30-33` och `docs/ref/lantmateriet.md:44-59`. Datan innehåller trakt, block, enhet och geometri — ingen belägenhetsadress.
- Auth i koden: `TokenManager` i `startklart/api/__init__.py:19-50` använder nycklarna `LM_CLIENT_ID` och `LM_CLIENT_SECRET` (lästa i `startklart/config.py:6-7`) och scope `device_<sha256(host:pid)[:12]>` mot `POST https://apimanager.lantmateriet.se/oauth2/token` (`startklart/api/lantmateriet.py` via `.auth.TOKEN_URL`). Scopet begränsas av vad abonnemanget redan tillåter — bekräftat läsrätt mot STAC-vektor, STAC-bild, dl1 fastighetsindelning/byggnad/topografi50.
- Status: OK.

## BI — Lantmäteriets tjänster för belägenhetsadress → fastighetsbeteckning

Källor: Lantmäteriets avgiftsdokument v2.31 (2026-05-29) på `https://www.lantmateriet.se/globalassets/geodata/geodataprodukter/avgifter_och_leveransinformation_for_geodata.pdf` (hämtad i session 160, 781 kB, sidor 26-30 citerade), Geotorget-produktsidor, `docs/ref/lantmateriet.md:37-40` i repot. Produkterna är nyligen HVD-klassade (EU High Value Datasets), vilket förklarar 0 kr per transaktion. Pris och licenstyp står i avgiftsdokumentet; teknisk endpoint och scope står hos Geotorget (bakom login) och visas i söksvar.

| Tjänst | Finns i avtalet (StartKlart) ja/nej/okänt | Kostnad per anrop | Villkor | Källa |
|---|---|---|---|---|
| Belägenhetsadress Direkt (produkt 2) — Hämta adress med adress-id/registerenhet/koordinat | okänt — kräver juridisk ändamålsprövning enligt fastighetsregisterlagen (FRL 2000:224) och licensavtal; inte en del av det öppna geopaketet | 0 kr per transaktion (alla tre varianter) | FRL + GDPR: ändamålsprövning krävs. Transaktionsbaserad licens. Tomma svar debiteras ej. Endpoint: `https://api.lantmateriet.se/distribution/produkter/belagenhetsadress/v4.2`. | Avgiftsdokumentet s. 26 "BELÄGENHETSADRESS DIREKT" (hämtad 2026-10-16); `docs/ref/lantmateriet.md:40` ("FRL-skyddade API:er … kräver organisationsprenumeration"). |
| Belägenhetsadress Direkt — operation `GET /referens/fritext` | okänt | 0 kr (ingår i Belägenhetsadress Direkt-prislistan ovan; fritextvarianten är en Hitta-transaktion och Hitta-transaktioner är enligt dokumentet avgiftsfria förutom två undantag som inte berör adressuppslag) | Minst 3 tecken enligt dokumentation. Övriga villkor som ovan. | Avgiftsdokumentet s. 27 "Hitta-transaktioner … avgiftsfria" + söksvar som nämner `GET /referens/fritext`. |
| Referens Uppslag Adress (produkt 9) — Hitta belägenhetsadress med `kommun`, `adressområde`, `adressplats` | okänt | 0 kr per transaktion | FRL + GDPR: ändamålsprövning krävs. Endpoint enligt söksvar: `https://api.lantmateriet.se/distribution/produkter/uppslag/adress/v3`. | Avgiftsdokumentet s. 30 "REFERENS UPPSLAG ADRESS, Hitta belägenhetsadress, Filtrering med kommun, adressområde och adressplats 0 kr". |
| Registerbeteckning Direkt (produkt 11) — Hämta registerbeteckning med koordinat/kriteriefilter/fastighetsnyckel | okänt — enligt `docs/ref/lantmateriet.md:40` är produkten FRL-skyddad och kräver organisationsprenumeration | 0 kr per transaktion (alla tre varianter) | FRL + GDPR: ändamålsprövning krävs. Endpoint enligt söksvar: `https://api.lantmateriet.se/distribution/produkter/registerbeteckning/v5`. Operation `GET /referens/fritext` finns också (minst 3 tecken). | Avgiftsdokumentet s. 30 "REGISTERBETECKNING DIREKT, Hämta registerbeteckning, Med koordinat (Punkt) 0 kr, Med kriteriefiltrering 0 kr, Med registerenhet (fastighetsnyckel) 0 kr". |
| Belägenhetsadress Nedladdning, vektor (per kommun GeoPackage) | okänt | 0 kr licensavgift. STAC-API-leverans. | Omfattas av juridisk prövning enligt fastighetsregisterlagen och dataskyddsförordningen. Särskilda användningsvillkor måste godkännas. | Avgiftsdokumentet s. 17 "Belägenhetsadress Nedladdning, vektor. Licensavgift: 0 kr. … Omfattas av juridisk prövning i enlighet med fastighetsregisterlagen och dataskyddsförordningen. Särskilda användningsvillkor måste godkännas." |
| Fastighet och Samfällighet Direkt — Hämta med `Registerbeteckning` eller `Område (Geometri)` | okänt | 0 kr för dessa två fält. Övriga fält (Basinformation 5,50 kr, Totalfråga 9,50 kr, m.fl.) är avgiftsbelagda. | FRL + GDPR: ändamålsprövning krävs. "Sökning med flera sökvärden kräver särskild prövning enligt 7 § Lag (2000:224) om fastighetsregister." | Avgiftsdokumentet s. 27-28. |

Sammanfattning:

- Alla relevanta tjänster är transaktionsavgiftsfria i prislistan (0 kr) sedan HVD-reformen 2026. Den rimliga kedjan är: `Referens Uppslag Adress` → `Belägenhetsadress Direkt` (hämta med adress-id → svaret innehåller referens till registerenhet) → `Registerbeteckning Direkt` (hämta med registerenhet-UUID → svaret innehåller trakt/block/enhet). Alternativt direkt via `Belägenhetsadress Direkt`-operationen `GET /referens/fritext` som enligt söksvar söker på fritext (minst 3 tecken) och returnerar referenser.
- Teknisk tillgång är inte bekräftad. `docs/ref/lantmateriet.md:40` listar Registerbeteckning Direkt, Belägenhetsadress Direkt och Byggnad Direkt som FRL-skyddade som kräver organisationsprenumeration. Avgiftsdokumentet säger 0 kr per anrop, men licensavtal med ändamålsprövning är fortfarande obligatoriskt enligt avgiftsdokumentet s. 27 ("Ändamålsprövning krävs för de flesta av tjänsterna" under Fastighetsinformation Direkt) och s. 17 för nedladdningsvarianten.
- Nyckel/scope i koden: `LM_CLIENT_ID`/`LM_CLIENT_SECRET` är samma oavsett produkt. Scope-namnet för de nya produkterna är inte känt i koden (okänt) och kan inte provas i denna session (regeln säger inga anrop mot Lantmäteriets API med nycklar). Scope står på respektive produktsida i Geotorget efter inloggning.
- Status: OK (utredning).

## BJ — förslag till flöde

Steg 1 i eldstadsflödet får två alternativ. Ingen förändring görs i denna session, men förslaget nedan är underlag för en kommande implementationssession.

**Val 1 — Fastighetsbeteckning (som idag).** Fyra fält: Kommun, Trakt, Block, Enhet. Beteende oförändrat.

**Val 2 — Adress.** Två fält:

- `Kommun` (samma dropdown som idag, obligatoriskt — begränsar sökningen till en kommun och till våra fem pilotkommuner).
- `Adress` (fritext, obligatoriskt, minst 3 tecken). Autocomplete under fältet. Minsta 3 tecken enligt API-dokumentationen. Debounce 300 ms.

Flöde på serversidan (ny route `/api/fastighet/sok_adress`):

1. Backend tar emot `{kommun_kod, adress_text}`.
2. Anropar `Referens Uppslag Adress` (eller `Belägenhetsadress Direkt /referens/fritext`) med fritext + `kommun_kod` som filter. Får tillbaka 0..N adressreferenser (UUID).
3. För varje adressreferens hämtas detaljerad adress via `Belägenhetsadress Direkt`. Svaret innehåller en referens till registerenhet (UUID).
4. För varje registerenhet-UUID hämtas trakt/block/enhet via `Registerbeteckning Direkt`.
5. Resultatet aggregeras och deduperas. Backend fortsätter sedan med samma pipeline som idag (hämtar fastighetsgeometri ur det lokala GeoPackage, byggnader m.m. via `startklart/routes/fastighet.py:40-105`).

Autocomplete i frontend: `GET /api/fastighet/forslag_adress?kommun_kod=XXXX&q=...` som returnerar högst 10 förslag med `{adress_text, adress_id}`. Vid val skickas `adress_id` till den fulla sök-routen för att slippa dubbla uppslag.

Vad som visas efter träff:

- **Exakt en fastighet:** Samma vy som idag — summary-rad "GILLBERGA 1:12 — Vallentuna", karta, byggnader, m.m. Går vidare till steg 2.
- **Flera fastigheter på samma adress (vanligt för flerbostadshus eller radhus):** En lista under sökfältet med radioval `BETECKNING — adress — area`. Användaren väljer en. Sidan går vidare när valet gjorts. Lista byggs i backend och returneras i söksvaret.
- **Ingen träff:** Felmeddelande "Adressen hittades inte i vald kommun. Prova fastighetsbeteckning istället." + knappen "Byt till Fastighetsbeteckning".

Dolda och delade fält:

- Vid val Adress sätts samma `trakt`/`block`/`enhet` som "Fastighetsbeteckning"-fliken (dold men ifylld i DOM) så att övriga delar av wizarden (`static/js/eldstad.js:231-237`, `static/js/eldstad.js:685-688`, m.fl.) inte behöver ändras. `eldFetchKommunkrav`, `eldUpdateTilluft`, `eldKundflodeApplyFalt` fungerar som idag.

Påverkan på befintliga tester och körningar:

- Alla Playwright-tester som fyller i `#eld-trakt`/`#eld-block`/`#eld-enhet` (`tests/test_frontend_eldstad_behavior.py:562`, `tests/test_frontend_klick.py`, `tests/test_fasad_forhandsvisning.py`, `tests/test_e2e_prod_kommun.py`) måste först välja "Fastighetsbeteckning"-fliken. Alternativt lämnas den fliken som default så att inga tester behöver ändras.
- `scripts/e2e_prod.py` fortsätter att välja "Fastighetsbeteckning"-fliken och fyller trakt/block/enhet som idag. Nya `scripts/e2e_prod_adress.py` eller en flagga `--adress` kan läggas till i en separat session när backend finns.
- `config/testfastigheter.csv` behöver kompletteras med adress för fyra kommuner (bara `0162` har adress idag; `0160`, `0188`, `0117`, `0115` har tom kolumn). Max måste godkänna varje ny rad.
- KUNDFLODE=0 (montörsflödet): fliken "Adress" är ett rent frontend-tillägg. Montören väljer själv om hen vill söka på beteckning eller adress. Ingen regel i KUNDFLODE=0 bryts.
- KUNDFLODE=1 (kundflödet): kunden känner i regel sin adress men inte sin fastighetsbeteckning. Adress-fliken bör vara **default** när KUNDFLODE=1 så att kunden kan skriva adress direkt. Styrs via samma `KUNDFLODE`-flagga som idag.

Juridisk förutsättning (måste klaras ut innan implementation):

- StartKlart måste ha godkänd ändamålsprövning hos Lantmäteriet för `Belägenhetsadress Direkt`, `Referens Uppslag Adress` och `Registerbeteckning Direkt`, samt skrivet licensavtal. Prövningen tittar bl.a. på hur personuppgifterna (adress + fastighetsägare) används och om de visas för slutkund. Visning för kunden själv är rimligen OK (kunden söker sin egen adress), men beslutet ligger hos Lantmäteriet. Max måste kontakta Lantmäteriets kundcenter och begära ändamålsprövning.
- Alternativ nedladdningsväg: `Belägenhetsadress Nedladdning, vektor` (per kommun, GeoPackage) kräver också juridisk prövning enligt fastighetsregisterlagen. Fördel: samma mönster som dagens fastighetsindelning (dl1-nedladdning + lokal indexering, offline-sök). Nackdel: 5 kommuner × ~ett pakets storlek data som måste uppdateras.

Storlek (S/M/L) och uppdelning i sessioner (högst 6 beteckningar per session):

- **Session N — backend sök_adress (M).** Ny route `/api/fastighet/sok_adress` och `/api/fastighet/forslag_adress`. Mockade tester mot API-svar (Lantmäteriets svarsstrukturer i test-fixtures). Verifiering mot `api-ver.lantmateriet.se` först (ingen produktion). Dokumentation i `docs/ref/lantmateriet.md`.
- **Session N+1 — frontend adressflik (M).** Ny flik i steg 1 i `static/index.html`, autocomplete, lista med flera fastigheter. Playwright-tester för de tre fallen (exakt en, flera, ingen).
- **Session N+2 — kundflödesspårighet och e2e (S).** `KUNDFLODE=1` sätter adress-fliken som default. `scripts/e2e_prod.py --adress` som alternativ ingång. Komplettering av `config/testfastigheter.csv` med adresser för de fyra kommuner som saknar.

Total: 3 sessioner, cirka 12-15 beteckningar. Juridiskt steg (ändamålsprövning) och scope-provning sker mellan session N-1 och N.

Status: OK (förslag, inget prövat skarpt).

## BK — dokument och avslut

- Denna fil (`docs/ref/sok_adress_utredning.md`) skrivs i session 160.
- `STATUS.md` uppdateras med session 160 överst och session 157 flyttas till `docs/status_arkiv.md`.
- `CLAUDE.md` under Referensfiler får en hänvisning till denna utredning.
- Commits: `docs(session160): utredning sok pa adress` + `docs: uppdatera CLAUDE.md och STATUS.md`, push.
- `python3 scripts/spegla_docs.py`, `bash scripts/server.sh status` (ska vara stoppad).
- `python3 scripts/granska.py --session 160 --bas 9636214`.
- Status: OK när allt ovan är gjort.
