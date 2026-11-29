# Session 521 — Kartläggning: konstruktionshandling i kundflödet

Spec: output/spec/521_kartlagg_konstruktionshandling.md (2562 bytes, verifierat).
Nyckelord: ACW=konstruktionshandling, ACX=522.

## ACW — nulage

Status: OK

### (1) Uppladdningsfält i kundflödet (steg 2)

HTML `static/index.html:910-917` — sektion `eld-konstruktionshandling-sec`, default dold:

```
910:      <!-- Konstruktionshandling: synlig vid utanpåliggande eller tung eldstad -->
911:      <div class='wiz-card' id='eld-konstruktionshandling-sec' style='display:none'>
912:        <div class='field'>
913:          <label>Konstruktionshandling <span class='req'>*</span></label>
914:          <input id='eld-konstruktionshandling' type='file' accept='application/pdf'>
915:          <div class='field-hint' id='eld-kh-hint'>Krävs vid utanpåliggande skorsten, när eldstaden väger mer än 400 kg eller när en kakelugn eller annan värmelagrande eldstad saknar viktuppgift</div>
```

Hint-text skrivs om dynamiskt i `static/js/eldstad.js:3352-3355` ur `/api/produkter/eldstad/varumarken` (`tung_eldstad_kg`).

Visa/dölj `static/js/eldstad.js:463-484`:

```
463:function eldUpdateKonstruktionshandling() {
464:  var sec = document.getElementById('eld-konstruktionshandling-sec');
466:  var rokkanalEl = document.querySelector('input[name="rokkanal"]:checked');
467:  var rokkanal = rokkanalEl ? rokkanalEl.value : 'befintlig';
468:  var utan = rokkanal === 'utanpaliggande';
470:  var pid = document.getElementById('eld-produkt-id').value;
471:  if (pid) {
473:    var mod = (idx !== '') ? ELD_MODELLER[parseInt(idx, 10)] : null;
474:    tung = mod ? mod.tung_eldstad : false;
475:  } else {
478:      var vikt = parseFloat(viktel.value);
479:      if (isNaN(vikt)) { tung = false; }
480:      else { tung = vikt > (ELD_TUNG_ELDSTAD_KG || 400); }
483:  sec.style.display = (utan || tung) ? '' : 'none';
```

Anropas från `eldUpdateRokkanal` (:457), `eldViktBlur` (:488), `eldReset` (:3330), `eldBrandSelect` (:3391), `eldModChange` (:3439), `eldManualMode` (:3583). `oninput='eldUpdateKonstruktionshandling()'` på `eld-vikt` (`static/index.html:622`).

**Obligatorisk?** Visuellt med `<span class='req'>*</span>`, men ingen JS-validering blockerar `Nästa/Handlingar`. Filen läses i `_eldByggGenFd` (`static/js/eldstad.js:2801-2803`) och i generate-POST (`:2063-2065`). Går vidare utan uppladdning — servern lägger in warning i stället.

**Skillnad KUNDFLODE=1/0:** Sektionen är densamma; ingen grenpunkt på `_KUNDFLODE` runt sektion eller `eldUpdateKonstruktionshandling`. Kundflödet (KUNDFLODE=1) hoppar bara till steg 5 i stället för steg 4 efter generate (`static/js/eldstad.js:2145`).

### (2) Server: regel och blockering

Resolver `startklart/actions/resolver.py:142-146`:

```
142:        if tung_eldstad or rokkanal_typ == 'utanpaliggande':
143:            if 'konstruktionshandling' in optional:
144:                optional.remove('konstruktionshandling')
145:            if 'konstruktionshandling' not in documents:
146:                documents.append('konstruktionshandling')
```

Tröskel 400 kg definieras i `startklart/rules/produktdata.py:3,7-12`:

```
3:TUNG_ELDSTAD_KG = 400.0
7:def tung_eldstad_for(vikt_kg, en_standard=None):
8:    if vikt_kg is not None:
9:        return vikt_kg > TUNG_ELDSTAD_KG
10:    if en_standard and str(en_standard).strip().startswith('EN 15250'):
11:        return True
12:    return False
```

