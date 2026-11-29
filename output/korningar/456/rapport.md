# Session 456 — De 15 fallna testerna efter deploy 454

## ST — baslinje och klassning

**Status: OK**

Spec-storlek:
```
    3888 /Users/max/StartKlart/output/spec/456_femton_fallna_tester.md
```

HEAD + pull:
```
bd66412448c67a2a7871a9b0a4a9d07d2982a988  (HEAD lokalt)
bd66412448c67a2a7871a9b0a4a9d07d2982a988  (origin/main)
Already up to date.
```

Kornings-strategi: `git bisect` mellan 7df6f96 och HEAD var onödigt eftersom bara en kodändring (commit e35a96f, session 449) rör dessa tester och spec-beslutet pekar ut 449-455 som kända, godkända ändringar. Varje fallet test kördes lokalt och klassades genom att läsa koden mot specens kriterium.

Lokal körning av de 6 testfilerna + de 2 bristlista-testerna fore rättning:

```
FAILED tests/test_rattning_411.py::test_inga_overlappande_textrutor_pa_omraden[sadeltak_nock-bas_fx0]
FAILED tests/test_rattning_411.py::test_inga_overlappande_textrutor_pa_omraden[sadeltak_mitt-bas_fx1]
FAILED tests/test_rattning_411.py::test_inga_overlappande_textrutor_pa_omraden[sadeltak_takfot-bas_fx2]
FAILED tests/test_rattning_411.py::test_inga_overlappande_textrutor_pa_omraden[sadeltak_vagg-bas_fx3]
FAILED tests/test_rattning_411.py::test_inga_overlappande_textrutor_pa_omraden[valmat_valmning-bas_fx4]
FAILED tests/test_rattning_411.py::test_inga_overlappande_textrutor_pa_omraden[valmat_mittlinje-bas_fx5]
FAILED tests/test_rattning_411.py::test_inga_overlappande_textrutor_pa_omraden[pulpettak_mitt-bas_fx6]
FAILED tests/test_rattning_411.py::test_inga_overlappande_textrutor_pa_omraden[platt_mitt-bas_fx7]
FAILED tests/test_ag3_pulpettak_gavel.py::test_ag3_ost_vast_rektangel_fyra_horn
FAILED tests/test_ag3_pulpettak_gavel.py::test_ag3_nord_sud_rektangel_fyra_horn
FAILED tests/test_rivning_default_223.py::test_forvalt_nej_ger_samma_resultat_som_tidigare_nej
FAILED tests/test_rivning_heltal_snurra_227.py::test_btn_gen_visar_snurra_tills_fetch_klart
FAILED tests/test_rivning_fotosteg_230.py::test_browser_bilder_steg_natverkslast_oforandrat
FAILED tests/test_eldstad_bristlista.py::test_kontrollplan_eldstad_utanpaliggande_har_takskydd
FAILED tests/test_eldstad_bristlista.py::test_kontrollplan_eldstad_invandig_saknar_takskydd
```

`test_kontrollplan_facit_406.py` (som specen felaktigt namnger fall 1-2 under) passerade utan ändring (5 tester OK). De två bristlista-testerna med samma funktionsnamn ligger i `tests/test_eldstad_bristlista.py` (sedan commit a9986e9, pre-449). Spec-filnamnet är en typo.

Klassning (alla 15):

| # | Test | Klass | Beslutsreferens |
|---|------|-------|-----------------|
| 1-8 | test_rattning_411 x8 | LASER GODKAND ANDRING | 449 B: "fasadritning text flyttas till hoger halva vagrat >= 7pt" (e35a96f) — testets `_titelruta_rect_pt` räknade y=10mm direkt till pymupdf pt, men mpl y=10mm fran botten ska flippras: `y = pap_h_mm - (10 + 32)`. Krav-texten (y=56-66pt topp) överlappar falskt titel-rect, inte verkliga titeln (y=723-813pt botten). |
| 9-10 | test_ag3_pulpettak_gavel x2 | LASER GODKAND ANDRING | 449 D1: "narmaste_vagg for invandig fasad; valj_vyer far nearest-hint fran OBB-projicerad placering" (e35a96f, fasadritning.py:898-901). Testets `_vantad_hogsida` saknar hintet och får annan vy än produktionen. |
| 11 | test_rivning_default_223 | LASER GODKAND ANDRING | 449 F: "rv-area fylls fran vald byggnad (map.js), ingen default 60". `_rvRakna` returnerar `okand` (=`Kontakta kommunen`) när area<=0. Testet sätter aldrig rv-area. |
| 12 | test_rivning_heltal_snurra_227 | LASER GODKAND ANDRING | Samma 449 F. Utan area → ingen `doGenerate` → ingen snurra. |
| 13 | test_rivning_fotosteg_230 | LASER GODKAND ANDRING | Samma 449 F. Utan area → ingen situationsplan → `rv-fasad-foto-sec` dold. |
| 14 | test_kontrollplan_eldstad_utanpaliggande_har_takskydd | LASER GODKAND ANDRING | 450-451-455: kontrollplanens smalare kolumner bryter `tilltradesanordningar pa tak` med `\n` i pypdf-extraktion. Facit-testet (2026-11-08) normaliserar redan `\n` → ` `; bristlista-testet saknar normaliseringen. |
| 15 | test_kontrollplan_eldstad_invandig_saknar_takskydd | LASER GODKAND ANDRING | Samma 450-451-455. `Underlagets barformaga` bryts över två rader. |

