# Session 649 - Kartlaggning Skydd C2 (las-bart)

## BBQ - inventering

### Filstorlekar

```
    1094 /Users/max/StartKlart/static/js/admin_dop.js
       1 /Users/max/StartKlart/static/js/api.js
     126 /Users/max/StartKlart/static/js/attefall.js
      81 /Users/max/StartKlart/static/js/byggval.js
    4618 /Users/max/StartKlart/static/js/eldstad.js
     333 /Users/max/StartKlart/static/js/kommuner.js
     370 /Users/max/StartKlart/static/js/map.js
      72 /Users/max/StartKlart/static/js/pilot.js
      96 /Users/max/StartKlart/static/js/pilotkoder.js
     604 /Users/max/StartKlart/static/js/rivning.js
     508 /Users/max/StartKlart/static/js/solceller.js
     290 /Users/max/StartKlart/static/js/ui.js
     173 /Users/max/StartKlart/static/js/wizard.js
    8366 total
```

Bytes: admin_dop 48011, api 27, attefall 6938, byggval 4150, eldstad 184184,
kommuner 11307, map 14313, pilot 2868, pilotkoder 4357, rivning 24201,
solceller 18623, ui 14148, wizard 8248.

### Regellogik - nyckelord: regellogik

**eldstad.js (184184 bytes, 4618 rader) - storst och tyngst**

Fetch mot servern (regelrelevanta rutter understrukna):
```
11:  fetch(API + '/api/mejl/status')
61:  fetch(API + '/api/actions/kommunkrav/' + encodeURIComponent(kod))
280:  fetch(API + '/fastighet/search', ...)
1273: fetch(API + '/api/eldstad/forvarm', ...)
2369: fetch(API + '/api/generate/eldstad', ...)
2602: fetch(API + '/api/actions/resolve', ...)       <-- juridisk klassning
3134: fetch(API + '/api/eldstad/fasad_forhandsvisning', ...)  <-- NVI/BFS
3261: fetch(API + '/api/generate/eldstad', ...)
3987: fetch(API + '/api/produkter/eldstad/varumarken')
4035: fetch(API + '/api/produkter/eldstad/modeller?varumarke=...')
4259: fetch(API + '/api/produkter/skorsten/varumarken')
4290: fetch(API + '/api/produkter/skorsten/modeller?varumarke=...')
4581: fetch('/api/regler/skorstenshojd_nvi3000')
```

(a) Dubblering (klient och server) - att ta bort pa klienten:

| fil:rad | symbol | vad | serverkalla |
|---|---|---|---|
| eldstad.js:7 | `ELD_TUNG_ELDSTAD_KG = 400` | Vikttrosket for tung eldstad (-> konstruktionshandling) | `startklart/rules/produktdata.py:3` `TUNG_ELDSTAD_KG = 400.0`; exponeras redan i `/api/produkter/eldstad/varumarken` (routes/produkter.py:136 `'tung_eldstad_kg': TUNG_ELDSTAD_KG`) |
| eldstad.js:438-461 | `eldUpdateKonstruktionshandling()` | Avgor om "Konstruktionshandling tillkommer" ska visas (vikt>400 eller utanpaliggande) | Server klassar det slutliga via `/api/actions/resolve` och `startklart/rules/produktdata.py:tung_eldstad_for()` + fasad-regler |
| eldstad.js:385-436 | `eldUpdateRokkanal()` | Visa/dolj fasadupload och skiss, visa fasadhint-text | Server: `startklart/rules/fasad.py:fasadritning_niva_per_rokkanal()`; klienten laser redan `ELD_KOMMUNKRAV.fasadritning_niva_per_rokkanal` och `.fasad_text` (urval.py VITLISTA). Beslutet bor flyttas helt till en route som returnerar "vad ska visas" - inte "vad kommunen begar + rokkanaltyp". |
| eldstad.js:2767, 2954, 3017 | BFS-text | BFS 2024:7 4 kap. 16 § + texter om minst hojd over tak, fall, tillverkarens anvisningar | Varde `_eldFasadNvi` kommer fran `/api/eldstad/fasad_forhandsvisning` (routes/eldstad.py:1644). JS satter ihop BFS-strangen sjalvt. Server bor leverera klar text. |
| eldstad.js:2788 | Mynning-under-nock-text (NVI 3000, Premodul) | Tillverkarnamn + anvisning | Beslutet (`topp < nock`) tas av JS pa server-data. Bor flyttas till ett falt `monterings_anvisning_text` i NVI-svaret. |