Ingen regelfil i `data/regler/` eller `docs/regler/kallor/` sätter tröskeln — den är en kodkonstant. Dynamisk hint hämtas från `/api/produkter/eldstad/varumarken` (`startklart/routes/produkter.py:133`) som exponerar `tung_eldstad_kg`.

Route `startklart/routes/eldstad.py`:

```
513:    konstruktionshandling: Optional[UploadFile] = File(None),
759:        if konstruktionshandling is not None:
760:            _kh_bytes = konstruktionshandling.file.read()
762:                validera_uppladdning(_kh_bytes, 'Konstruktionshandling', ['pdf'])
803:        tung_eldstad = tung_eldstad_for(vikt_kg, reg_en_standard)
804:        _resolve = resolve_legal_type('eldstad', in_detaljplan_bool,
805:                                      rokkanal_typ=rokkanal_typ,
806:                                      tung_eldstad=tung_eldstad)
1053:        konstruktionshandling_behovs = tung_eldstad or rokkanal_typ == 'utanpaliggande'
1054:        if _kh_bytes is not None:
1055:            kh_path = os.path.join(proj_dir, 'konstruktionshandling.pdf')
1058:            files.append(kh_path)
1059:        elif konstruktionshandling_behovs:
1060:            msg = 'Konstruktionshandling saknas \u2014 bifoga konstruktionshandling för tung eldstad / utanpåliggande skorsten'
1061:            upload_warnings.append(msg)
1062:            extra_notes.append(msg)
1063:            _saknade_rader.append({
1064:                'nyckel': 'konstruktionshandling',
1065:                'etikett': 'Konstruktionshandling',
1066:                'niva': 'kravs',
1067:                'text': msg,
1068:            })
```

**Blockerar inte** `/api/generate/eldstad`. Saknad KH ger warning + rad i `saknade`. Dokumentet samlas upp via basnamnsmatch på `konstruktionshandling.pdf` (`startklart/routes/eldstad.py:1258-1260`).

Kundguide/mejl/resultat: `startklart/mejl/upload.py:266-323` `saknade_handlingar(...)` returnerar samma lista och används i mejlet (`startklart/routes/eldstad.py:1270-1287`), resultatsidan och guiden — samma text på alla ställen.

### (3) Sista steget: banner och Observera-ruta

Default-text i HTML `static/index.html:1092`:

```
1092:            <div id='eld-banner-konstruktion' class='hidden' style='margin-top:6px;font-size:13px;color:#b45309'>Konstruktionshandling tillkommer — eldstadens vikt är över 400 kg.</div>
```

Texten sätts efter generate i `static/js/eldstad.js:2124-2140`:

```
2124:    var hasKonstruktion = (resolveRes.documents || []).indexOf('konstruktionshandling') !== -1;
2125:    var konstrEl = document.getElementById('eld-banner-konstruktion');
2127:      if (hasKonstruktion) {
2128:        var _kText = 'Konstruktionshandling tillkommer \u2014 eldstadens vikt är över 400 kg.';
2129:        if ((resolveBody.rokkanal_typ || '') === 'utanpaliggande') {
2130:          _kText = 'Konstruktionshandling tillkommer \u2014 utanpåliggande skorsten.';
2131:        } else if (resolveBody.vikt_kg == null && resolveBody.en_standard
2132:                   && String(resolveBody.en_standard).indexOf('EN 15250') === 0) {
2133:          _kText = 'Konstruktionshandling tillkommer \u2014 eldstaden är värmelagrande (EN 15250) och vikten är okänd.';
2135:        konstrEl.textContent = _kText;
2136:        show('eld-banner-konstruktion');
2138:        hide('eld-banner-konstruktion');
```

Villkor idag: bannern visas ENBART när server-regel lagt till `konstruktionshandling` i `documents` (dvs `tung or utanpaliggande`). För eldstad utan vikt men utan EN 15250-standard eller utanpåliggande skorsten syns ingen rad.

