# Rapport session 630 - Steg 1 kopieringsskydd: kartlaggning (LAS-BARA)

Specfil: output/spec/630_kartlaggning_skydd_steg1.md (2315 bytes, bekraftat `wc -c`).
Ingen kod, data eller git andrades. HELA SVITEN KORS INTE.

Nyckelord: AXN: routes. AXO: fil:rad. AXP: SAMLAT.

---

## AXN - vad lamnas ut i dag

### AXN.1 Routes (metod, URL, fil:rad, pilotkod, innehall)

Pilotsparr i startklart/server.py:77-91. Gate: om `PILOTSPARR=1` och path startar med `/api/`, kravs cookie `sk_pilot`. Oppet: `/health`, allt under `/api/pilot/`, och **allt som inte startar med `/api/`**. Flera routers har INGEN `/api/`-prefix, vilket gor deras endpoints oskyddade.

Routers (startklart/routes/*):

| Fil | router-prefix | fil:rad |
|-----|---------------|---------|
| actions.py | `/api/actions` | actions.py:10 |
| admin.py | `/admin` (kraver X-Admin-Token header) | admin.py:32 |
| attefall.py | **inget prefix** | attefall.py:22 |
| core.py | inget prefix | core.py:7 |
| eldstad.py | `/api` | eldstad.py:41 |
| fastighet.py | **inget prefix** | fastighet.py:14 |
| mejl.py | inget prefix (endpoints har explicit `/api/mejl/...` eller `/h/...`) | mejl.py:31 |
| pilotkod.py | inget prefix | pilotkod.py:15 |
| produkter.py | `/api/produkter` | produkter.py:20 |
| rivning.py | `/api/generate` | rivning.py:38 |
| slutbesked.py | inget prefix (endpoints har explicit `/api/...`) | slutbesked.py:16 |
| solceller.py | `/api/generate` | solceller.py:15 |

Resulterande endpoints:

```
METOD  PATH                                 FIL:RAD              PILOTKOD  INNEHALL
GET    /                                    core.py:34           Nej       index.html
GET    /villkor                             core.py:41           Nej       HTML-sida
GET    /integritet                          core.py:46           Nej       HTML-sida
GET    /health                              core.py:51           Nej       DB/migrationer/auth/storage
GET    /api/regler/{regel_id}               core.py:10           Ja        regeltext: id, titel, kalla, parametrar, fall
GET    /api/actions                         actions.py:31        Ja        lista action_id, label, category, legal_type
POST   /api/actions/resolve                 actions.py:40        Ja        juridisk-typ-upplosning
GET    /api/actions/kommunkrav/{kod}        actions.py:59        Ja        bilagor.falt[], regler[], fasadritning_niva_per_rokkanal, officiellt_namn
POST   /fastighet/search                    fastighet.py:44      Nej       koordinater, byggnader, ortofoto
GET    /ortofoto                            fastighet.py:132     Nej       flygbild
POST   /validate                            attefall.py:72       Nej       attefall-validering
POST   /generate                            attefall.py:78       Nej       attefall-handlingar
POST   /submit/prepare                      attefall.py:179      Nej       fullmakt-PDF
POST   /api/generate/eldstad                eldstad.py:539       Ja        zip + kundguide + ritningar
POST   /api/eldstad/forvarm                 eldstad.py:1575      Ja        202, async-forvarm
POST   /api/eldstad/fasad_forhandsvisning   eldstad.py:1590      Ja        fasad-forhandsvisning (PNG/data)
POST   /api/generate/slutbesked             slutbesked.py:47     Ja        slutbesked-zip
POST   /api/generate/rivning_zip            rivning.py:74        Ja        rivnings-zip
POST   /api/generate/rivningsplan           rivning.py:131       Ja        rivningsplan-PDF
POST   /api/generate/materialinventering    rivning.py:154       Ja        materialinventering-PDF
POST   /api/generate/kontrollplan_rivning   rivning.py:177       Ja        kontrollplan-PDF
POST   /api/generate/situationsplan_rivning rivning.py:196       Ja        situationsplan-PDF (async)
POST   /api/generate/solceller              solceller.py:38      Ja        solcellshandlingar
GET    /api/produkter/eldstad/varumarken    produkter.py:127     Ja        varumarken + tung_eldstad_kg-grans
GET    /api/produkter/eldstad/modeller     produkter.py:139     Ja        modeller med avstand_bak/sida_brannbart_cm
GET    /api/produkter/skorsten/varumarken   produkter.py:162     Ja        skorsten-varumarken
GET    /api/produkter/skorsten/modeller    produkter.py:173     Ja        skorsten-modeller
GET    /api/mejl/status                     mejl.py:47           Ja        status
POST   /api/mejl/forhandsvisa               mejl.py:84           Ja        forhandsvisning
POST   /api/mejl/skicka                     mejl.py:168          Ja        skickar handlingar
POST   /api/mejl/kund/skicka                mejl.py:377          Ja        kundflode-mejl
GET    /h/kund/{token}                      mejl.py:493          Nej       nedladdningssida (token-baserad)
GET    /h/{token}                           mejl.py:535          Nej       nedladdningssida (token-baserad)
POST   /api/pilot/kod                       pilotkod.py:56       Nej       pilotkod-login (10/15min rate limit)
GET    /api/pilot/status                    pilotkod.py:100      Nej       status
POST   /api/pilot/logga_ut                  pilotkod.py:107      Nej       radera cookies
GET    /api/pilot/koder                     pilotkod.py:120      Nej       lista koder (kraver admin-cookie)
POST   /api/pilot/koder                     pilotkod.py:138      Nej       lagg till kod (kraver admin-cookie)
POST   /api/pilot/koder/{kod_id}/aktiv      pilotkod.py:158      Nej       toggla aktiv (kraver admin-cookie)
GET    /pilotkoder                          pilotkod.py:168      Nej       admin-HTML
*      /admin/*                             admin.py:32+         Nej*      kraver X-Admin-Token header, server.py:108-123
```

Status: OK (pilotkolumn kontrollerad mot server.py:77-91 + router-prefix).

**/api/actions/kommunkrav/{kod}** (actions.py:59-68): Returnerar hela profilen for kommunen - `bilagor.falt[]` (id, etikett, dokument, skalor, lage, pbl_id m.m.), `bilagor.kalla.{url,datum,beskrivning}`, `regler[]`, `fasadritning_niva_per_rokkanal`, `officiellt_namn`. Ingen paginering, ingen throttling. En slinga over alla 290 kommunkoder (+ `_grund`) laddar hela regelverket.

Status: OK.

### AXN.2 static/ serveras helt oppet

Mount: startklart/server.py:94 (`/static`) och server.py:125 (`/` html=True). Ingen pilotsparr (gate traffas bara for `/api/`).

```
static/index.html         91863 B
static/admin_dop.html      5679 B
static/pilotkoder.html     3148 B
static/integritet.html     1859 B
static/villkor.html        2379 B
static/js/eldstad.js     184976 B
static/js/admin_dop.js    48011 B
static/js/rivning.js      25890 B
static/js/solceller.js    18623 B
static/js/map.js          14325 B
static/js/ui.js           14148 B
static/js/kommuner.js     11307 B  (alla 290 kommuner + PILOTKOMMUNER-listan)
static/js/wizard.js        8248 B
static/js/attefall.js      6938 B
static/js/byggval.js       4150 B
static/js/pilotkoder.js    4357 B
static/js/pilot.js         2868 B
static/js/api.js             27 B
```

**Regellogik i eldstad.js (client-side):**
- `eldstad.js:410` `eldUpdateRokkanal()` - laddar `ELD_KOMMUNKRAV.fasadritning_niva_per_rokkanal` och triggar UI-grenar.
- `eldstad.js:1346` `_eldAvrunda5()` - avrundning till 5 cm vid avstandsregel.
- `eldstad.js:1350` `_eldValjYcm()` - val av y-avstand mot brannbart ur produktdata.
- `eldstad.js:1410` `eldNearestWall()` - narmaste-vagg-berakning for avstandsvalidering.
- `eldstad.js:2686` `eldFasadStegAktivt()` - avgor om fasadsteget visas (kommunregel).
- `eldstad.js:2789` + `eldstad.js:2976` - strangen `'BFS 2024:7 4 kap. 16 \u00a7'` hardkodad.
- `index.html:903` - alt-text med `'BFS 2024:7 4 kap. 16 \u00a7, tillverkarnas anvisningar'`.
- `index.html:1331` - `'PBL 6 kap 5 \u00a7'` for solceller-anmalan.

**Regellogik i rivning.js:**
- `rivning.js:136-158` `_rvRakna()` - avgor fri/anm/lov ur `inom`, `area`, `lovfri`, `kulturhist`. Trosklar (t.ex. `area > 50.0` pa rad 151) ligger pa klient.

**solceller.js** och **attefall.js:** UI-logik; attefall.js:87-100 `kbShowResults()` tolkar serverns `errors/warnings`. Ingen tung regellogik pa klient.

**Produktregistret:** serveras bara via `/api/produkter/*` (produkter.py:127-173, pilotkodskyddat). Ingen produkt-JSON ligger i static/.

**Kommunlistor:** `static/js/kommuner.js:1-292` innehaller alla 290 kommuner, `KOMMUN_KOD`-mappen (rad 294-295) och `PILOTKOMMUNER`-arrayen (rad 297) - helt offentligt.

Status: OK.

### AXN.3 Rate limit och pilotkod-identifiering

**Enda rate limit utanfor pilotkod-inloggningen:** mejl-skicka har globalt tak (mejl/logg.py:45-50 `rakna_per_arende`, mejl/logg.py:53-58 `rakna_per_dygn`), inte per pilotkod. Default `MEJL_MAX_PER_ARENDE=3`, `MEJL_MAX_PER_DYGN=100` (startklart/config/__init__.py:115-116). Pilotkod-login har IP-rate 10/15 min i pilotkod.py:35-39 (HTTP 429 pa pilotkod.py:60).

**Ingen rate limit, ingen cap per pilotkod per dygn, ingen cap per IP** pa `/api/actions/kommunkrav/{kod}`, `/api/produkter/*`, `/api/generate/*`, `/api/eldstad/*`, `/fastighet/*`, `/validate`, `/generate` (attefall), `/submit/prepare`.

**Pilotkod-cookie:**
- Cookie-namn: `sk_pilot` (pilotkod.py:19).
- Livstid: 90 dagar (pilotkod.py:21 `_MAX_AGE = 60*60*24*90`).
- Validering: pilotkod.py:90-97 `cookie_giltig()` + pilotkod_store.py:133-148 `cookie_giltig()`. Token hashas med SHA-256 (pilotkod_store.py:72-73 `token_sha` prefix `'tok:'`), slas upp i tabell `pilotkod_cookie` -> `pilotkod`.
- Spar till specifik pilotkod: tabell `pilotkod_cookie.pilotkod_id` (pilotkod_store.py:144-147) kan kopplas - **anvands inte i produktionslogg**.

**IP laggs bara i pilotkod-login** (pilotkod.py:28-32 `_klient_ip`, cf-connecting-ip -> request.client.host). Ingen annan route laser request.client eller cf-headrar.

**CORS:** server.py:56-68. Default `['https://startklart.ai', 'https://www.startklart.ai']`. `CORS_ORIGINS`-env overridar. `allow_methods=['*']`, `allow_headers=['*']`. **Ingen wildcard '\*' i allow_origins**.

Status: OK.

### AXN.4 Loggning per generate och nginx IP-headers

Loggning i eldstadsflodet (eldstad.py):
- `eldstad.py:673-674` _log.info nar produkt ersatts av basta DoP.
- `eldstad.py:684` _log.info nar produktvarden hamtats ur registret.
- `eldstad.py:723, 821` _log.error vid lagringsfel (DoP).
- `eldstad.py:726, 824` _log.warning vid saknad DoP.
- `eldstad.py:1003-1005` _log.info vid koordinatklampning.

**Loggas inte:** IP, pilotkod, kommun_kod, request-id, filstorlek, antal bilagor.

mejl.py loggar maskerad e-post, filnamn och message_id (efter utskick), men loggar inte IP eller pilotkod.

**Klientens IP:** laggs bara i pilotkod.py:28-32 via `cf-connecting-ip`. Ingen annan route laser IP.

**nginx-konfig i repot:** fanns ej vid detta sok (ingen nginx*.conf eller docker-compose.yml i repo-roten enligt agentens genomsokning). Skriv darfor: `nginx-konfig ej i repot`.

Status: OK (loggkartlaggning gjord, nginx-konfig inte funnen i repot).

### AXN.5 Kod-id i PDF-metadata och osynlig text

Bibliotek: ReportLab (de flesta PDF-generatorer) och matplotlib (situationsplan, planritning_inomhus - Picture-baserade).

Generatorer som kors i eldstadsflodet (via eldstad.py imports rad 16-37):
- `generators/kundguide.py` + `generators/kundguide_layout.py:530` `rita_kundguide` - ReportLab canvas. Satter idag `c.setTitle(...)` och `c.setAuthor('StartKlart')` pa rad 530-539.
- `generators/kontrollplan_eldstad.py:36` `generate_kontrollplan_eldstad` - ReportLab canvas. Ingen `setTitle`/`setAuthor` idag.
- `generators/situationsplan.py:338` `generate_situationsplan_pdf` - matplotlib `savefig(format='pdf')`. Metadata via `matplotlib.backends.backend_pdf.PdfPages(..., metadata={...})` eller `savefig(metadata={...})`.
- `generators/planritning_inomhus.py:1409` `generate_planritning_inomhus_pdf` - matplotlib. Samma vag som ovan.
- `generators/etjanst_underlag.py` - ReportLab-baserad.

**Vad behovs:**
- ReportLab-canvas: `c.setTitle`, `c.setAuthor`, `c.setSubject`, `c.setKeywords`, `c.setProducer`, `c.setCreator` innan `c.save()`. Osynlig text: `c.setFillColorRGB(1,1,1)` + `c.setFont(name, 1)` + `c.drawString(x, y, kod_id)` innan `c.save()` (valfri plats pa sista sidan).
- matplotlib-baserad: anvand `PdfPages` med `metadata={'Title': ..., 'Author': 'StartKlart', 'Keywords': kod_id}`. Osynlig text: `ax.text(x, y, kod_id, color='white', fontsize=1)` fore `savefig`.

Fil:rad per generator:
- kundguide_layout.py:530-539 (metadata finns, osynlig text saknas - kan laggas fore rad 538 `c.save()`).
- kontrollplan_eldstad.py:36-72 (metadata saknas - kan laggas pa rad 36-37 efter canvas-skapande; osynlig text fore rad 71 `L.rita_sidfot()`/`c.save()`).
- situationsplan.py:338-376 (metadata och osynlig text saknas - laggs via matplotlib-savefig/PdfPages).
- planritning_inomhus.py:1409+ (dito).
- etjanst_underlag.py (ReportLab-canvas - samma monster som kontrollplan).

Status: OK.

---

## AXO - forslag

Tabell med atgarder. S/M/L anger ca storlek pa andring. Risk = risk for att befintliga tester faller. Deploy = kraver omstart/ny bild i produktion.

| # | atgard | fil:rad | storlek | risk for tester | kraver deploy |
|---|--------|---------|---------|-----------------|---------------|
| a | /api/actions/kommunkrav/{kod}: returnera bara de falt formularet behover for vald kommun; kraver pilotkod | actions.py:59-68 | M | medel (resultatsida + eldstad.js+ riv/sol kan lasa borttagna falt) | ja |
| b | Logg per generate: `sha256(ip+salt)[:10]`, `sha256(pilotkod+salt)[:10]`, kommun, tid; salt ur env | eldstad.py:539 (start av /api/generate/eldstad), mejl.py:168 (/api/mejl/skicka), rivning.py:74, solceller.py:38, slutbesked.py:47 - lagg hjalpfunktion i ny `startklart/log/kodid.py` | S per route + S for hjalp | lag (bara log.info) | ja |
| c | Tak per pilotkod/dygn: antal generate + antal distinkta kommuner, 429 over tak; siffror som konstanter i startklart/config | ny modul `startklart/limiter/pilotkod_tak.py`; hookas in i eldstad.py:539, mejl.py:168, rivning.py:74, solceller.py:38, slutbesked.py:47 | M | medel (nya 429-svar kan paverka Playwright-flade) | ja |
| d | Kod-id i PDF-metadata + osynlig text (sha256(pilotkod+tid)[:16]) | kundguide_layout.py:530-539; kontrollplan_eldstad.py:36-72; situationsplan.py:338-376; planritning_inomhus.py:1409+; etjanst_underlag.py | M (5 generatorer) | lag (PDF-byte-jamforelser kan falla - kolla ev. tester som jamfor PDF-hash) | ja |
| e | Flytta regellogik fran eldstad.js till servern i delsteg: (e1) rivning.js:136-158 `_rvRakna()` -> ny `/api/rivning/klassificera`; (e2) eldstad.js:1346-1410 avstands-/avrundningslogik -> `/api/eldstad/avstand`; (e3) eldstad.js:410, 2686 fasadsteg-regel -> inbakad i `kommunkrav`-svaret + ny `/api/eldstad/fasadsteg` (server-side) | eldstad.js (flera), rivning.js:136-158, ny route eldstad.py, ny route rivning.py | L (3 delsteg) | hog (UI-flode och Playwright) | ja |
| f | CORS till startklart.ai endast (ingen '\*') - redan OK | server.py:56-68 | 0 | - | - |
| g | Minifiera JS innan deploy (vite/esbuild steg) eller server-side per-request obfuskering | docker-compose/CI-steg (utanfor repot) | M | lag | ja |

**Foreslagen ordning for implementering (tre sessioner):**

Session A (snabbt, lagt risk):
- (f) bekrafta CORS-lage.
- (b) logg per generate - hjalpfunktion + inhook i fyra routes.
- (d) kod-id i PDF (metadata + osynlig text) - fem generatorer.
- Testlista A: `tests/test_eldstad*.py`, `tests/test_mejl*.py`, `tests/test_pdf*.py` (om finns), granska PDF-byte-jamforelser.

Session B (medel):
- (a) begransa `/api/actions/kommunkrav/{kod}`-svaret.
- (c) tak per pilotkod/dygn med 429.
- Testlista B: tester som laser `fasadritning_niva_per_rokkanal`, Playwright-flodena som gar genom kommunkrav.

Session C (storst):
- (e1) `_rvRakna` till servern.
- (e2) avstandslogik till servern.
- (e3) fasadsteg till servern.
- (g) minifiering/obfuskering av JS.
- Testlista C: `tests/test_rivning*.py`, `tests/test_eldstad_avstand*.py`, Playwright-sviten for eldstad + rivning.

Status: OK.

---

## AXP - avslut

Inga andringar i kod, data eller git gjordes under sessionen. HELA SVITEN KORS INTE. Rapport skriven till output/korningar/630/rapport.md enligt CLAUDE.md. VPS ej kontrollerad.

Status: OK.

---

## Forslag

- Forsta steget bor vara (b) + (d) + (f) i en enda session eftersom (b) ger spar i loggen for att mata effekten av (c) och (e) senare. (d) kan deployas tillsammans, det ger omedelbar sparbarhet i lackta PDF:er innan storre serverandringar gors.
- Innan (e) startas: lagga till regressionstester som laser ut fasad_niva, avstand och rivningsklassificering via webb-endpoints, sa serverversionen kan verifieras mot nuvarande klient-svar.
- (a) och (c) bor paras: smalnar man svaret till `kommunkrav/{kod}` och samtidigt lagger tak, blir det tydligare 429-trigger om nagon slingrar.

---

## HEAD lokalt / origin / gren

```
HEAD main (lokalt): 34fc6faa8f122932230e8f6f745c60167271d127
origin/main:        34fc6faa8f122932230e8f6f745c60167271d127
git branch --show-current: main
```

VPS ej kontrollerad (las-bara session, inga anrop mot servern).

SAMLAT
