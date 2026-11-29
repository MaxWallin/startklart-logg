# dryrun_502 - NVI-DoP ur InDesign-visaren (dry-run, ingen skrivning)

Kallor: output/dop/nvi/visare/*.png (helsids-skarmbilder, 150 dpi via Chromium) +
*.ocr.txt (tesseract -l swe). Varje DoP ar 1 sida i visaren; sida_2..sida_4
blev identiska kopior (ArrowRight nollope eftersom visaren inte svarade pa
tangent) — anvand sida_1 som kalla. Rapportnummer 0402-CPR-265403, 2004-06-21
star i samtliga; "DoP-nr" nedan ar fran DoP:ens Nr-rad nar den finns.

Status 'kandidat' for alla fyra: ingen av DoP:erna anger innerdiameter — enligt
spec 'verifierad' kraver DoP-kalla OCH innerdiameter ur DoP:en (RISE-dokument
ar inte kalla har). rokror_diameter_mm = okand (kompletteras senare).

Innan skrivning kravs ocksa: (a) spara visarsidan som PDF (saknas idag; visaren
exponerar ingen nedladdningsknapp eller a[href*='.pdf']), (b) godkannande fran
Max av modell-namn ("Bastu 3000" vs DoP-rubrik "NVI 3000"), (c) kommentar om
delad DoP-nr DOPSE-T450-CPR-265403 (NVI 2000 T450 + NVI 2000 T450 Combi).

## Atgardstabell

| nr | atgard | id | varumarke | modell | fore | efter |
|---|---|---|---|---|---|---|
| 1 | ny (kandidat) | (nytt uuid) | NVI | NVI 2000 T450 | - | status='kandidat' en_standard='EN 1856-1:2009' specs(7)={"produktbeteckning": ["T450-N1-D-Vm-L50100-G50"], "g_avstand_mm_kod": "G50", "l_kod": "L50100", "material_tolkning": "tolkning saknar kalla", "max_skorstenslangd_m": "20", "kalla_produktbeteckning": "nvi/visare/nvi2000_t450_sida_1.png s.1 (indd.adobe.com/view/f7b1bd17-447d-4ea5-a31b-86428c0e6bc4)", "dop_r2_nyckel": ""} dop_nr='DOPSE-T450-CPR-265403' datum='2021-05-25' rokror_diameter_mm=okand |
| 2 | ny (kandidat) | (nytt uuid) | NVI | NVI 2000 T450 Combi | - | status='kandidat' en_standard='EN 1856-1:2009' specs(7)={"produktbeteckning": ["T450-N1-D/W-V2-L50100-G50"], "g_avstand_mm_kod": "G50", "l_kod": "L50100", "material_tolkning": "tolkning saknar kalla", "max_skorstenslangd_m": "20", "kalla_produktbeteckning": "nvi/visare/nvi2000_t450_combi_sida_1.png s.1 (indd.adobe.com/view/2715574a-d5ad-4ac2-8853-4d1fa3d4e89a)", "dop_r2_nyckel": ""} dop_nr='DOPSE-T450-CPR-265403 (DELAD med NVI 2000 T450 — flaggas)' datum='2018-03-01' rokror_diameter_mm=okand |
| 3 | ny (kandidat) | (nytt uuid) | NVI | NVI 2000 T600 | - | status='kandidat' en_standard='EN 1856-1:2009' specs(7)={"produktbeteckning": ["T600-N1-D-Vm-L50100-G50"], "g_avstand_mm_kod": "G50", "l_kod": "L50100", "material_tolkning": "tolkning saknar kalla", "max_skorstenslangd_m": "20", "kalla_produktbeteckning": "nvi/visare/nvi2000_t600_sida_1.png s.1 (indd.adobe.com/view/dc72d79d-f4a0-41f1-8a2a-848749b50ee9)", "dop_r2_nyckel": ""} dop_nr='(saknas i DoP:en — bara Rapportnummer 0402-CPR-265403)' datum='2018-03-01' rokror_diameter_mm=okand |
| 4 | ny (kandidat) | (nytt uuid) | NVI | Bastu 3000 | - | status='kandidat' en_standard='EN 1856-1:2009' specs(7)={"produktbeteckning": ["T600-N1-D-Vm-L50080-G75"], "g_avstand_mm_kod": "G75", "l_kod": "L50080", "material_tolkning": "tolkning saknar kalla", "max_skorstenslangd_m": "10", "kalla_produktbeteckning": "nvi/visare/bastu3000_sida_1.png s.1 (indd.adobe.com/view/e11b7e9e-15dc-4576-97e2-268e3d950d4f)", "dop_r2_nyckel": ""} dop_nr='(saknas i DoP:en — bara Rapportnummer 0402-CPR-265403)' datum='2026-03-30' flagga='saljs som Bastu 3000 pa nvi.se; DoP-rubrik anger NVI 3000' rokror_diameter_mm=okand |

Summa: 4 rader, alla ny+kandidat. 0 oforandrade. 0 konflikter. 0 verifierade.

## Textutdrag per DoP (ur sida_1.ocr.txt)

**NVI 2000 T450** (indd 2021-05-25, sha256(sida_1.png)=88a2d8eda13acc8d...):
> PRESTANDADEKLARATION T450
> Nr: DOPSE-T450-CPR-265403
> Produkttypens identifikationskod: Flervaggig systemskorsten av metall,
>   modell NVI2000: T450 - N1 - D - Vm - L50100 - G50
> Harmoniserad standard: EN 1856-1:2009
> Tryckhallfasthet: Max skorstenslangd: 20m. Brandmotstand: T450-G50.
>   Resistens mot korrosion: Uppfyller, V2.
> Nalden den 25 maj 2021. VD Maria Hallstrom.

**NVI 2000 T450 Combi** (indd 2018-03-01, sha256=faaa40b9a80b9786...):
> PRESTANDADEKLARATION NVI 2000 COMBI
> Nr: DOPSE-T450-CPR-265403
> Produkttypens identifikationskod: Flervaggig systemskorsten av metall,
>   modell NVI 2000 COMBI: T450 - N1 - D/W - V2 - L50100 - G50
> Harmoniserad standard: EN 1856-1:2009
> Max skorstenslangd: 20m. Brandmotstand: T450-G50.
> Nalden den 1 mars 2018.

**NVI 2000 T600** (indd 2018-03-01, sha256=417f2be47f937dc5...):
> PRESTANDADEKLARATION T600
> Typ enligt standard: NVI 2000: SS EN 1856-1:2009 T600-N1-D-Vm-L50100-G50
> Harmoniserad standard: EN 1856-1:2009
> Tryckhallfasthet: Max skorstenslangd: 20m. Brandmotstand: T600-G50.
>   Resistens mot korrosion: Uppfyller, V2.
> Nalden den 1 mars 2018.

**Bastu 3000** (indd 2026-03-30, sha256=194c9760dd03c1b2...):
> PRESTANDADEKLARATION T600
> Typ enligt standard: NVI 3000: SS EN 1856-1:2009 T600-N1-D-Vm-L50080-G75
> Harmoniserad standard: EN 1856-1:2009
> Tryckhallfasthet: Max skorstenslangd: 10m. Brandmotstand: T600-G75.
>   Resistens mot korrosion: Uppfyller, V2.
> Nalden den 30 mars 2026.

## SELECT mot produkt (bevis att raderna inte finns idag)

```
SELECT id::text, varumarke, modell, status, en_standard FROM produkt
 WHERE varumarke = 'NVI' ORDER BY modell;

 id (befintliga) | varumarke | modell                | status      | en_standard
 ----------------+-----------+-----------------------+-------------+----------------
 5d2268ef-...    | NVI       | NVI 3000 T450         | verifierad  | EN 1856-1:2009
 d9236cd2-...    | NVI       | NVI 3000 T450 Combi   | verifierad  | EN 1856-1:2009

 -- De fyra radraderna i tabellen ovan (NVI 2000 T450, NVI 2000 T450 Combi,
 --   NVI 2000 T600, Bastu 3000) finns INTE i produkt. 0 trafffar.
```

## Naesta steg (kraver Max OK)

1. Spara varje visarsida som PDF (behover anpassad export; visaren exponerar
   ingen direkt PDF-lank) eller be NVI om PDF-filerna.
2. Fastvetta innerdiameter per modell (fran produktblad eller NVI-svar) innan
   status kan hoppa fran 'kandidat' till 'verifierad'.
3. Flagga delad DoP-nr DOPSE-T450-CPR-265403 till NVI.
4. Bekrafta modellnamn "Bastu 3000" (tillverkarens marknadsnamn) vs
   "NVI 3000 T600" (DoP-rubrik).