`_eldRenderObservera` `static/js/eldstad.js:2624-2659`: renderar `genRes.warnings` som `<ul>` i `eld-warnings`. När en warning matchar `genRes.saknade` (nyckel `konstruktionshandling`) visas en `Ladda upp konstruktionshandling`-knapp (`:2644-2651`) → `_eldObsFileChange` → `_eldLaddaUppIObservera('konstruktionshandling', ...)` → POST med KH som fält. Texten i warning kommer rakt ur `startklart/routes/eldstad.py:1060` — ingen regelfil, ingen frusen lista på just den strängen. Däremot är EN 15250-text-strängen i `static/js/eldstad.js:2133` listad i `data/regler/_sparrar/kanda_forekomster.json:495-506` under mönstret `EN 1xxx` (regelgaranti-434): ändring eller tillägg som nämner "EN 15250" i nya rader utlöser test_regelgaranti_434 utan ny post.

### (4) Hur klienten vet att vikt saknas

- Registerläge: `/api/produkter/eldstad/modeller` returnerar `vikt_kg` (`startklart/routes/produkter.py:87`) och `tung_eldstad=tung_eldstad_for(vikt_kg, en_standard)`. När vikt saknas är `vikt_kg=None` (JS: `null`). Vikt-input fylls i via `eldSetReadonly('eld-vikt', mod.vikt_kg)` (`static/js/eldstad.js:3435`) — tomt när vikt saknas. Flaggan `mod.tung_eldstad` är redan beräknad server-side (True vid okänd vikt + EN 15250, annars False).
- Manuellt läge: `parseFloat(viktel.value)` → `NaN` när användaren lämnat tomt (`static/js/eldstad.js:478-479`). I `eldUpdateKonstruktionshandling` blir då `tung=false`.
- Server: `vikt_kg: Optional[float] = Form(None)` (`startklart/routes/eldstad.py:489`); tomt input → `None`.

## ACX — tester och forslag

Status: OK

### Tester som nämner `konstruktionshandling`

```
tests/test_frontend_sektioner.py
tests/test_frontend_kontrakt.py
tests/test_frontend_eldstad_behavior.py
tests/test_eldstad_bristlista.py
tests/test_konstruktionshandling_regel.py
tests/test_kh_en15250_201.py
tests/test_resolve_vikt.py
tests/test_resolver.py
tests/test_bilagor.py
tests/test_mejl_vs_guide_x2.py
tests/test_zip_i_guide_och_mejl.py
tests/test_raknare_f2.py
tests/test_resultat_fasad_m4.py
```

(a) **Uppladdningsfältet i kundflödet** (tester som bevisar att `eld-konstruktionshandling-sec` finns / visas / döljs):
- `tests/test_frontend_sektioner.py`: `test_konstruktionshandling_sec_wrapper_finns`, `test_konstruktionshandling_sec_dold_standard`, `test_eldUpdateKonstruktionshandling_finns_i_js`, `test_konstruktionshandling_dold_vid_latt_eldstad`, `test_konstruktionshandling_visas_vid_tung`, `test_konstruktionshandling_visas_vid_okand_vikt`, `test_konstruktionshandling_visas_vid_utanpaliggande`, `test_eldModChange_anropar_konstruktionshandling`, `test_eldUpdateRokkanal_anropar_konstruktionshandling`, `test_vikt_oninput_anropar_konstruktionshandling`, `test_konstruktionshandling_efter_rokkanal_fore_entrepren` — rad 64-238.
- `tests/test_frontend_kontrakt.py::test_dop_inputs_accept_pdf` (rad 37): `'eld-konstruktionshandling'` i tuple.
- `tests/test_frontend_eldstad_behavior.py`: `_kh_synlig(page)` (rad 52-55) + tester som refererar till `_kh_synlig` (rad 236, 251, 258, 265, 272, 279, 286, 293, 295, 304, 315-316, 326, 336, 343, 345).

(b) **Bannerns texter** (`eld-banner-konstruktion`, 'Konstruktionshandling tillkommer …'):
- Ingen enhetstest i `tests/` matchar `banner-konstruktion` eller `'Konstruktionshandling tillkommer'`. Texten är inte frusen i en test-assert.
- Regelgaranti-434: `data/regler/_sparrar/kanda_forekomster.json:495-506` listar `static/js/eldstad.js` rad 2032 (nu 2133) med mönster `EN 1xxx` — om EN 15250-grenen skrivs om krävs uppdaterad rad/citat_norm i `kanda_forekomster.json`.

