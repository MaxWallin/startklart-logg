# Session 384 — Kartlaggning: rokrorsdiameter i faktarutan, sektionen med rokrorsvalen bort

Max 2026-11-04. Mal: rokrorsdiametern visas i eldstadens faktaruta (som
vikt och effekt), sektionen med rokrorsvalen (forifylld rad + Justera +
rokrorsfalt + ledtext) tas bort. Contura bekraftar 150 mm for ALLA
Contura-modeller med 150 mm stos (inbox/dop/contura_svar_2026-11-04.md).

Inga tester och ingen produktkod andras i session 384.

HEAD vid start = origin/main = `2ae5b905db8d00ef4b8b8b18cef948f7c4474646`
(baslinje OK).

KARTLAGGNING.

## IE1 — registret

### Tabell: per tillverkare (SELECT korda i `output/kartlaggning_384/select_rokror.py`)

Mot `produkt`-tabellen (Neon). Filter: `typ='eldstad' AND status='verifierad' AND NOT (specs ? 'dold')`.

| Tillverkare | Totalt | Riktig diameter (utan flagga) | Bara utvandigt stosmatt (flagga `endast_ytterdiameter`) | Utan varde (`rokror_diameter_mm` saknas i specs) |
|-------------|--------|---------|--------------|----------|
| Contura | 192 | 0 | 48 | 144 |
| J\u00f8tul | 72 | 72 | 0 | 0 |
| Schiedel | 5 | 0 | 0 | 5 |

- De 48 Contura med `rokror_diameter_mm=150` har alla `kalla_falt.rokror_diameter_mm='anvisning'` och flaggan `endast_ytterdiameter` (session 210, scripts/skriv_rokror_210.py).
- De 144 Contura utan `rokror_diameter_mm` i specs har ofta `stos_ytterdiameter_mm=150` (satt i tidigare skordningar) men inget rokror-varde. Flagga `endast_ytterdiameter` kan anda finnas (p.g.a. parser).
- Schiedel har inga rokror-varden men ar sma till antal.

### SQL for SELECT (rad for rad)

Se `output/kartlaggning_384/select_rokror.py`. Huvudfragor:

```
-- per tillverkare
SELECT varumarke,
  COUNT(*) AS totalt,
  COUNT(*) FILTER (WHERE (specs ? 'rokror_diameter_mm') AND NOT (COALESCE(specs->'flaggor','[]'::jsonb) @> '"endast_ytterdiameter"'::jsonb)) AS riktig,
  COUNT(*) FILTER (WHERE (specs ? 'rokror_diameter_mm') AND (COALESCE(specs->'flaggor','[]'::jsonb) @> '"endast_ytterdiameter"'::jsonb)) AS endast_ytter,
  COUNT(*) FILTER (WHERE NOT (specs ? 'rokror_diameter_mm')) AS utan
FROM produkt
WHERE typ='eldstad' AND status='verifierad' AND NOT (specs ? 'dold')
GROUP BY varumarke ORDER BY varumarke;

-- Contura rader
SELECT modell, en_standard,
  specs->>'rokror_diameter_mm' AS diam,
  specs->>'stos_ytterdiameter_mm' AS stos,
  COALESCE(specs->'flaggor','[]'::jsonb) AS flaggor,
  specs->'kalla_falt'->>'rokror_diameter_mm' AS kalla
FROM produkt
WHERE varumarke ILIKE 'Contura'
  AND typ='eldstad' AND status='verifierad' AND NOT (specs ? 'dold')
ORDER BY modell, en_standard;
```

### Contura — lista (modell | stos | flagga | kalla), stickprov

Full lista i `output/kartlaggning_384/select_rokror.py`-utdata. Stickprov:

| Modell | Stos | Flagga | Kalla (kalla_falt.rokror_diameter_mm) |
|--------|------|--------|---------------------------------------|
| 510 Style (EN 16510-2-1:2022) | 150 | endast_ytterdiameter | anvisning |
| 996 Style (EN 16510-2-1:2022) | 150 | endast_ytterdiameter + flera_varden | anvisning |
| i10 (EN 13229:2001) | 200 | endast_ytterdiameter + flera_varden | None (rokror_diameter_mm saknas i specs) |
| i51 (EN 16510-2-1:2022) | None | [] | None (rokror saknas helt) |
| Allmoge 520 (EN 15250:2007) | None | [] | None |