(b) Bara klient (inget synligt pa servern) - verkliga regeldroppar:

| fil:rad | symbol | vad | motpart pa server |
|---|---|---|---|
| eldstad.js:549 | `ELD_AMATT_MAX_M = 6.0` | A-mattets ovre grans (skorstenens dragningslangd) | Finns inte som konstant i startklart/, grep gav 0 traffar. Ar ratt UI-grans men namnet avslojar att det ar en regel. |
| eldstad.js:838-841 | `ELD_INNERV_AVST_DEFAULT_M=0.50`, `_MIN_M=0.05`, `_MAX_M=0.95`, `_STEG_M=0.05` | Steg/grans for avstand till innervagg | UI-steg, men valet styr vilka "sidor kanda" krav JS staller (av4 i funktion `_eldAllaSidorKanda` m.fl.). Server har inte samma grans. |
| eldstad.js:2745 (`eld-befintlig-hojd-m`) | 0.3-5.0 m | Validering av befintlig skorsten over tak | Server validerar i `/api/eldstad/fasad_forhandsvisning`. Dubblerat. |
| eldstad.js:2825 | `_eldFasadJust = { ...skorstenbredd: false }` + `_eldSkorstenYtterMatt` | Valjer "tillverkarens uppgift" vs "standardmatt" for skorstenbredd | Produktdata-beslut tas i klienten. |

(c) Geometri/ritning (ej regel) - huvuddelen av eldstad.js:
- Canvas-init, zonberakning, polygon, snapp (rad ca 540-2300, `eldInitCanvas`, `_eldPolygon*`, `eldSnap*`, `eldDraw*`, `_eldRitaEldstad*`, `_eldRitaZoner`, `_eldRitaInnervaggar*`, `_eldRitaPil*`)
- Fasad-forhandsvisning kurva (rad 3052-3191 `eldFasadForhandsvisaDebounce`, `eldFasadForhandsvisa`) - rendering, utom BFS-texten ovan.

(d) UI:
- Wizard-stegen (`eldByggInit/Valj`, `eldRum*`, `eldVaning*`, `eldSearch`, `eldSteg1*`, `eldStep3*`, `eldFasadSteg*`) - DOM-manipulering.

**rivning.js (24201 bytes, 604 rader)**

```
149: _rvHamtaKlass -> POST /api/rivning/klassificera
222: POST /api/actions/resolve
355: POST /api/generate/situationsplan_rivning | kontrollplan_rivning | rivningsplan | materialinventering
511: POST /api/generate/rivning_zip
```

(a) Dubblering: ingen; klassningen (lovfri/anmalan/bygglov) gors server-side via `/api/rivning/klassificera` (routes/rivning.py:50). JS visar bara svaret (facit 638/638b).

(b) Bara klient: `RV_MAT_KATEGORIER` (rad 406-417: asbest, PCB, bly, kvicksilver, koldmedier, impregnerat tra, tjarpapp, elektronik, oljetank, ovrigt) - referensdata fran MB, inte regel. `rvMaterialValidera()` (rad 491-505) - formular-validering (Ja/Nej/Vet ej), inte regel.

(c)/(d): Resten UI och list-rendering.

**attefall.js (6938 bytes, 126 rader)**

```
22: POST /fastighet/search
57: POST /generate -> validation.errors, validation.warnings
```

(a) Dubblering: ingen; allt validerat pa servern (`startklart/rules/attefall.py`). JS visar `errors`/`warnings`.

(b)-(d) UI och resultvisning.

**solceller.js (18623 bytes, 508 rader)**

```
371: POST /fastighet/search
454: POST /api/generate/solceller
461: POST /api/actions/resolve
```

(a) Dubblering: ingen regellogik; (c) panelgeometri (snap-rutnat, panel 1.0x1.68 m) - ritning, inte regel.

**map.js, kommuner.js, wizard.js, byggval.js, admin_dop.js, pilot.js, pilotkoder.js, ui.js, api.js**

- Ingen regellogik som kund kan kopiera. kommuner.js innehaller lista med 291 kommuner + `PILOTKOMMUNER` (11 koder). map.js: kart-rendering. wizard.js: stegnavigation. admin_dop.js: admin-verktyg (DB-fonster). byggval.js: byggnadsval. pilot*.js: pilotkodshantering. ui.js/api.js: UI-glue.

