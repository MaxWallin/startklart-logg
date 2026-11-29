# Session 405 — Kartläggning: kontrollplan, skorstenshöjd, regelregister

Status: läsning. Ingen kodändring, ingen deploy. HEAD vid start = `26993fd46c25f7ef43b1e01569fdfa94073fb792` (origin/main). `python3 scripts/baslinje.py` → `BASLINJE OK`.

Facit lästa ur `inbox/regler/`:
- `kontrollplan_eldstad_akersberga.md` — Åkersberga Vedspisars kontrollplan, foto `kontrollplan_akersberga_foto_2026-11-05.jpg`.
- `skorstenshojd_nvi3000.md` — NVI 3000, foto `nvi3000_skorstenshojd_foto_2026-11-05.jpg`.

---

## LA — Kontrollplanen

### Generator
`startklart/generators/kontrollplan_eldstad.py` (208 rader). Två radlistor + ett villkorat tillägg:

- `_POINTS_ALLTID` (rad 8–69): 10 rader. Fält per rad: (text, kontrollmetod, kontrollant, kontroll_mot).
- `_POINTS_UTANPALIGGANDE` (rad 71–84): 2 extra rader, bara vid `rokkanal_typ == 'utanpaliggande'`.
- Tillägg på rad 139–145: om `antal_vaningar == 2 and eldstad_vaning == 'overvaning'` läggs en 11:e rad in — `'Rökkanalens genomföring i bjälklag' / 'Visuellt' / 'E' / 'BBR 5:4251'`.
- Villkor i `eldstad.py:859`: `rokkanal_typ=rokkanal_typ or 'invandig'`. Alltså utlöses `_POINTS_UTANPALIGGANDE` bara när montören väljer utanpåliggande skorsten.

Rader per `rokkanal_typ` idag:
- `invandig` eller `befintlig`: 10 rader (+1 om övervåning).
- `utanpaliggande`: 12 rader (+1 om övervåning).

### Kontrollant-koder
`'BH' = Byggherre, 'E' = Entreprenör, 'S' = Sakkunnig`. Legend ritas på rad 125 i generatorn.

### Layout
- Kolumner: `_COLS = [20, 73, 101, 121, 161, 176] mm` (rad 92). Sex kolumner: *Kontrollpunkt | Kontrollmetod | Kont. | Kontroll mot (BBR) | Sign. | Datum*.
- Datum-/Sign-rutor: ritas som `c.rect(...)` (rad 157–158) — tomma fält, inget ifyllt.
- Signeringsdel: bara om `signaturrader=True` (rad 169–204). Rubrik `'Slutbesked — underskrifter'` + tre block (Byggherre, Entreprenör, Sakkunnig (S)). Detta avsnitt används **bara** av `generate_slutbesked`-flödet (`routes/slutbesked.py:107`), inte av eldstadsflödet (`routes/eldstad.py:855` skickar ingen `signaturrader`-flagga → default `False`).
- Fot-notis: *'Obs: Sotarbesiktning (skorstensfejarmästare) krävs innan eldstaden tas i bruk och innan slutbesked.'* (rad 164–166).
- Fotnot om PBL: `'Enligt PBL 10 kap. 6–8 §§'` på rad 116.

### Anrop
- `startklart/routes/eldstad.py:855–861`: huvudanrop i eldstadsflödet. Fil heter `kontrollplan_eldstad.pdf`.
- `startklart/routes/slutbesked.py:107–112`: slutbeskedsflödet, skriver `kontrollplan_eldstad_ifylld.pdf` med `signaturrader=True`.
- `startklart/merge.py:25`: `'kontrollplan_eldstad.pdf': 'Kontrollplan eldstad'` — label i merge/handlingspaket.
- `startklart/mejl/upload.py:21`: `'Ovrigt'`-listan + `'Kontrollplan'`-listan rymmer nyckeln `kontrollplan`.
- `startklart/mejl/upload.py:35`: `'kontrollplan': 'Kontrollplan'` — kundens guide/mejl-etikett.
- `startklart/rules/bilagor.py:11`: `'kontrollplan': ['kontrollplan_eldstad.pdf', 'kontrollplan.pdf', 'kontrollplan_rivning.pdf']` — logisk nyckel → filnamnsmönster.
- `startklart/routes/eldstad.py:1170`: skippar `'kontrollplan_eldstad.pdf'`/`'kontrollplan.pdf'` i vissa bilaga-steg.
- `static/js/eldstad.js:2507`: `{name: 'Kontrollplan', sub: 'Förslag till kontrollplan', stems: ['kontrollplan_eldstad', 'kontrollplan']}` — resultatsidans handlingslista.