Ovanstaende sammantaget: 48 har `diam=150` och flaggan; 144 har `diam=None` (av dem har manga `stos=150`, men flagga/kalla_falt satter dem i "utan").

### Jotul och ovriga utan varde

- Jotul (72 modeller): alla har `rokror_diameter_mm` satt (riktig eller
  samma matt — kalla_falt varierar). INGEN rad saknar varde.
- Schiedel (5 modeller): Fornax, Mimas 150, Proteus, Sargas 1,
  Sargas 3 (LAS). Alla saknar `rokror_diameter_mm` och `stos_ytterdiameter_mm` i specs. (OBS: Schiedel ar skorstentillverkare; produkterna matchar `typ='eldstad'` i registret vilket kan vara felklassificering — ej for 384 att atgarda.)

### Lagring och historik

- Kolumn: `produkt.specs` (jsonb). Nycklar:
  - `specs->>'rokror_diameter_mm'` (nummer, mm).
  - `specs->>'stos_ytterdiameter_mm'` (nummer, mm).
  - `specs->'flaggor'` (array av stringar, t.ex. `endast_ytterdiameter`, `flera_varden`, `anslutningsalternativ`).
  - `specs->'kalla_falt'->>'rokror_diameter_mm'` (text; `anvisning`, `dop`, `modellnamn`, m.fl.).
- Flaggan `endast_ytterdiameter` sattes av `startklart/dop/klassificering.py` samt `startklart/dop/anvisning.py` nar bara stosens utvandiga matt framgar.
- Tidigare inlasningar:
  - 209/210 "Deploy av data": session 210 (`scripts/skriv_rokror_210.py`) skrev `rokror_diameter_mm=150` + `kalla_falt='anvisning'` for de 48 Contura ur `inbox/dop/rokror_204.csv` (kalla "anvisning (contura jsonl)"). Kravde flagga + rowcount-kontroll + `--apply --bekrafta 48`.
  - 214, 225, 234, 296 skrev fler rokror-varden i andra tillverkare (Jotul m.fl.) med samma monster.
  - Migrations/ innehaller ingen migration for rokror (kollat i `migrations/`; endast schema och tillverkar/varumarke-kolumner).
- Admin skriver via `startklart/routes/admin.py:1170-1173`:
  `ny_specs['rokror_diameter_mm'] = req.rokror_diameter_mm`,
  `ny_kalla['rokror_diameter_mm'] = req.rokror_diameter_mm_kalla`.

### Forslag (dry-run) for att gora Contura-150 till riktig uppgift

Nar produktdata senare byggs (session 385/386): nytt skript t.ex.
`scripts/skriv_rokror_384.py` som analogt med `skriv_rokror_210.py`:

1. Urval A (de 48 med flaggan): ta bort flaggan `endast_ytterdiameter`
   och satt `kalla_falt.rokror_diameter_mm='Contura 2026-11-04'`,
   `rokror_diameter_mm=150` lamnas ororat.
2. Urval B (de av 144 utan `rokror_diameter_mm` dar
   `stos_ytterdiameter_mm=150` i specs): satt
   `rokror_diameter_mm=150` och `kalla_falt.rokror_diameter_mm='Contura 2026-11-04'`.
3. Urval C (modeller utan stos — t.ex. Allmoge, Carina, i51): orort
   (Contura-beskedet galler bara modeller med 150 mm stos).

Skriptet ska stodja `--dry-run`, kravt `--apply --bekrafta N` dar `N`
= antal planerade skrivningar. Utan loggrad per rad (produkt_id, old,
new). Mall:

```
UPDATE produkt SET specs = jsonb_set(
  jsonb_set(
    jsonb_set(COALESCE(specs,'{}'::jsonb), '{rokror_diameter_mm}', '150'::jsonb),
    '{flaggor}', COALESCE(specs->'flaggor','[]'::jsonb) - 'endast_ytterdiameter'
  ),
  '{kalla_falt}',
  COALESCE(specs->'kalla_falt','{}'::jsonb) || '{"rokror_diameter_mm":"Contura 2026-11-04"}'::jsonb
) WHERE id = %s::uuid
  AND varumarke = 'Contura'
  AND (
       -- urval A
       (COALESCE(specs->'flaggor','[]'::jsonb) @> '"endast_ytterdiameter"'::jsonb
        AND specs->>'rokror_diameter_mm' = '150')
    OR -- urval B
       (NOT (specs ? 'rokror_diameter_mm')
        AND specs->>'stos_ytterdiameter_mm' = '150')
  );
```