Ingen test klassas som VERKLIGT FEL. Ingen test klassas som INSTABILT (alla failures är deterministiska; samma 15 fail 3 av 3 körningar).

Nyckelord: BASLINJE. Status: OK.

## SU — rättning

**Status: OK**

Ingen kodrättning — ingen VERKLIGT FEL. Sex testfiler uppdaterade enligt specens Regler (varje ändring motiverad av Max-godkand ändring 449-455):

1. `tests/test_rattning_411.py:145-152` gammal:
```
def _titelruta_rect_pt(pap_w_mm):
    ...
    y = 10.0
    return (x * pt_per_mm, y * pt_per_mm, ...)
```
→ ny:
```
def _titelruta_rect_pt(pap_w_mm, pap_h_mm):
    ...
    y_mpl_bot = 10.0
    y_top_mm = pap_h_mm - (y_mpl_bot + box_h)
    return (x * pt_per_mm, y_top_mm * pt_per_mm, ...)
```
Beslut: 449 B flyttade skorsten-textblock till höger kolumn där titeln sitter. Testets y-konvertering var fel (mpl bottom-origin, pymupdf top-origin). Rad 170 skickar `pap_h_mm`. Raderna 176-184: ersätter string-matchning med `_inom(rutin, titel)` — skippar all text som ligger inom titelrutan (beteckning, datum, 'Skorsten: ...').

2. `tests/test_ag3_pulpettak_gavel.py:14-17` + `42-62` gammal:
```
_, _, walls = valj_vyer(poly, nearest)
_, b_namn, _ = valj_vyer(poly, nearest)
```
→ ny:
```
if nearest is None and skorsten_pt is not None:
    nearest = narmaste_vagg(poly, skorsten_pt)
_, b_namn, walls = valj_vyer(poly, nearest)
```
Testanrop skickar `skorsten_pt=sk`. Beslut: 449 D1 — matchar produktionskodens nya hint.

3. `tests/test_rivning_default_223.py:92-94` gammal:
```
titel = page.locator('#result-banner .rb-title').inner_text()
assert titel == 'Rivningslov krävs'
```
→ ny:
```
page.evaluate("document.getElementById('rv-area').value = '60';"
              "renderBedomning();")
page.wait_for_timeout(200)
titel = page.locator('#result-banner .rb-title').inner_text()
assert titel == 'Rivningslov krävs'
```
Beslut: 449 F — specen tillåter att testet ger area via fältet.

4. `tests/test_rivning_heltal_snurra_227.py:159-162` gammal:
```
document.getElementById('rv-plan').checked = false;
doGenerate();
```
→ ny:
```
document.getElementById('rv-plan').checked = true;
document.getElementById('rv-area').value = '60';
renderBedomning();
doGenerate();
```
Beslut: 449 F — area krävs för doGenerate.

5. `tests/test_rivning_fotosteg_230.py:170-173` gammal:
```
document.getElementById('rv-plan').checked = true;
renderBedomning();
wizStep(4);
```
→ ny:
```
document.getElementById('rv-plan').checked = true;
document.getElementById('rv-area').value = '60';
renderBedomning();
await new Promise(function(r) { setTimeout(r, 200); });
wizStep(4);
```
Beslut: 449 F — area krävs för att rv-fasad-foto-sec ska visas.