### Kommuner som får den
Alla fem pilotkommuner (0160/0188/0162/0117/0115) via samma eldstadsflöde; det finns ingen per-kommun-switch för kontrollplanens innehåll. `data/byggr/<kod>.json` har bara `'kontrollplan'` som dokumenttyp (fält-/bilaga-mappning), inte innehållet.

### Tester som binder innehållet
Grep i `tests/` på kontrollplanstrings:
- `tests/test_eldstad_bristlista.py:302–336` — två unit-tester:
  - `test_kontrollplan_eldstad_utanpaliggande_har_takskydd` — kräver att PDF:en innehåller `'Takskyddsanordningar'` OCH `'Skorstenh'`.
  - `test_kontrollplan_eldstad_invandig_saknar_takskydd` — kräver att `'Takskyddsanordningar'` INTE förekommer för `invandig`.
- `tests/test_eldstad_bristlista.py:266–299` — två API-tester (`test_kontrollplan_far_rokkanal_typ`, `test_kontrollplan_invandig_rokkanal_typ`) som kontrollerar att `rokkanal_typ`-parametern propageras till `generate_kontrollplan_eldstad`.
- `tests/test_beteckning.py:84–91` — PDF:en ska innehålla `'Täby Lahäll 12:9'`.
- `tests/test_slutbesked.py:60, 112, 116, 120–135` — kräver filnamnet `kontrollplan_ifylld.pdf` + att det är giltig PDF (`%PDF`).

Grep på `'BBR'`, `'5:42'`, `'Kontroll mot'` i `tests/` ger **inga träffar** — ingen test bevakar BBR-strängarna, kolumnnamnen eller radtexterna i sig. Grep på `'kontrollplan'` + `'rader'`/`'kontrollpunkter'`/`'line_count'` ger **inga träffar** — inget test räknar rader.

### Övrig användning av `kontrollplan.py` (generatorns syskon)
- `startklart/generators/kontrollplan.py` har två funktioner: `generate_kontrollplan` (Komplementbyggnad, 10 rader, PBL 10 kap. 6-8 §§) och `generate_fullmakt`. Eldstadsflödet använder INTE `generate_kontrollplan`; bara `routes/attefall.py:129` anropar den. Ingen BBR/BFS-referens i den filen, bara PBL.

### Jämförelse rad för rad mot facit (Åkersberga Vedspisar, 7 kontrollpunkter)