Dry-run forst: SELECT antal i urval A och B, redovisa listan per modell,
avvakta Max OK innan `--apply`.

Status: OK.

## IE2 — faktarutan

Byggs i `static/js/eldstad.js:3144-3171` — `eldByggMattRuta(mod)`:

- Rad 3144: `function eldByggMattRuta(mod) {`
- Rad 3145-3147: hamtar `#eld-matt-ruta`, visar/doljer.
- Rad 3149-3150: titel = `mod.visningsnamn || mod.modell`.
- Rad 3151: `html += _eldRad('Nominell effekt', _eldFmtEffekt(mod.effekt_kw))`.
- Rad 3152: `_eldRad('Verkningsgrad', _eldFmtVg(mod.verkningsgrad))`.
- Rad 3153-3160: Rokgastemperatur (med " (tillverkarens uppgift)"
  nar `rokgas_temp_c_kalla` inte ar `stos`/`nominell`).
- Rad 3161-3165: Vikt — `_eldRad('Vikt', viktStr + ' (tillverkarens uppgift)')`.
- Rad 3166: Provad enligt `_eldRad('Provad enligt', mod.en_standard)`.
- Rad 3167: `_eldRad('Prestandadeklaration', mod.dop_nummer)`.
- Rad 3168: fot "Uppgifterna kommer ur tillverkarens prestandadeklaration."

Faktarutan har sin HTML-hallare i `static/index.html:574`
(`<div id='eld-matt-ruta' class='matt-ruta' style='display:none;'></div>`).
Varje rad renderas via helper `_eldRad(label, val)`
(`static/js/eldstad.js:3141-3143`) → `.matt-ruta-rad > .label + .val`.

Rad for rokrorsdiameter laggs till analogt med vikt-raden. Datan finns
redan i `mod.rokror_diameter_mm` (api-fuktion `_bygg_eldstad_post` i
`startklart/routes/produkter.py:76`). `mod.rokror_endast_ytterdiameter`
behovs inte i faktarutan nar Contura-vardena ar riktiga.

Forslag till kodrad (byggs i session 385):

```
if (mod.rokror_diameter_mm != null) {
  html += _eldRad('R\u00f6kr\u00f6rsdiameter',
                   Math.round(mod.rokror_diameter_mm) + ' mm');
}
```

Placeras efter rokgastemperatur-raden och fore vikt-raden (dvs mellan
rad 3160 och 3161 i dagens fil) — eller omedelbart efter vikt. Samma
monster for skorstens-faktarutan finns inte; rokrorsdiametern visas bara
for eldstad.

For 0188 (Osteraker) kommer `mod.rokror_diameter_mm` fortfarande fran
registret och ska visas i faktarutan — kommunen kraver inte attributet
i e-tjanst-formularet men vardet ar sant.

Status: OK.

## IE3 — sektionen med rokrorsvalen

### HTML (`static/index.html:628-646`)

```
<!-- Rokrordiameter: dold tills registret saknar varde eller
     manuellt lage med tillverkare+modell ifyllda -->
<div class='field' id='eld-rokror-wrap' style='margin-top:14px;display:none'>
  <label>R\u00f6kr\u00f6rdiameter (mm) <span class='req'>*</span>
    <span id='eld-rokror-diam-badge' class='badge' ...>ur registret</span></label>
  <div id='eld-rok-hint' style='display:none;...'></div>
  <div class='fasad-rad' id='eld-rokror-forifylld' style='display:none'>
    <span class='fasad-rad-text' id='eld-rokror-forifylld-text'></span>
    <a href='#' class='fasad-rad-lank' id='eld-rokror-justera-lank'
       onclick='eldRokrorVisaJustera();return false;'>Justera</a>
  </div>
  <div id='eld-rokror-redigering'>
    <div class='ruta-grid' id='eld-rokror-seg'>
      <button type='button' class='seg-btn' data-value='100'>100</button>
      <button type='button' class='seg-btn' data-value='150'>150</button>
      <button type='button' class='seg-btn' data-value='200'>200</button>
      <button type='button' class='seg-btn' data-value='annat'>Annat</button>
    </div>
    <input id='eld-rokror-diam' type='number' min='80' max='350' step='1'
           placeholder='Ange mm' style='display:none;margin-top:8px'>
    <div id='eld-rokror-diam-err' ...></div>
  </div>
</div>
```