### Konstanter som avslojar kunskap

```
eldstad.js:7   ELD_TUNG_ELDSTAD_KG = 400
eldstad.js:549 ELD_AMATT_MAX_M = 6.0
eldstad.js:551 ELD_INRE_LINJE_M = 0.3
eldstad.js:552 ELD_W_M = 0.6, ELD_D_M = 0.5
eldstad.js:553 ELD_GRANS_M = 1.0
eldstad.js:838-841 ELD_INNERV_AVST_DEFAULT_M=0.50 _MIN_M=0.05 _MAX_M=0.95 _STEG_M=0.05
eldstad.js:2745 (0.3..5.0) befintlig_skorsten_hojd_over_tak-validering
eldstad.js:2767,2954,3017  BFS 2024:7 4 kap. 16 § + fall + tillverkarens anvisningar
eldstad.js:2788  NVI 3000, Premodul (tillverkarnamn + mynning-over-nock)
kommuner.js:297 PILOTKOMMUNER (11 koder) - sparrad genom server dar det maste, men listan ar synlig
```

Server-sidans vitlista for kommunkrav (`startklart/skydd/urval.py`) exponerar bara `fasadritning_niva_per_rokkanal`, `fasad_rokkanal_typer`, `fasad_text` till klienten. Ingen regel-tabell lackts ut dar.

Status: OK

## BBR - plan

Nyckelord: plan.

Metod: samma som 638 (facit ur oforandrad klientlogik + servermodul + route + facit-test).

### Foreslagen uppdelning i sessioner

**C2a - Tung eldstad + konstruktionshandling (minst)**
- Filer: `static/js/eldstad.js:7, 438-461`; ny eller utokad endpoint pa servern (troligen tillagg i `/api/actions/resolve` som redan avgor saken).
- Facit: alla kombinationer av (vikt_kg in {0, 200, 400, 401, 600}, rokkanal in {befintlig, invandig, utanpaliggande}) - 15 rader.
- Risk: lag. Kundynligt resultat ska vara exakt samma text som idag.
- Kunden ser: inget.
- Pilotkod: nej (resolve ar redan live).
- Uppskattad storlek: ~40 rader tagna ur eldstad.js, ~20 rader ny Python.

**C2b - Fasad-niva per rokkanal + fasadhint**
- Filer: `eldstad.js:385-436`. Klienten laser redan server-nycklar, men valet och texterna ("Kommunen begar: ..."/"Har du ingen ritning: ...") bakas ihop i JS.
- Facit: for varje kommun i pilot (11 st) och varje rokkanal (3 st) -> 33 svar "visa-upload" / "visa-skiss" / "visa-bada" + hint-text. Bygg facit mot nuvarande klient.
- Risk: medel (paverkar fasadhuvudet, synlig text).
- Kunden ser: oforandrat.
- Pilotkod: nej (kommunkrav ar redan live).
- Uppskattad storlek: ~60 rader JS borttaget, ~50 rader Python + test.

**C2c - BFS 2024:7-text + NVI3000-mynning-text ur server-meta**
- Filer: `eldstad.js:2767, 2788, 2954, 2993-3023`. BFS-strangen och NVI/Premodul-texten limmas idag ihop i JS pa serverdata.
- Facit: for varje unikt `_eldFasadNvi` (fall, hojd, topp, nock, uppfyllt, motivering) -> en klartext. Bygg testmatris fran scenarior i `tests/test_fasad_*`.
- Risk: medel (kundsynlig text, maste matcha ord for ord mot facit).
- Kunden ser: oforandrat.
- Pilotkod: nej.
- Uppskattad storlek: ~80 rader JS, ~60 rader Python + test.

**C2d - A-matt-grans + innervagg-steg + befintlig-hojd-validering**
- Filer: `eldstad.js:549, 838-841, 2745`.
- Facit: inputvarden -> "accepterad / fel-meddelande".
- Risk: lag (ren validering).
- Kunden ser: oforandrat (fel-text kan bytas mot server-svar).
- Pilotkod: nej.
- Uppskattad storlek: ~30 rader JS, ~40 rader Python + test.

**C2e - Produktbredd-rubriktext (skorstenbredd: "tillverkarens uppgift" vs "standardmatt")**
- Filer: `eldstad.js:2993-3023` + `_eldSkorstenYtterMatt`.
- Facit: (har ytter-matt?, justerat?) -> text.
- Risk: lag.
- Uppskattad storlek: ~15 rader JS, ~15 rader Python.