| # | Nuvarande rad i `_POINTS_ALLTID` / `_POINTS_UTANPALIGGANDE` | Facit (Åkersberga) | Åtgärd |
|---|---|---|---|
| — | `'Eldstadens avstånd till brännbart material'` — Mätning / BH / BBR 5:4221, 5:4223 | Sammanslagen i facit punkt 2 (eldstad, rök- och avgaskanalers utformning och avstånd till brännbara byggnadsdelar) | Slå ihop; byt källa till BFS 2024:7 4 kap 8 & 9 §, 4 kap 19 & 20 §; byt kontrollant BH → Egenkontroll |
| — | `'Underlagets bärförmåga och brandmotstånd'` — Visuellt / BH / BBR 5:4222 | Facit punkt 1 (ordagrant samma rubrik) | Behåll rubriken; byt källa till BFS 2024:7 4 kap 3 & 13 §; metod `Okulär/Mätning`; kontrollant Egenkontroll |
| — | `'Eldstadsplan (obrännbart golv framför eldstad)'` — Visuellt / BH / BBR 5:4223 | Facit punkt 3 (Skydd mot brandspridning nedåt och antändning av golv, eldstadsplan) | Omformulera; källa BFS 2024:7 4 kap 10 §; metod `Okulär/Mätning`; kontrollant Egenkontroll |
| — | `'Rökkanalens avstånd till brännbara byggnadsdelar'` — Mätning / BH / BBR 5:4251 | Ingår i facit punkt 2 (se rad 1) | Slå ihop med rad 1 |
| — | `'Anslutning till rök- och avgaskanal'` — Visuellt / E / BBR 5:426 | Delvis punkt 2 i facit (rök- och avgaskanalers utformning) | Slå in i punkt 2 |
| — | `'Åtkomlighet för rensning och inspektion'` — Visuellt / BH / BBR 5:428 | Facit punkt 5 (Skorstenens rensning & inspektion) | Omformulera; källa BFS 2024:7 4 kap 21 §; kontrollant Egenkontroll |
| — | `'Tilluft till eldstaden'` — Visuellt / BH / BBR 5:422 | **Saknas i facit** (finns inte som egen punkt) | Ta bort som egen rad (eller flytta till e-tjänst-fältet för förbränningsluft) |
| — | `'Installation enl. tillverkarens anvisningar'` — Visuellt / E / BBR 2:51 | **Saknas i facit** | Ta bort |
| — | `'Täthetsprovning av rökkanal'` — Protokoll / E / BBR 5:425 | **Saknas som egen punkt** | Ta bort (ingår i besiktningen, facit punkt 7) |
| — | `'Besiktning av skorstensfejarmästare'` — Protokoll / S / BBR 5:422 | Facit punkt 7 (Godkänt sakkunnighetsintyg …) | Byt rubrik till facits längre formulering; metod `Besiktning`; kontrollant `Skorstensfejartekniker`; källa `Besiktningsprotokollet ska insändas` + anmärkning `'Se Besiktningsprotokoll'` |
| — | `'Skorstenhöjd ≥ 1,0 m över taktäckning/nock'` — Mätning / E / BBR 6:743 (bara utanp.) | Ingår i facit punkt 4 (Skorstenens utformning. Rök- och avgaskanaler) | Slå ihop i facit punkt 4; källa BFS 2024:7 4 kap 14, 16, 17 & 18 §; BFS 2024:8 9 kap 4 § (tryckfel i facit: står `BSF 2024:8`) |
| — | `'Takskyddsanordningar (glidskydd, stege)'` — Visuellt / BH / BBR 8:24 (bara utanp.) | **Saknas i facit som egen punkt** | Granska: om krav följer av BFS → placera under punkt 4; annars ta bort |
| — | `'Rökkanalens genomföring i bjälklag'` (tillägg vid 2 våningar + eldstad överv.) — Visuellt / E / BBR 5:4251 | Ej med i facit (hänvisning i facit punkt 4) | Slå ihop i facit punkt 4 |
| **Facit 6 — Utsläpp av förbränningsgaser** | **Saknas helt i vår kontrollplan** | Facit punkt 6: Egenkontroll / Prestandadeklaration / BFS 2024:8 9 kap 3 § / anmärkning `'Se inskickad prestandadeklaration'` | Lägg till |

### Övriga skillnader mot facit
- Kolumnrubriker idag: `Kontrollpunkt | Kontrollmetod | Kont. | Kontroll mot (BBR) | Sign. | Datum`.
- Facit har sju kolumner: `Kontrollen avser | Kontrollant | Kontrollmetod | Kontroll mot (underlag)* | Datum | Signatur | Eventuell anmärkning`. Vi saknar egen `Eventuell anmärkning`-kolumn.
- Facit har en huvudruta med *Syftet med kontrollplanen …* och *En kontrollplan ska utformas med hänsyn till det enskilda projektets förutsättningar.* — saknas idag.
- Facit har slutbeskedsdel *'Denna del fylls i först när du begär slutbesked'* + *'Härmed intygas att kontrollpunkterna har utförts och samtliga angivna krav uppfyllts'* med Datum / Underskrift / Namnförtydligande. Vi har liknande men bara när `signaturrader=True` (slutbeskedsflödet), inte i eldstadsflödet.
- Facit fotnot: *'BFS = Boverkets författningssamling. Boverkets nya byggregler finns på Boverkets webbsida.'* — saknas.
- Facits rubrik: *'Kontrollplan gällande Eldstad/rökkanal — Boverkets nya byggregler (2025-07-01) Enl. 10 kap 6 § i plan- och bygglagen'*. Vår rubrik: *'Kontrollplan – Eldstad / <typ>'*. PBL-hänvisning på rad 116: `'Enligt PBL 10 kap. 6–8 §§'` (facit säger bara 6 §).
- Ingen av våra BBR-strängar matchar facit — hela kolumnen `Kontroll mot (BBR)` behöver bytas till BFS 2024:7 / BFS 2024:8-hänvisningar och kolumnrubrik till `Kontroll mot (underlag)*` med `BBR` borttaget.
- Facit paragraferna i BFS 2024:7/8 har **inte** kontrollerats mot Boverkets text ännu — status i facitfilen: `'Paragraferna ej kontrollerade mot Boverkets text ännu.'`