### JS

- `static/js/eldstad.js:90-95` — `segInit('eld-rokror-seg', ...)`.
- `static/js/eldstad.js:960-964` — `_eldRokrorDiam()` returnerar segmentets varde eller inmatat.
- `static/js/eldstad.js:1021-1030` — validering i `eldValideraSteg2` (`eld-rokror-wrap`, `eld-rokror-diam-err`, "R\u00f6kr\u00f6rdiameter kr\u00e4vs"/"Ange inv\u00e4ndigt m\u00e5tt (...)").
- `static/js/eldstad.js:1855` — `fd.append('rokror_diameter_mm', _rrDiam)` (kundflode submission).
- `static/js/eldstad.js:2430` — `fd.append('rokror_diameter_mm', _rrDiam2)` (montorsflode submission).
- `static/js/eldstad.js:2627` — `_KUNDFLODE_OANVANDA['rokror'] = {'0160': false, '0188': true, '0115': false, '0117': false, '0162': false}`.
- `static/js/eldstad.js:2688-2697` — `eldKundflodeApplyRegister(modelFranRegister, harRokrorIRegister, endastYtter, harAlternativ)` → visa `eld-rokror-wrap` nar modell fran registret saknar riktigt varde eller har flagga/alternativ.
- `static/js/eldstad.js:2985-2990` — reset vid val av varumarke.
- `static/js/eldstad.js:3097-3102` — `eldModChange()` anropar `eldRokrorForifyll(...)` eller `eldRokrorNollstall()` och `eldKundflodeApplyRegister(...)`.
- `static/js/eldstad.js:3110-3124` — `eld-rok-hint` ledtext ("Anvisningen anger anslutningsalternativ: ..." eller "Anvisningen anger \u00d8X mm utv\u00e4ndigt — ange inv\u00e4ndigt...").
- `static/js/eldstad.js:3173-3178` — `eldRokrorVisaJustera()` doljer forifylld-raden och visar redigering.
- `static/js/eldstad.js:3180-3191` — `eldRokrorNollstall()`.
- `static/js/eldstad.js:3193-3230` — `eldRokrorForifyll(mm, kalla, endastYtter, alternativMm)` — satter `eld-rokror-forifylld-text` till "R\u00f6kr\u00f6rsdiameter 150 mm (anslutningsstos 150 mm utv\u00e4ndigt enligt tillverkaren)" eller "R\u00f6kr\u00f6rsdiameter 150 mm (enligt installationsanvisningen)".
- `static/js/eldstad.js:3255-3258` — reset i `eldByggResetAllt`.
- `static/js/eldstad.js:3261-3291` — manuellt lage, `_eldManualRokrorToggle()` visar `eld-rokror-wrap` nar tillverkare+modell ifyllda.

### Routes/API som tar emot vardet

- `POST /api/generate/eldstad` (`startklart/routes/eldstad.py:456`,
  Form-falt `rokror_diameter_mm`).
- Rad 580-585: om produkt_id finns och registret har varde, skrivs
  `rokror_diameter_mm = int(reg_rokror)`. Ar kommun=`0188` tillats
  varde saknas; annars `400 rokror_diameter_mm saknas i registret
  och i formularet`.
- Rad 643: skickas med i `prod_data`.
- `prod_data` anvands bara av `validate_produktdata`
  (`startklart/rules/produktdata.py:94-97`) — kontroll att eldstad-
  rokror = skorsten-inner (variation ger varning, ej fel).
- Grep i `startklart/`: `rokror_diameter_mm` forekommer bara i
  `routes/eldstad.py`, `routes/produkter.py`, `routes/admin.py`,
  `rules/produktdata.py`, `dop/*`. INGEN generator
  (`startklart/generators/*`) laser `rokror_diameter_mm`.
- INGEN mejl-mall/kundguide/etjanst-faltmappning laser vardet
  (grep `startklart/mejl`, `startklart/etjanst`, `startklart/generators`,
  `startklart/data/byggr/*.json` — inget falt mappar till ett byggr-
  `fieldDefId`).

### Konsekvens: om sektionen tas bort helt

- Register-modeller UTAN varde (144 Contura + 5 Schiedel): skickar inte
  `rokror_diameter_mm` i formulardata → 400 fran API (utom `0188`).
