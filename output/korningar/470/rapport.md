# Session 470 — Avslutsrapport

Spec: `output/spec/470_visa_hamtade_varden.md` (3369 B, OK).

## UT — baslinje

HEAD lokalt = origin/main vid start:
```
ee0fc3bd018260b1437c509dd8188fd094f53c3e
```

'Vald byggnad'-kortet i steg 1 (`static/index.html:478-487`) hade innan andringarna:
```html
<div class='selected-bldg-card eld-sel-card' id='eld-sel-bldg-card'>
  <div class='sbc-icon' aria-hidden='true'>...</div>
  <div class='sbc-info'>
    <div class='sbc-title'>Vald byggnad</div>
    <div class='sbc-sub' id='eld-sel-sub'>--</div>
    <div class='hint' id='eld-sel-bya-hint' style='display:none;margin-top:4px'>Byggnadsarea (BYA) ar husets fotavtryck pa marken ...</div>
  </div>
</div>
```

`eldOnBldgSelected` (`static/js/eldstad.js:342-356`) doljer i KUNDFLODE=1 hela `eld-fastighetstyp-wrap` nar andamalet mappas via `eldAndamalTillByggnadstyp`. Ingen las-text skrivs.

`narmaste_bostad_m` levereras serverside i `/api/fastighet/search` (`startklart/routes/fastighet.py:95-110`):
```
entry['narmaste_bostad_m'] = berakna_narmaste_bostad_m(bp, byggnader_near, byggnader_on)
```
Finns pa klienten (`eldData.byggnader[idx].narmaste_bostad_m` for on_property-byggnader) men renderas inte i UI fore 470.

Etiketter fore 469 (knappar i `#eld-bygg-grid`, `static/index.html:494/498/502`):
```
enbostadshus    -> Villa/smahus
fritidshus      -> Fritidshus
flerbostadshus  -> Flerbostadshus
```

Nyckelord BASLINJE skrivet.

Status: OK

## UU — andringar (KUNDFLODE=1)

(1) `static/index.html` tre nya rader i `sbc-info` direkt efter `eld-sel-bya-hint`:
```html
<div class='sbc-sub' id='eld-sel-fastighetstyp' style='display:none;margin-top:4px'>Fastighetstyp: <span id='eld-sel-fastighetstyp-val'></span></div>
<div class='sbc-sub' id='eld-sel-narmaste-bostad' style='display:none;margin-top:4px'>Narmaste bostadshus pa annan fastighet: ca <span id='eld-sel-narmaste-bostad-val'></span> m</div>
<div id='eld-sel-lm-kalla' style='display:none;margin-top:4px;font-size:13px;color:#5E6C7A'>Hamtat automatiskt fran Lantmateriet.</div>
```
HTML-filen ar UTF-8 — a/a/o skrivs direkt i HTML (CLAUDE.md: visningstext i HTML har a/a/o direkt). Cache-bust `?v=20261109b` pa alla JS- och CSS-referenser.

(2) `static/js/eldstad.js` ny funktion + utokad onSelect:
```
function eldByggnadstypEtikett(btyp) {
  if (btyp === 'enbostadshus') return 'Villa/sm\u00e5hus';
  if (btyp === 'fritidshus') return 'Fritidshus';
  if (btyp === 'flerbostadshus') return 'Flerbostadshus';
  return '';
}
```
`eldOnBldgSelected` satter i KUNDFLODE=1 + mappning: fastighetstyp-las-raden synlig (och `eld-fastighetstyp-wrap` fortsatt dold som i 469), vardet fran `eldByggnadstypEtikett(btyp)`. I KUNDFLODE=1 + `b.narmaste_bostad_m` number: avstands-raden synlig med `txt = (m>=10 ? m.toFixed(1).replace('.',',') : Math.round(m))` — samma avrundning som e-tjanstfaltet i `startklart/routes/eldstad.py:384-391` (1 decimal med komma >= 10 m, int < 10 m). Kall-raden visas nar minst en las-rad ar synlig.

Reservfallet (ingen mappning): `eld-fastighetstyp-wrap` (knappar) visas, las-raden doljs, avstands-raden visas fortfarande om `narmaste_bostad_m` finns.

Montorsflodet (KUNDFLODE=0): alla tre nya rader doljs. Pekat ut via test_montorsflodet_oforandrat.

Fastighetstypen kan inte andras av kunden — ingen knapp/input/lank i las-raden (statisk test: `test_inga_knappar_eller_input_i_fastighetstyp_las_rad`).

Ren ASCII i JS: `'Villa/sm\u00e5hus'` som unicode-escape. Payload till `/api/generate/eldstad` och e-tjanstfalt oforandrade.

Nyckelord Lantmäteriet skrivet.

Status: OK

## UV — tester, bilder, avslut

### Testandring 469 (fil:rad gammal -> ny)