### `kontrollplan_rivning.py` — BBR-hänvisningar (bara lista, ingen jämförelse)
`startklart/generators/kontrollplan_rivning.py` innehåller **inga** BBR/BFS-hänvisningar i texten, bara `'Enligt PBL 10 kap. 6–8 §§'` (rad 124). Alla 12 kontrollpunkter refererar till materialhantering (avfall, PCB, asbest) utan paragrafhänvisning.

Status: OK.

---

## LB — Skorstenshöjden

### Nuvarande kod
- Fält i UI: `static/index.html:845` — rubrik `'Skorstenens höjd över nock 1,0 m (standard)'`. Fält `#eld-skorsten-over-nock-m` har `value='1,0'`, klampas 0,3–3,0 vid blur (rad 852).
- JS: `static/js/eldstad.js:1945, 2266` — hämtar `skorsten_over_nock_m` ur fältet och skickar via FormData. `static/js/eldstad.js:3516–3518` — `isNaN(n) → n = 1.0` som fallback.
- Route: `startklart/routes/eldstad.py:498–499` och `:1353` — `skorsten_over_nock_m = 1.0 if _son is None else _son` (hårdkodad default 1,0 på backend). Validering i `_validera_fasad_falt` (rad 293): `if not 0.3 <= float(skorsten_over_nock_m) <= 3.0: raise 400 'skorsten_over_nock_m: 0,3-3,0 m'`.
- `_bygg_fasad_dict` (`routes/eldstad.py:325`) propagerar `'skorsten_over_nock_m': float(skorsten_over_nock_m)` in i fasadritningens indata-dict.
- Generator: `startklart/generators/fasadritning.py:91, 485, 540, 590` läser `over = float(d['skorsten_over_nock_m'])`. `sk_topp = nock + over` (rad 495, 549, 690).
- `startklart/generators/fasadritning.py:204–215` — `_takbelaggning_hojd(takform, bredd, vagg, nock, sy)` returnerar max av takytans höjd i chimney-bredden (0,5 m), plus nockens höjd om skorstenen straddlar ryggen.
- `startklart/generators/fasadritning.py:691–695` — beräkning i meta: `skorsten_over_takbelaggning_m = round(nock + over - _takbelaggning_hojd(...), 2)`. Visas i fasadritningen (`_matt_v_right` rad 195–197) med texten `'Skorsten över takbeläggning X m'` när `rita_tb=True` (sadeltak/pulpettak/valmat för gavel-vy; bara valmat för långsidevy, rad 526, 573).
- `startklart/rules/fasad.py` — avgör om fasadritning krävs (`fasadritning_niva`), ingen regel om skorstenshöjd.
- `startklart/generators/takplansritning.py` — innehåller **inga** direkta referenser till `skorsten_over_nock`/`takbelaggning`. Grep tom.

### Takplansritning: ingen beräkning av skorstenshöjd
`takplansritning.py` ritar bara takplan sedd ovanifrån; skorstenshöjd beräknas inte där.

### PDF/kundguide-text om skorstenshöjden
- Kundguide (`startklart/generators/kundguide.py`): grep på `'över nock'`, `'skorstens'`, `'1,0'` ger **inga** träffar — guiden nämner inte skorstenshöjden som egen rad.
- Kontrollplan: rad `'Skorstenhöjd ≥ 1,0 m över taktäckning/nock'` (`kontrollplan_eldstad.py:73`) — bara vid utanpåliggande. Text bygger på BBR 6:743 (hårdkodat).