- Manuellt lage: ingen DoP matar registret, inget varde kan skickas → 400.
- 0188 (Osteraker): kommunen kraver inte varde; API tillater None → OK.

Konkret per kommun: 0160 Taby, 0115 Danderyd, 0117 Vallentuna, 0162
Norrtalje kraver ett varde. 0188 Osteraker tillater None.

### Forslag (byggs i session 386)

Behall sektionen tekniskt men gor den bara synlig nar vardet saknas:

- Register-modell med `rokror_diameter_mm` satt (efter Contura-
  skrivningen blir det nastan alla Contura + Jotul): sektionen dold,
  faktarutan visar vardet.
- Register-modell utan varde (Schiedel, enstaka Contura): sektionen
  synlig med segment-knapparna 100/150/200/Annat.
- Manuellt lage: sektionen synlig nar tillverkare+modell ifyllda.
- 0188: sektionen dold.

Praktiskt betyder det att `eldKundflodeApplyRegister` redan har ratt
logik; det racker att ta bort "forifylld-raden + Justera" (eftersom
den bara anvandes for de 48 Contura som nu far riktig uppgift) och
behalla segment-knapparna + input + ledtexten. `eld-rokror-forifylld`,
`eld-rokror-forifylld-text`, `eld-rokror-justera-lank`,
`eldRokrorVisaJustera`, `eldRokrorForifyll` och de 273-specifika
texterna kan rensas i session 386. `eld-rok-hint` kan rensas eftersom
`anslutning_alternativ`/stos-ledtexten inte behovs nar vardet alltid
visas i faktarutan.

Status: OK.

## IE4 — bilder FORE

Lokal server startad med `bash scripts/k.sh bash scripts/server.sh start KUNDFLODE=1`,
`GET /health` returnerade `{"status":"ok","auth":"ok","migrations":"ok","storage":"r2"}`.

Bilder tagna via `output/kartlaggning_384/bilder.py` (Chrome headless,
0160 LAH\u00c4LL 12:9, dator 1440x900 med `device_scale_factor=2`, iPhone
390x844).

| Fil | Modell | Faktaruta | Rokror-sektionen |
|-----|--------|-----------|-------------------|
| `output/kartlaggning_384/fore_dator_contura510.png` | Contura 510 Style (EN 16510-2-1:2022) | 5 kW · 80 % · 359 °C · 105 kg (tillverkarens uppgift) · EN 16510-2-1:2022 · C510-CPR-251015 — **ingen rokrorsrad** | synlig, "R\u00f6kr\u00f6rsdiameter 150 mm (anslutningsstos 150 mm utv\u00e4ndigt enligt tillverkaren)" + Justera-lank |
| `output/kartlaggning_384/fore_dator_jotul_f305.png` | Jotul F 305 LL | 7 kW · 79 % · 323 °C · 143 kg (tillverkarens uppgift) · EN 16510-2-1:2022 · CPR-F305-04082025 — **ingen rokrorsrad** | HELT dold (register har riktig varde, ingen flagga/alternativ) |
| `output/kartlaggning_384/fore_dator_contura_i51.png` | Contura i51 | 8 kW · 80 % · 334 °C (ingen vikt-rad eftersom specs saknar vikt_kg, se nedan) · EN 16510-2-1:2022 · Ci51-CPR-251015 — **ingen rokrorsrad** | synlig, segment-knappar 100/150/200/Annat tomma (registret saknar varde) |
| `output/kartlaggning_384/fore_iphone_contura510.png` | 510 Style | samma | samma |
| `output/kartlaggning_384/fore_iphone_jotul_f305.png` | F 305 LL | samma | dold |
| `output/kartlaggning_384/fore_iphone_contura_i51.png` | i51 | samma | synlig (segment-knappar) |

Bilderna oppnade med Read och verifierade visuellt. Dokumentet
`output/kartlaggning_384/bilder.py` skrevs ocks\u00e5 ut sessionens
infonotis per modell till stdout for bekraftelse av `wrap_visible` och
`forifylld_text` (loggat i `logs/k.log`).

Status: OK.

## IE5 — testfiler i tests/ som laser nuvarande beteende