(c) **Servervalidering**:
- `tests/test_resolver.py::test_eldstad_tung_konstruktionshandling` (rad 56-58).
- `tests/test_konstruktionshandling_regel.py`: 5 tester (rad 22-41).
- `tests/test_kh_en15250_201.py`: `test_en15250_utan_vikt_ger_konstruktionshandling`, `test_en15250_med_300_kg_ingen_konstruktionshandling`, `test_en15250_med_450_kg_ger_konstruktionshandling`, `test_en16510_utan_vikt_ingen_konstruktionshandling`, `test_utanpaliggande_ger_konstruktionshandling_oforandrat`, `test_tung_eldstad_for_hjalpare`, `test_produkter_api_kakelugn_utan_vikt_markeras_tung` (rad 28-75).
- `tests/test_resolve_vikt.py`: 5 tester (rad 26-48).
- `tests/test_eldstad_bristlista.py`: `test_tung_eldstad_utan_kh_ger_warning` (167), `test_okand_vikt_utan_kh_ger_warning` (189), `test_tung_eldstad_med_kh_upload_ingen_warning` (212), `test_c6_latt_invandig_ingen_kh_warning` (670), `test_c6_latt_utanpaliggande_kh_warning` (685), `test_c6_tung_invandig_kh_warning` (700).

(d) **Zip/mejl/guide** (konstruktionshandling som standardfil i fixturer):
- `tests/test_bilagor.py:25`, `tests/test_zip_i_guide_och_mejl.py:24`, `tests/test_mejl_vs_guide_x2.py:35-36,86,96`, `tests/test_raknare_f2.py:40`, `tests/test_resultat_fasad_m4.py:39,46` — använder `konstruktionshandling` i dokument-dict/HANDLING_ORDER. Dessa bevisar bilaga-flödet när filen finns, inte uppladdningskravet.

### Förslag till bygge 522

Ingen ändring görs i denna session. Förslag:

**1) Ta bort uppladdning i KUNDFLODE=1 (steg 2):**
- `static/index.html:910-917`: sektionen `eld-konstruktionshandling-sec` ska inte visas för kundflödet. Enklast: lämna HTML, men gör JS-grenen `_KUNDFLODE === true ? döljs alltid : nuvarande logik`. Alternativ A: wrappa i `_eldKundflodeShow('eld-konstruktionshandling-sec', false)` vid init. Alternativ B (renare): lägg till tidig retur i `eldUpdateKonstruktionshandling`:

```
if (_KUNDFLODE === true) { sec.style.display = 'none'; return; }
```

Montörsflödet (KUNDFLODE=0) blir oförändrat — testerna `test_konstruktionshandling_visas_vid_tung` m.fl. måste få en `_KUNDFLODE=false`-förutsättning i setup (JS satt till false före `eldUpdateKonstruktionshandling`).

**2) Gul påminnelse i sista steget för varje eldstad utan vikt:**
- `static/js/eldstad.js:2124-2140`: ersätt grenen som bara visar bannern när `hasKonstruktion`. Ny regel i KUNDFLODE=1:
  - Visa bannern (gul `#b45309`) om:
    - `rokkanal_typ === 'utanpaliggande'` → text 'Konstruktionshandling tillkommer \u2014 utanp\u00e5liggande skorsten.' (oförändrad)
    - annars om `tung_eldstad` känt tung (`vikt_kg > 400`) → text 'Konstruktionshandling tillkommer \u2014 eldstadens vikt \u00e4r \u00f6ver 400 kg.' (oförändrad)
    - annars om vikt saknas (`vikt_kg == null`) → ny text (gul påminnelse):
      `'Om eldstaden v\u00e4ger mer \u00e4n 400 kg m\u00e5ste du bifoga en konstruktionshandling till din ans\u00f6kan till kommunen.'`
  - Villkoret "vikt saknas" ska gälla alla eldstäder (inte bara EN 15250). Ta bort EN 15250-specialfallet eller låt det falla in i samma generella rad.
- Klienten vet att vikt saknas genom `resolveBody.vikt_kg == null` (fungerar både för register-läge med tom `mod.vikt_kg` och manuellt läge med tomt fält).