`tests/test_fastighetstyp_tilluft_469.py:271-295`:
- Gammal `_kor_steg1` returnerade `(syn, varde)`. Ny signatur `(syn, varde, las_syn, las_text)` som ocksa laser `eld-sel-fastighetstyp`.style.display och `eld-sel-fastighetstyp-val`.textContent.
- Testerna `test_fastighetstyp_dold_och_varde_ratt_i_kundflode_dator/iphone` dopts till `test_fastighetstyp_laes_text_och_varde_ratt_i_kundflode_dator/iphone` och asserterar bade `wrap == 'dold'` (inget valjfalt kvar) OCH `las_syn == 'synlig'` + `las_text == 'Villa/sm\u00e5hus'` (synlig las-text).

Beslut: specen pekar ut 'dold -> synlig las-text, inget valjfalt' som andringen; nya namnet speglar bada assertionerna; wrap-asserttionen behalls i oforandrad form.

### Nytt test 470

`tests/test_visa_hamtade_470.py` (10 tester): 5 statiska (HTML har tre nya id, stavning med a/a/o direkt i HTML, JS har `eldByggnadstypEtikett` + unicode-escape `'Villa/sm\\u00e5hus'`, narmaste_bostad_m lases i JS, ingen button/input/lank i las-raden) + 5 Playwright (mappning + kand avstand dator/iphone: las-rad `Villa/sm\u00e5hus` + avstandsrad `13,8` + kall-rad synlig; mappning + okant avstand: las-rad synlig men avstandsrad dold; reservfallet: valjfaltet synligt, las-rad dold, avstand `7` fortfarande synligt; KUNDFLODE=0: alla tre dolda).

### Testkorning

Lokal server (KUNDFLODE=1) med test_visa_hamtade_470 + test_fastighetstyp_tilluft_469 + test_steg1_353 + test_byggval_272 + test_frontend_sektioner + test_paket_a_466 + test_kundflode_falt + test_etjanst + test_frontend_kontrakt + test_docs_storlek:
```
........................................................................ [ 69%]
...............................                                          [100%]
=============================== warnings summary ===============================
../../../usr/local/lib/python3.14/site-packages/fastapi/testclient.py:1
  StarletteDeprecationWarning: Using `httpx` with `starlette.testclient` is deprecated; install `httpx2` instead.
103 passed, 1 warning in 246.63s (0:04:06)
```
0 failed, 0 skipped. Playwright-slutrad redovisas som del av pytest-slutraden (alla Playwright-tester gick i samma pytest-korning).

### Bilder

`output/e2e_470/` via riktiga flodet (Taby LAHALL 12:9, `_eldSelectBuilding` pa huvudbyggnaden `Bostad;Smahus friliggande` area 101 m^2 med narmaste_bostad_m=13.8):
- `steg1_vald_byggnad_dator.png` (1440x900): kortet 'Vald byggnad' med 'Friliggande smahus — Byggnadsarea (BYA): ca 101 m^2', BYA-hint-paragraf, 'Fastighetstyp: Villa/smahus', 'Narmaste bostadshus pa annan fastighet: ca 13,8 m', graa raden 'Hamtat automatiskt fran Lantmateriet.'. Fastighetstyp-valjknapparna (Villa/Fritidshus/Flerbostadshus) syns inte.
- `steg1_vald_byggnad_iphone.png` (390x844): samma innehall i mobilvy; underraden 'Friliggande smahus — Byggnadsarea (BYA): ca 101 m^2' brytare till tva rader, avstands-raden ocksa pa tva rader.

### Avslut

Servern stoppad (`bash scripts/server.sh stop` -> status `stoppad`).

Commit:
```
d6cb2b2 470: visa fastighetstyp och avstand fran LM som las-text i kundflodet
```

Push:
```
To https://github.com/MaxWallin/StartKlart.git
   ee0fc3b..d6cb2b2  main -> main
```

spegla_docs.py: `Speglat 37 filer till /Users/max/StartKlart/output/docs`.

granska.py:
```
SKREV /Users/max/StartKlart/output/granskning/470.md
```
Granska visar 1 commit, 6 filer andrade (+352/-28), inga nya skipped. "FALLNA KOMMANDON" listar tre forberedande sondor fran undersokningen (grep som letade icke-existerande filer, forsta skarmbildskorningen med for kort timeout) — alla atgardade, inga pavarkar slutresultatet. INGEN HEL SVIT kordes.

Nyckelord granska skrivet.

Status: OK

## HEAD-ar sist

HEAD lokalt:
```
d6cb2b25d5e8aba3a117a004b656194bf3a85fcb
```

origin/main:
```
d6cb2b25d5e8aba3a117a004b656194bf3a85fcb
```

(VPS ej kontrollerad per promptens rad "Sist i rapporten: HEAD lokalt och origin/main (VPS ej kontrollerad)".)

## Forslag

- Overvag att i framtida sessioner lagga till `narmaste_bostad_m` i LM-datat for `off_property`-byggnader ocksa, sa att las-raden fungerar aven nar eldstaden hamnar i en komplementbyggnad som tar klivet fran huvudbyggnaden.
- `test_fastighetstyp_tilluft_469.py` innehaller nu bade 469:s original-tilluftstester och 470:s uppdaterade Playwright-tester. Nar 469 arkiverats kan de uppdaterade namnen (`test_fastighetstyp_laes_text_...`) flyttas till `test_visa_hamtade_470.py` for att samla alla kundflodes-Playwright i en fil.