### Minifiering

Idag:
- `Dockerfile`: `python:3.12-slim`, kopierar hela repot in i `/app`, kor uvicorn. Ingen minifiering.
- Statiska filer servas av FastAPI `StaticFiles` (ingen `docker-compose.yml`).
- Tester som rakar paverkas: Playwright-tester laser filerna via URL, behover inte minifiering. `tests/test_docs_storlek.py` begransar CLAUDE.md. Ingen test laser JS-bytes direkt (grep `wc -c.*\.js` ger 0 traffar).

Alternativ:
1. **Byggsteg i Dockerfile**: `npm install -g esbuild` + `esbuild --minify static/js/*.js --outdir=/app/static/js_min` och byt sokvag till `js_min/` via FastAPI-routen. Fordel: ursprungsfilerna lasbara i repot. Nackdel: nytt system-paket i image + extra byggtid.
2. **Forminifierade filer i repot**: krafter alla andringar via `esbuild` manuellt. Fordel: ingen byggkedja. Nackdel: diff blir svarlasta; risk att nagon glomer kora efter en ad-hoc-andring.
3. **Esbuild via FastAPI StaticFiles middleware vid uppstart**: komplicerar containern, inte rekommenderat.

Rekommendation: Alternativ 1 (byggsteg i Dockerfile). Paverkar Dockerfile -> kraver Max godkannande. Cacheversion (`?v=NNN` i index.html) finns redan eller behover tillagg; kolla i `static/index.html` i samband med C2a. Kunden ser inget nytt. Testerna (Playwright, pytest) kor oforandrade. Minifiering kan goras FORE eller EFTER C2a-C2e - men mest varde EFTER, nar det regelrelevanta ar borta.

### Larm vid onormal anvandning

I dag skrivs `[spar]`-loggen (sok via `spar` i `startklart/`). Enklaste varianten utan att skriva ut IP/pilotkod i klartext:

- Daglig sammanstallning i deploy/natt-session (cron eller skill `schedule`): aggregerar antalet unika hashade pilotkoder/IP per timme och larmar nar en enskild (hash) overstiger X anrop/timme eller nar antalet unika hashar overstiger Y/dygn.
- Alternativ: en admin-only route `GET /api/admin/spar_sammanstallning?dygn=1` som returnerar sammanrakning (ingen rad-utlistning). Lackar aldrig IP/pilotkod i klartext.

Rekommendation: daglig sammanstallning i schemalagd session (cron skill), inga klartextvarden i larmet. Tar en halvsession nar C2 ar klar.

### Rangordning (mest skydd per insats)

1. **C2c** (BFS-text + NVI-text). Hog visibilitet: ord-for-ord kopierbart av testare. Medel insats.
2. **C2b** (fasad-niva per rokkanal + hint-text). Hog visibilitet: visar kommunkrav direkt. Medel insats.
3. **C2a** (tung eldstad / konstruktionshandling). Laga insats, direkt gevinst eftersom konstanten finns i produktdata.
4. **Minifiering** (Dockerfile). Efter C2a-C2c. Hojer troskeln for all resterande JS (inkl. UI-glue), men regel kan fortfarande lasas efter avminifiering. Mesta skyddet kommer fran att flytta regeln, inte fran att minifiera.
5. **C2d** (A-matt + validering). Laga insats, lag visibilitet.
6. **C2e** (skorstenbredd-rubrik). Lag, kosmetisk.
7. **Larm**. Efter grundflyten, som oavsett regel.

Status: OK

## BBS - avslut

Nyckelord: SAMLAT.

Rapport skriven till `output/kartlaggning_649/rapport.md` och `output/korningar/649/rapport.md`.

### Forslag

- Borja med C2a (laga risk, vagar utan pilotkod).
- Lag minifiering (Dockerfile-byggsteg) efter att C2a-C2c ar i produktion - inte fore, for att diffar ska vara lasta under rensningen.
- Larm-sammanstallningen kan goras parallellt med C2a eftersom den inte ror klientkod.
- Overvag att lagga till `tests/test_js_regellogik.py` som sparr: lista otillatna strangar ("BFS 2024:7", "NVI 3000", "Premodul", "TUNG_ELDSTAD_KG = 400") i `static/js/` efter C2c. Da regress-skyddar C2 automatiskt.