### Tester som bevakar 1,0 / skorsten_over_nock_m / 'över nock' / 'takbeläggning'
14 filer har träffar (grep):
- `tests/test_fasadritning_y4.py:16, 155–162` — fixturen har `skorsten_over_nock_m=1.0`; `test_y3b_skorsten_over_nock_for_lagt` kräver ValueError vid 0.2; `test_y3b_skorsten_over_nock_for_hogt` vid 3.5.
- `tests/test_fasadritning_vy138.py:67`, `test_fasadritning_z5.py:17`, `test_fasadritning_ab134.py:14`, `test_fasadritning_aa.py:88`, `test_fasadritning_skorsten_langsida.py:23`, `test_fasadritning_skorsten_bas_langsida.py:24`, `test_ag3_pulpettak_gavel.py:32,86`, `test_ad_fasad_136.py:52,74,107` — alla använder `skorsten_over_nock_m=1.0` som fixtur.
- `tests/test_fasad_takbelaggning_326.py:15` — `skorsten_over_nock_m=1.0`, kontrollerar `skorsten_over_takbelaggning_m`-beräkning för olika takformer.
- `tests/test_fasad_takbel_placering_330.py:22, 41, 82` — läser `d['skorsten_over_nock_m']` direkt ur fixturen och räknar förväntade värden.
- `tests/test_fasad_steg2.py:39, 54, 82, 195, 201` — kontrollerar att UI-fältet skickar med `skorsten_over_nock_m=1,0` till backend; förväntar att fältet finns i backend-valideringen.
- `tests/test_fasad_forhandsvisning.py:64, 84, 98, 101, 112` — skickar `skorsten_over_nock_m=1,0`; `:98–101` förväntar fel när värdet är `5,0` (över max 3,0).
- `tests/test_fasadritning_skorsten_tak.py:21, 41, 60, 78` — `topp = nock + 1.0` upprepas som förväntat värde.
- `tests/test_e2e_prod_194.py` — innehåller `skorsten_over_nock` i metadata-check (via grep).

Inget test refererar till NVI 3000 eller avståndet skorsten↔nock — regeln är helt osynlig för testerna.

### Indata som finns för NVI 3000-trädet
- **Skorstenens horisontella avstånd till nock**: finns, går att räkna ur `(sx, sy)` (steg 3-placering), `bredd`, `langd`, takform. För sadeltak är avståndet `abs(sy - bredd/2)`; för pulpettak är det hela avståndet i y-riktningen (ingen nock); för valmat finns en nocklängd. Koden har redan `_takbelaggning_hojd` och `takyta_hojd`, men själva `avstand_skorsten_nock_m` beräknas aldrig.
- **Taklutning**: finns (`taklutning_grader`, valideras 0–60).
- **Takform**: finns (`sadeltak`, `pulpettak`, `valmat`, `platt`).
- **Befintlig vs ny skorsten**: `rokkanal_typ` har värden `'befintlig'`, `'invandig'`, `'utanpaliggande'`. Vi vet alltså om skorstenen är ny eller befintlig, men för befintlig finns ingen `skorsten_faktiska_hojd_m` — vi ritar den som om den skulle byggas enligt reglerna.

### Vad saknas
- **A-punkten (sneddragning)**: horisontellt avstånd från eldstaden i rummet till där skorstenen går upp genom taket. Vi antar `skorsten_x_m = eld_x_m` (går rakt upp från eldstaden). Facit behöver sneddragning för att beräkna avståndet skorsten→nock rätt.
- **Grannbyggnadens höjd** för 10 m-linjen (NVI 3000 "SKORSTEN UTANFÖR FASAD"): inget fält finns. `rokkanal_typ='utanpaliggande'` skiljer inte på intilliggande högre byggnad.
- **Skorstenens faktiska höjd för befintlig**: ingen separat input. Idag ritas även befintlig med `skorsten_over_nock_m=1,0` som default.
- **Fall-logik**: `skorsten_over_nock_m` är ett enda tal (0,3–3,0), inte en beräkning av minsta mynningshöjd per fall.

### Räkning med koden (inget UI) för 0160 LAHÄLL 12:9

Bygger på cache-metadata från tidigare körning `startklart/output/eldstad_taby_lahall_12_9_ba164961/fasadritning_meta.json`:
- `langsida_mm=124.0` → `langd_m = 12,4`
- `gavel_mm=87.0` → `bredd_m = 8,7`
- `nockhojd_m = 4.92`
- `taklutning_grader = 27.0`
- `skorsten_nederkant_langsida_m = 4.83` vid `sy=4.17` → bakåtlöst `vagghojd_m ≈ 2,75`
- `takform = sadeltak` (härleds ur `nocklinje_m_valmat=null` + `pulpettak_hogsida_gavel=null`)
- `skorsten_over_nock_m = 1,0` (default), `rokkanal_typ = befintlig`

Beräknade värden (via `_takbelaggning_hojd` + NVI 3000-träd; körning via `bash scripts/k.sh python3 -c ...`):