Grep efter `eld-rokror`, `rokror_diameter_mm`, `anslutningsstos`,
`Justera`, `R\u00f6kr\u00f6rsdiameter`, `eld-rokror-forifylld`,
`eld-rokror-seg`, `eld-rokror-wrap`, `eld-rok-hint` i `tests/` samt
`scripts/e2e_prod.py`. Kategori a = provar UI som forsvinner;
kategori b = provar text/synlighet/antal; kategori c = beror inte.

| Fil | Rad(er) | Typ | Vad som maste andras |
|-----|---------|-----|----------------------|
| tests/test_rokror_stos150_282.py | 51, 145-170, 214-215, 238-239, 253-257, 292-328, 348, 391 | a + b | Hela filen prover forifylld-raden, Justera, text "(anslutningsstos 150 mm utv\u00e4ndigt enligt tillverkaren)" och att `rokror_diameter_mm=150` skickas fran registret. Nar sektionen tas bort och Contura-150 blir riktig uppgift: hela filen ersatts av en test som bevisar att 510 Style visar "R\u00f6kr\u00f6rsdiameter 150 mm" i faktarutan och att inget rokror-falt finns i UI, samt att API fortfarande tar emot `rokror_diameter_mm` som Form-falt. |
| tests/test_rokror_forifyllning_211.py | 5, 7, 64-89, 143-234 | a + b | API-del (`get_eldstad_modeller` returnerar fortfarande `rokror_diameter_mm` och `rokror_diameter_mm_kalla`) behalls; UI-del (forifylld + Justera) tas bort/ersatts av faktaruta-test. |
| tests/test_stosledtext_219.py | 4, 88, 109-166 | a + b | UI-del provar text + synlighet av forifylld-raden. Hela filen tas bort nar sektionen tas bort. |
| tests/test_rokror_alternativ_297.py | 12, 155-214 | a + b | Provar forifylld-rad/Justera/segment for `rokror_alternativ_mm`-fallet. Fallet ar sallsynt i registret (bara `anslutningsalternativ`-flaggan — far ej riktigt varde av Contura-beskedet). Behalls som UI-test for de kvarvarande "utan varde"-modellerna (eller skippas om beslutet blir att satta vardet via register). |
| tests/test_rokror_0188_353.py | 4-6, 124, 166-192 | a | API-del (0160 utan varde → 400, 0188 utan varde → 200) ar kritisk — behalls. UI-del (wrap synlig/dold per kommun) behalls men ventas nu pa "nar register saknar varde" i stallet for "nar register har endast_ytter-flagga". |
| tests/test_ordning_steg3_284.py | 43-50, 53, 161, 164, 218, 240 | a + b | Provar HTML-ordning av `eld-rokror-wrap` relativt andra sektioner och att `rokror_diameter_mm=150` skickas. Ordningstest andras eller tas bort nar sektionen doljs i 48 Contura-fallet. |
| tests/test_max_justeringar_273.py | 5, 51, 60-85 | c + a | Provar 273:s regel ("`_eldKundflodeShow('eld-rokror-wrap', visa)`-anrop finns"). Nar logiken andras (visa bara nar saknar varde) uppdateras testet. |
| tests/test_kundflode_falt.py | 18, 30, 69 | c | Provar att `eld-rokror-wrap` finns i listan over falt som kundflode-logiken rorr. Behalls (sektionen finns kvar tekniskt, bara dold oftare). |
| tests/test_frontend_kontrakt.py | 49, 51, 55, 57 | b | Provar att `eld-rokror-diam-badge` och `eld-rokror-diam-err` finns i HTML. Behalls — badgen/felmeddelandet finns kvar nar sektionen behovs. |
| tests/test_frontend_eldstad_behavior.py | 159, 161-169, 657 | a | Klickar segment-knappar och laser `eld-rokror-diam`. Behalls for modeller utan varde; test for 48 Contura kan skippas. |
| tests/test_karta_steg1_354.py | 305 | a | Satter `document.getElementById('eld-rokror-diam').value = '150'` i manuell lage. Behalls (manuell lage behaller sektionen). |
| tests/test_eldstad_produkt_id.py | 60, 191, 353, 387, 415 | b | API-tester som kontrollerar att `rokror_diameter_mm` far korrekt varde fran registret. Behalls. |
| tests/test_eldstad_bristlista.py | 60, 173, 194, 218, 246, 701 | b | Oberort (bristlistan anvander `rokror_diameter_mm` for att saga om data saknas). |
| tests/test_produkter_api.py | 70, 79, 113, 208, 244, 250, 332 | b | Kontrollerar API-returvardet. Oberort. |
| tests/test_etjanst.py | n/a (falt_id for 0115/0117/0188) | c | Etjansternas falt kraver ej rokror. Oberort. |
| tests/test_montor_tilluft.py | 34 | b | Oberort. |
| tests/test_fasad_api134.py | 22 | b | Oberort. |
| tests/test_fasad_bild_pdf.py | 72 | b | Oberort. |
| tests/test_sparr_saknad_m2m3.py | 157 | b | Oberort. |
| tests/test_produktdata.py | 11, 71 | b | validate_produktdata-regel 80-350 mm. Oberort. |
| tests/test_admin.py, test_admin_*.py | manga | b | Admin-flow-tester. Oberort. |
| tests/test_anvisning.py, test_anvisning_godkann.py, test_backfill_anvisning.py, test_klassificering.py, test_parser_rokgas.py, test_stada_modellnamn.py, test_status_kriterier.py, test_verifiera_premodul.py, test_kvalitet_dop.py | manga | b | Parser/registerdatatester. Oberort. |
| tests/test_skriv_rokror_210.py, test_skriv_rokror_214.py | n/a | c | Historiska deploy-script-tester. Oberort. |
| scripts/e2e_prod.py | 246-251 | a | Klickar `#eld-rokror-seg .seg-btn[data-value='150']`. Nar sektionen doljs for Contura i8 ska klicket tas bort; alternativt behalls, skriptet valjer en annan modell, eller valjer en kommun som visar sektionen. |