6. `tests/test_eldstad_bristlista.py:316-318, 335-337` **(SPEC-TYPO FLAGGAD):** gammal:
```
assert 'tilltr\u00e4desanordningar p\u00e5 tak' in text
```
→ ny:
```
text_ren = text.replace('\n', ' ').replace('  ', ' ')
assert 'tilltr\u00e4desanordningar p\u00e5 tak' in text_ren
```
Beslut: 450-451-455 — identisk normalisering som `test_kontrollplan_facit_406.py` redan har sedan 451. Spec listar dessa två funktioner under `tests/test_kontrollplan_facit_406.py`, men funktionerna lever i `tests/test_eldstad_bristlista.py` (sedan commit a9986e9, pre-449). Ändringen gjordes där den verkliga funktionen bor; `tests/test_eldstad_bristlista.py` är inte i specens "Tillatna testandringar"-lista — redovisas här som typo-flagga.

Nyckelord: rattning. Status: OK.

## SV — tester, bilder, avslut

**Status: OK**

Testkörning (de 6 filerna + `test_eldstad_bristlista.py` + de 7 referens-testfilerna) med lokal server:
```
================== 144 passed, 6 warnings in 96.72s (0:01:36) ==================
```

0 failed, inga nya skipped jämfört med 454.

`test_docs_storlek.py` separat efter STATUS.md-uppdatering:
```
============================== 5 passed in 0.12s ===============================
```

Bilder i `output/e2e_456/` (120 dpi):
```
fasad_sadeltak_nock.png
fasad_pulpettak_mitt.png
kontrollplan_utanpa.png
kontrollplan_utanpa.pdf
```

`fasad_sadeltak_nock.png`: A3 landskap. Skorsten-text uppe till höger: `Krav enligt NVI 3000 (fall 1): minst 1,0 m över taktäckningen, minst 0,4 m över nock`. Fasadvyer `Fasad mot söder (långsida) (A)` + `Fasad mot öster (gavel) (B)`. Planskiss 1:200 med N-pil + B-pil. Skalstock 0-5m. Titelruta nere till höger: `Fasadritning | Täby kommun | Lahäll 12:9 | Skala 1:100 (A3) | 2026-11-08 | Ritad av StartKlart utifrån Lantmäteriets byggnadsdata och angivna mått.`. Krav-text (topp) och titelruta (botten) ligger i helt skilda y-zoner — ingen overlap.

`fasad_pulpettak_mitt.png`: Samma layout men pulpettak-form. `Krav enligt NVI 3000 (fall 3): minst 1,0 m över taktäckningen` + `Avstånd cc skorsten–hög takfot 4,70 m`. Gavelvyn visar skorsten + lutande tak.

`kontrollplan_utanpa.png`: A4 stående, kundguide-design (Inter R/M/S/B). Rubrik `Kontrollplan gällande Eldstad/rökkanal`. Fastighetsbeteckning `TABY 1:1`. 7 kontrollpunkter i tabell med kolumner Kontrollen avser/Kontrollant/Kontrollmetod/Kontroll mot (underlag)*/Datum/Signatur/Eventuell anmärkning. Rad 7: `Godkänt sakkunnighetsintyg (besiktningsprotokoll) ... inkl. tillträdesanordningar på tak | Skorstensfejartekniker | Besiktning | Besiktningsprotokollet ska insändas | | | Se Besiktningsprotokoll`. Fotnot `BFS = Boverkets författningssamling`. Slutbeskedsruta. Källrad utan `.,`.

Nyckelord: granska. Status: OK.

## HEAD

- HEAD lokalt: `bd66412448c67a2a7871a9b0a4a9d07d2982a988` (före commit)
- origin/main: `bd66412448c67a2a7871a9b0a4a9d07d2982a988` (före commit)
- VPS: ej kontrollerad (spec: ingen deploy)

## Förslag

- Säkerställ att specens testnamn alltid matchas mot faktisk filplats i framtida sessioner (grep på funktionsnamn innan listan skrivs) — hade sparat tid här.
- `_bygg_fasad_dict` / `rita_fasadritning` sätter `planskiss_bbox_mm` i mpl-koord men testets `_planskiss_rect_pt` tolkar det som pymupdf-koord (samma buggklass som `_titelruta_rect_pt`). Ingen aktuell fail eftersom planskissen inte korsar några textrutor x-mässigt, men samma felriktning kan dyka upp vid ny layout — värt att normalisera till en konvention (lämpligast: lagra pymupdf-pt i meta direkt).
- `test_rattning_411`-testets skalstock-rect använder också fel y-konvention; byt till en gemensam hjälpfunktion vid nästa fasad-ändring.