**3) Server-sida (behövs bara om kravet kvarstår i KUNDFLODE=0):**
- `startklart/routes/eldstad.py:1053-1068`: oförändrad i montörsflödet. I kundflödet (KUNDFLODE=1) där ingen uppladdning finns, behåll `konstruktionshandling_behovs` → saknade-rad (den ritar observera-raden med upload-knapp, vilket matchar att kunden kan ladda upp i sista steget).
- Resolver (`startklart/actions/resolver.py:142-146`) kan behöva utökas så att "vikt saknas"-fallet också lägger till `konstruktionshandling` i `documents` → då räcker det med nuvarande bannerlogik + en ny textgren. Men regelmässigt: nuvarande regel (sess 165, 2026-10-16) säger okänd vikt kräver INTE KH. Sprida ny regel → berör regelexpert (se nedan).

**4) Tester som får ny förväntan (exakta filer och testnamn):**
- `tests/test_frontend_sektioner.py`:
  - `test_konstruktionshandling_dold_vid_latt_eldstad`, `test_konstruktionshandling_visas_vid_tung`, `test_konstruktionshandling_visas_vid_okand_vikt`, `test_konstruktionshandling_visas_vid_utanpaliggande`, `test_eldModChange_anropar_konstruktionshandling`, `test_eldUpdateRokkanal_anropar_konstruktionshandling`, `test_vikt_oninput_anropar_konstruktionshandling` — måste explicit gälla KUNDFLODE=0, eller få nya assertioner för KUNDFLODE=1 (sek alltid dold).
  - `test_konstruktionshandling_sec_wrapper_finns`, `test_konstruktionshandling_sec_dold_standard`, `test_konstruktionshandling_efter_rokkanal_fore_entrepren` — kan behållas om wrappern finns kvar men är dold.
- `tests/test_frontend_eldstad_behavior.py`: `_kh_synlig`-tester (Playwright) behöver splittas per KUNDFLODE.
- `tests/test_frontend_kontrakt.py::test_dop_inputs_accept_pdf` — oförändrad så länge inputen finns kvar i HTML.

**5) Nya tester (522):**
- `tests/test_kh_kundflode_dold_522.py`: assertera att `eld-konstruktionshandling-sec` döljs i kundflödet oavsett rokkanal/vikt.
- `tests/test_kh_banner_522.py`: tre JS/HTML-assertioner för de tre texterna (utanpåliggande, tung >400, vikt saknas). Kontrollera att nya texten innehåller 'bifoga en konstruktionshandling till din ans\u00f6kan till kommunen' och färg `#b45309`.
- `tests/test_kh_banner_vikt_saknas_522.py` (Python-regel): för varje eldstadskombination där `vikt_kg=null` (inte bara EN 15250) och `rokkanal_typ!='utanpaliggande'`, verifiera att genRes.warnings innehåller påminnelsetexten i kundflödet.

**6) Regelgaranti och regelexpert:**
- Nya bannertexten är kundtext som rör regler (400 kg-tröskeln + plikten att bifoga vid kommunen). Enligt CLAUDE.md-regel 433 ska specen för 522 granskas av underagent `regelexpert` före kön; granskningsfil ska finnas.
- Om EN 15250-grenen tas bort/ändras: uppdatera `data/regler/_sparrar/kanda_forekomster.json:500-506` till ny rad/citat_norm för `static/js/eldstad.js` under mönstret `EN 1xxx`, annars faller `test_regelgaranti_434`.
- Regelfil behövs sannolikt inte; 400 kg-tröskeln står i kodkonstanten `TUNG_ELDSTAD_KG`. Om påminnelsen tolkas som kommunreferens krävs ingen källa i `data/regler/` (texten är en varning, inte ett lagrum). Regelexpert avgör.

## Avslut

Status: OK

Inga commits. Ingen deploy. Ingen kod, inga tester, ingen data ändrad. `scripts/granska.py --session 521 --bas f506004318d26303a739c001ae27611cacd7afd4` kvar att köra av den som sluter sessionen.

granska

## Nyckelord
ACW: konstruktionshandling
ACX: 522

## HEAD lokalt / origin/main
HEAD lokalt: `f506004318d26303a739c001ae27611cacd7afd4`
origin/main: `f506004318d26303a739c001ae27611cacd7afd4`
VPS ej kontrollerad.