Status: OK.

## Forslag pa byggsessioner (varje \u2264 5 beteckningar + Tillatna testandringar-rad)

### Session 385 — Data: Contura-150 blir riktig uppgift (ingen UI-andring)

1. JA — baslinje (HEAD, origin/main, pilotklart, server).
2. JB — SELECT per urval A (48) och B (Contura utan varde dar stos=150). Redovisa lista per modell + id.
3. JC — `scripts/skriv_rokror_384.py --dry-run` → visar antalet skrivningar per urval. Avvakta Max OK.
4. JD — `scripts/skriv_rokror_384.py --apply --bekrafta N` (N = A + B). Logg per rad.
5. JE — kontroll + avslut (SELECT efter, `scripts/kontrollera_integritet.py` 0 fel, commit, push, server stop, granska).

Tillatna testandringar: tests/test_skriv_rokror_384.py (ny fil).

### Session 386 — Faktaruta och sektionen bort (UI-andring, ingen DB)

1. KA — baslinje.
2. KB — lagg till rokror-rad i `eldByggMattRuta` (`static/js/eldstad.js` ca rad 3160) analogt med vikt-raden. Bilder EFTER av faktarutan (0160, dator + iPhone, med Contura 510 Style, Jotul F 305 LL, Contura i51, Schiedel Fornax).
3. KC — nollstalla logiken for `eld-rokror-forifylld`/`eldRokrorForifyll`/`eldRokrorVisaJustera`/`eld-rok-hint` nar vardet ar riktigt; behalla segment-knappar + input + validering for modeller utan varde + manuellt lage.
4. KD — tester: ersatta UI-pastaenden i tests/test_rokror_stos150_282.py, tests/test_rokror_forifyllning_211.py, tests/test_stosledtext_219.py, tests/test_rokror_alternativ_297.py, tests/test_ordning_steg3_284.py, tests/test_max_justeringar_273.py, tests/test_rokror_0188_353.py med UI-regel "sektionen visas bara nar vardet saknas". API-pastaenden lamnas ororade.
5. KE — hela sviten mot lokal server, commit, push, server stop, granska.

Tillatna testandringar: tests/test_rokror_stos150_282.py, tests/test_rokror_forifyllning_211.py, tests/test_stosledtext_219.py, tests/test_rokror_alternativ_297.py, tests/test_ordning_steg3_284.py, tests/test_max_justeringar_273.py, tests/test_rokror_0188_353.py, tests/test_frontend_eldstad_behavior.py, tests/test_faktaruta_rokror_386.py (ny fil).

### Session 387 — Deploy av 385 och 386

1. LA — baslinje + genomgang av kommande deploy.
2. LB — svit, DEPLOY_GODKAND efter Max OK.
3. LC — deploy.
4. LD — kontroll i produktion (0160, 0188, 0162).
5. LE — avslut.

Tillatna testandringar: inga.

Status: OK.