```
langd=12.40 bredd=8.70 vagg=2.75 nock=4.92 taklut=27.0
Nuvarande skorsten_topp = nock + 1.0 = 5.92
NVI formel fall2: H = 2,3 * tan(27) = 1.172 m

[nara nock] sy=4.17 avst_nock=0.18 takbel=4.92
  Nuvarande: topp=5.92, hojd_over_takbel=1.00
  NVI fall=1: krav_mynning=5.92, krav hojd over takbel=1.00
  Diff (krav - nuvarande): +0.00 m

[mitt] sy=2.50 avst_nock=1.85 takbel=4.12
  Nuvarande: topp=5.92, hojd_over_takbel=1.80
  NVI fall=1: krav_mynning=5.32, krav hojd over takbel=1.20
  Diff (krav - nuvarande): -0.60 m

[nara takfot] sy=0.50 avst_nock=3.85 takbel=3.12
  Nuvarande: topp=5.92, hojd_over_takbel=2.80
  NVI fall=2: krav_mynning=4.30, krav hojd over takbel=1.17
  Diff (krav - nuvarande): -1.62 m
```

Tolkning: nuvarande förval `skorsten_over_nock_m=1,0` är lagom nära nock men överdimensionerar när skorstenen placeras mitt i taket (+0,60 m) eller nära takfot (+1,62 m). Fall 1 (nära nock) ger samma svar som dagens default; fall 2 (långt från nock, >25° lutning) ger en lägre skorsten.

### Förslag på byggsessioner

**Session A — NVI 3000 som ren regel**
- Ny fil `startklart/rules/nvi3000.py` med funktioner `krav_mynning_m(nock, takbel, avst_nock_m, taklutning_grader) → (hojd_m, fall)` och `avstand_skorsten_nock_m(takform, bredd, langd, sx, sy) → float`.
- Tillåtna teständringar: `tests/test_nvi3000.py` (ny), som bevisar lathunden (27°→1172 mm, 34°→1551 mm, 45°→2300 mm) och fall 1 / fall 2 / fall 3.
- Ingen förändring i generator eller UI än; bara regel + test.

**Session B — använd NVI 3000 i fasadritningen**
- `startklart/generators/fasadritning.py` beräknar `skorsten_over_nock_m` ur `nvi3000.krav_mynning_m(...)` om ingen explicit override finns i inputen; validering `0,3–3,0` behålls för override.
- `_bygg_fasad_dict` tar emot `skorsten_over_nock_m=None` för "beräkna".
- Resultatsidan visar `Skorstenens höjd över taktäckning: X,X m (NVI 3000 fall N)` i stället för `1,0 m (standard)`.
- Tillåtna teständringar: `tests/test_fasadritning_y4.py`, `tests/test_fasad_takbelaggning_326.py`, `tests/test_fasad_takbel_placering_330.py`, `tests/test_fasad_forhandsvisning.py`, `tests/test_fasad_steg2.py` — befintliga fixturer med `skorsten_over_nock_m=1.0` behålls som explicit override.

**Session C — UI och kundtext**
- `static/index.html:845–855`: ersätt `'Skorstenens höjd över nock 1,0 m (standard)'` med beräknat värde ur backend + Justera-fält med klampning kvar. Visa källa (NVI 3000 fall N).
- Fasadritningen får en extra linje `'över nock ≥ 0,4 m (NVI fall 1)'` vid fall 1 och `'över taktäckning X m (NVI fall N)'` alltid.
- Tillåtna teständringar: `tests/test_fasad_steg2.py`, `tests/test_fasadritning_skorsten_tak.py`, `tests/test_fasadritning_vy138.py` m fl som refererar `nock + 1.0` som förväntat.

**Session D — saknade indata**
- Lägg till input `eldstad_offset_tak_m` (A-punkten, 0–3 m) för sneddragning.
- Lägg till input `grannhus_hojd_m` (0–20 m) + varning om saknas vid utanpåliggande eller intilliggande byggnad.
- Lägg till input `skorsten_faktiska_hojd_m` för `rokkanal_typ='befintlig'` (avgör om ny höjning krävs).
- Tillåtna teständringar: `tests/test_fasadritning_y4.py`, `tests/test_fasad_steg2.py`, `tests/test_nvi3000_grannhus.py` (ny).

Status: OK.

---

## LC — Regelregister och avslut

### Förslag på regelregister (ej beslutat, ingen kod skrivs i 405)

**Filformat:** `data/regler/*.json`, en fil per regel. Exempelstruktur:

```json
{
  "id": "kontrollplan_eldstad.v2",
  "text": "Kontrollplan gällande Eldstad/rökkanal — Boverkets nya byggregler (2025-07-01) Enl. 10 kap 6 § i plan- och bygglagen",
  "kalla": "Åkersberga Vedspisars kontrollplan",
  "dokument": "inbox/regler/kontrollplan_eldstad_akersberga.md",
  "foton": ["inbox/regler/kontrollplan_akersberga_foto_2026-11-05.jpg"],
  "version": "2025-07-01",
  "ikraft": "2025-07-01",
  "senast_kontrollerad": "2026-11-05",
  "rader": [
    {"nr": 1, "text": "Underlagets bärförmåga och brandmotstånd", "metod": "Okulär/Mätning", "kontrollant": "Egenkontroll", "kontroll_mot": "BFS 2024:7 4 kap 3 & 13 §"},
    ...
  ]
}
```

**Hämtning i generatorn:** `startklart/generators/kontrollplan_eldstad.py` läser `data/regler/kontrollplan_eldstad.v2.json` i en ny modul `startklart/regler/regler.py:las('kontrollplan_eldstad.v2')`. Modulen validerar schema och senast_kontrollerad.

**Test för föråldring:** `tests/test_regelregister.py` — failar om `senast_kontrollerad` är > 183 dagar bakåt för någon regel. Granska-körningen ser då i avslutsrapporten att rapporten håller grönt bara om regelns facit är verifierad senaste halvåret.

**Månadsbevakning:** cron (via `scripts/ko/vakt.py` eller en ny LaunchAgent) öppnar en ny kö-session var första i månaden som listar alla regler där `senast_kontrollerad` är < 60 dagar från 183-dagarsgränsen. Skicka till Max som förslag i körrapporten.

**Källan syns på handlingen:** `kontrollplan_eldstad.py` lägger till en rad i foten: `'Källa: Åkersberga Vedspisars kontrollplan, verifierad 2026-11-05 mot BFS 2024:7 och BFS 2024:8.'` Rendras i stället för (eller tillsammans med) `'Enligt PBL 10 kap. 6–8 §§'`.

### Hårdkodade regelvärden i `startklart/` som bör in i registret

Grep `BBR|BFS |SS-EN|EN 1[36]|Boverket|PBL [0-9]` i `startklart/` (exklusive `__pycache__`):

- `startklart/generators/kontrollplan_eldstad.py:13,19,25,31,37,43,49,55,61,67,76,82,95,116,144` — 13 BBR-strängar + kolumnrubriken `'Kontroll mot (BBR)'` + `'Enligt PBL 10 kap. 6–8 §§'`.
- `startklart/generators/kontrollplan.py:37` — `'Enligt PBL 10 kap. 6-8 §§'` (Komplementbyggnad).
- `startklart/generators/kontrollplan_rivning.py:124` — `'Enligt PBL 10 kap. 6–8 §§'`.
- `startklart/actions/__init__.py:57` — `'Anmälan krävs enligt PBL 6 kap 5 § vid installation/...'`.
- `startklart/actions/resolver.py:108, 118, 129, 142, 153` — fem olika PBL-paragrafhänvisningar (`9 kap 2 §`, `6 kap 5 §`).
- `startklart/routes/attefall.py:156` — `'(krav >= 4.5 m enligt PBL 9 kap 4a).'`.
- `startklart/routes/rivning.py:317` — samma text som ovan.
- `startklart/rules/dop_val.py:13–15` — standard-prioritet `('EN 16510', 3), ('EN 13229', 2), ('EN 13240', 1)` + kommentar rad 4.
- `startklart/dop/katalog.py:153, 156` — `sektion = 'EN 16510'` / `'EN 13240'`.

Tillsammans 7 filer med 24 hårdkodade regelsträngar. Ingen enhetlig källa; byte av BFS/BBR-version kräver manuell editering i varje fil idag.

### STATUS.md, docs-commit och avslut

STATUS.md uppdateras med session 405 överst. Äldsta av de tre synliga sessionerna (401) flyttas till `docs/status_arkiv.md`. Commit: `docs: kartlaggning regler (session 405)`. Push main. `scripts/spegla_docs.py` körs sist. `scripts/granska.py --session 405 --bas 26993fd46c25f7ef43b1e01569fdfa94073fb792` skrivs till `output/granskning/405.md`.

VPS: ej kontrollerad. granska.

Status: OK.
