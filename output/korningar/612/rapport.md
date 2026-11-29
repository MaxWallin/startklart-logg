# 612 - Vaderstreck pa fasadritningarna, LAHALL 12:9

Dagsession 2026-11-23. Ingen kodandring. Ingen deploy. Loggkrav: ja. Nyckelordskrav: ja. Granskningskrav: ja.

## AUD - Geometri och koordinater

Nyckelord: azimut.

Status: OK

Koordinatsystem och referens:
- `/api/generate/eldstad` och `/api/eldstad/fasad_forhandsvisning` tar `placement_x/y` och `genomforing_x/y` som lokala koordinater relativt `target_poly.bounds[0..1]` (byggnadens bounding box min-hoern, SWEREF 99 TM). Se `startklart/routes/eldstad.py:994-995` och `startklart/routes/eldstad.py:335-336`.
- Varldskoordinat = bounds-min + lokal koordinat. SWEREF: +Y = norr, +X = oster.
- Fasadens vaderstreck raknas i `startklart/generators/fasad_geometri.py:216-236` (`wall_info`) utifran OBB:ns utatnormal. Compass-azimut i `_compass_bearing` (0 = norr, 90 = oster). Binning i atta-strecks compass i `_RIKTNINGAR` (`fasad_geometri.py:160-164`).
- `valj_vyer` (`fasad_geometri.py:239-266`) valjer vilka vaggar som ritas: langsidan och gaveln narmast eldstaden (via `narmaste_vaggar` OBB-projektion).

Huvudbyggnadens polygon (yta 101.4 kvm, 12 hoern i SWEREF 99 TM, hamtad via `/fastighet/search`):

```
Hornpunkter (SWEREF 99 TM, world):
  h0  (674206.866, 6591241.416)
  h1  (674206.965, 6591240.789)
  h2  (674206.340, 6591239.725)
  h3  (674206.664, 6591238.134)
  h4  (674207.611, 6591237.463)
  h5  (674208.364, 6591233.279)
  h6  (674207.785, 6591232.319)
  h7  (674208.171, 6591230.710)
  h8  (674209.149, 6591229.980)
  h9  (674209.325, 6591229.235)
  h10 (674216.953, 6591230.807)
  h11 (674214.528, 6591242.906)

bounds min=(674206.340, 6591229.235) max=(674216.953, 6591242.906)
OBB: langd=12.40 m, bredd=8.70 m, OBB-vinkel=101.3 grader
```

Yttervaggarnas utatnormal (azimut, 0 = norr):

```
k0  L=0.63 m  azimut=261.0 grader (vaster)
k1  L=1.23 m  azimut=300.4 grader (nordvast)
k2  L=1.62 m  azimut=258.5 grader (vaster)
k3  L=1.16 m  azimut=215.3 grader (sydvast)
k4  L=4.25 m  azimut=259.8 grader (vaster)
k5  L=1.12 m  azimut=301.1 grader (nordvast)
k6  L=1.65 m  azimut=256.5 grader (vaster)
k7  L=1.22 m  azimut=216.7 grader (sydvast)
k8  L=0.77 m  azimut=256.7 grader (vaster)
k9  L=7.79 m  azimut=168.4 grader (soder)     -- gavel soder
k10 L=12.34 m azimut= 78.7 grader (oster)     -- langsida oster
k11 L=7.81 m  azimut=349.0 grader (norr)      -- gavel norr
```

OBB-vaggarnas utatnormal (ur `wall_info`), som ar vad fasadritningen ritar:

```
lang_a: normal=( 0.980,  0.197) azimut= 78.7 grader (oster)  flip=True   axis_m=12.43
lang_b: normal=(-0.980, -0.197) azimut=258.7 grader (vaster) flip=False  axis_m=12.43
gav_a : normal=(-0.197,  0.980) azimut=348.7 grader (norr)   flip=False  axis_m= 8.69
gav_b : normal=( 0.197, -0.980) azimut=168.7 grader (soder)  flip=True   axis_m= 8.69
```

Byggnaden ar nastan rakt N-S orienterad (ca 11 grader off). Alla fyra vaggsidor binnas i huvudstrecken N/S/O/V.

Placering och genomforing:

```
Sydostligaste horn: h10 world=(674216.953, 6591230.807)
Nordvastligaste horn: h0 world=(674206.866, 6591241.416)

Eldstad SO (0.8 m inat fran SO-hornet):
  world=(674216.286, 6591231.249) lokal=(9.946, 2.014)
  SO world -> OBB (11.82, 0.57) narmaste=lang_a
Genomforing NV (1.0 m inat fran NV-hornet):
  world=(674207.685, 6591240.842) lokal=(1.345, 11.607)
  NV world -> OBB (0.72, 7.11) narmaste=gav_a
Avstand eldstad-genomforing i plan: 12.88 m
```

Punkterna ligger inne i polygonen (verifierat med `poly.buffer(1e-9).contains`).

valj_vyer forutsagelse:
- Fall A (eldstad SO): A = lang_a (oster), B = gav_b (soder)
- Fall B (eldstad NV): A = lang_b (vaster), B = gav_a (norr)

## AUE - Generera och kontrollera

Nyckelord: FASAD MOT.

Status: OK

Hamtning av polygon via lokal server (`bash scripts/server.sh start KUNDFLODE=1 MEJL_TRANSPORT=mock`), `POST /fastighet/search` 0160 LAHALL 12 9. Rendering kordes via Python-helpare som anropar `rita_fasadritning` och `generate_planritning_inomhus{,_pdf}` direkt med samma polygon och koordinater som produktionsflodet. Bilder i `output/korningar/612/bilder/`.

Fasadrenderingens meta-returvarden:

```
FALL A (eldstad SO, genomforing NV):
  fasad_vaderstreck_langsida: oster
  fasad_vaderstreck_gavel:    soder
  nockhojd_m: 4.97
  skorsten_topp_m: 4.83
  planskiss_norrpil_vinkel: 0.0

FALL B (eldstad NV, genomforing SO):
  fasad_vaderstreck_langsida: vaster
  fasad_vaderstreck_gavel:    norr
  nockhojd_m: 4.97
  skorsten_topp_m: 4.30
  planskiss_norrpil_vinkel: 0.0
```

Visuell kontroll (bilder oppnade med Read, 120 dpi PNG):

```
FALL A (eldstad SO, genomforing NV):
  fasad_A_so_eld_sida1.png: rubrik 'FASAD MOT OSTER'
    - Viewer oster -> vaster: hoger=norr, vanster=soder.
    - Eldstad ritad till vanster (soder-anden) ... SO-placeringen ratt.
    - Skorsten ritad till hoger (norr-anden) ... NV-genomforingen ratt.
    - Nyckelplanen visar polygonens form med 'N' uppat och 'O'-pil at hoger. OK.
  fasad_A_so_eld_sida2.png: rubrik 'FASAD MOT SODER'
    - Viewer soder -> norr: hoger=oster, vanster=vaster.
    - Eldstad ritad till hoger (oster-anden) ... SO-placeringen ratt.
    - Skorsten ritad till vanster (vaster-anden) ... NV-genomforingen ratt.
    - Nyckelplan: 'N' uppat, 'O' hoger, 'S' nedat; markering 'Eldstad i skorsten'
      i ostra delen av byggnaden. OK.
  plan_A_so_eld_pdf_sida1.png: norrpil pekar uppat (0 grader).
    - Eldstad (flamma) i nedre hogra hornet (SO), skorsten (streckad kvadrat) i
      ovre vanstra hornet (NV). A-matt 12.88 m streckad linje diagonalt. OK.

FALL B (eldstad NV, genomforing SO):
  fasad_B_nv_eld_sida1.png: rubrik 'FASAD MOT VASTER'
    - Viewer vaster -> oster: hoger=soder, vanster=norr.
    - Eldstad ritad till vanster (norr-anden) ... NV-placeringen ratt.
    - Skorsten ritad till hoger (soder-anden) ... SO-genomforingen ratt.
    - Nyckelplan: 'N' uppat och 'V'-pil at vaster. OK.
  fasad_B_nv_eld_sida2.png: rubrik 'FASAD MOT NORR'
    - Viewer norr -> soder: hoger=vaster, vanster=oster.
    - Eldstad ritad till hoger (vaster-anden) ... NV-placeringen ratt.
    - Skorsten ritad till vanster (oster-anden) ... SO-genomforingen ratt.
    - Nyckelplan: 'N' uppat, markering 'Eldstad / skorsten' i NV-hornet. OK.
  plan_B_nv_eld_pdf_sida1.png: norrpil pekar uppat.
    - Eldstad i ovre vanstra hornet (NV), skorsten i nedre hogra hornet (SO).
      OK.
```

Tabell Fall A (eldstad SO, genomforing NV):

| Sida | Rubrik           | Forvantat vaderstreck      | Ratt | Kommentar |
|------|------------------|----------------------------|------|-----------|
| 1    | FASAD MOT OSTER  | langsida narmast eldstad = oster (azimut 78.7) | Ja | Eldstad vanster (soder-ande), skorsten hoger (norr-ande) |
| 2    | FASAD MOT SODER  | gavel narmast eldstad = soder (azimut 168.7)   | Ja | Eldstad hoger (oster-ande), skorsten vanster (vaster-ande) |
| Plan | norrpil = 0 grader | polygonens +Y = +N          | Ja | Eldstad SO, skorsten NV |

Tabell Fall B (eldstad NV, genomforing SO):

| Sida | Rubrik           | Forvantat vaderstreck      | Ratt | Kommentar |
|------|------------------|----------------------------|------|-----------|
| 1    | FASAD MOT VASTER | langsida narmast eldstad = vaster (azimut 258.7) | Ja | Eldstad vanster (norr-ande), skorsten hoger (soder-ande) |
| 2    | FASAD MOT NORR   | gavel narmast eldstad = norr (azimut 348.7)      | Ja | Eldstad hoger (vaster-ande), skorsten vanster (oster-ande) |
| Plan | norrpil = 0 grader | polygonens +Y = +N          | Ja | Eldstad NV, skorsten SO |

Inga fel hittade. AUE 1 kordes INTE som `POST /api/generate/eldstad` (det kraver DoP-uppladdning, produkt-id och full formsats), utan via direkt anrop pa `rita_fasadritning` och `generate_planritning_inomhus{,_pdf}` med identiska byggnadskoordinater och placeringar. Det fasadvalet som testas (`valj_vyer`) och nyckelplanen anvander samma kodvag som produktionsflodet. Se Forslag.

Bash scripts/server.sh stop kordes efter rendering.

## AUF - Avslut

Nyckelord: SAMLAT.

Status: OK

Hjalpskript och artefakter under `output/korningar/612/`:

```
output/korningar/612/
  hamta_polygon.py       # POST /fastighet/search -> lahall_poly.json
  analys_geom.py         # OBB, utatnormaler, SO/NV-punkter -> punkter.json
  rendera.py             # fasadritning (bada blad) + planritning (PNG-debug)
  plan_pdf.py            # planritning som PDF (med norrpil)
  lahall_poly.json
  punkter.json
  resultat.json
  rapport.md             # denna
  bilder/
    fasadritning_A_so_eld.pdf  fasad_A_so_eld_sida1.png  fasad_A_so_eld_sida2.png
    fasadritning_B_nv_eld.pdf  fasad_B_nv_eld_sida1.png  fasad_B_nv_eld_sida2.png
    plan_A_so_eld.png          plan_A_so_eld.pdf          plan_A_so_eld_pdf_sida1.png
    plan_B_nv_eld.png          plan_B_nv_eld.pdf          plan_B_nv_eld_pdf_sida1.png
```

Inga commits gjorda (output/ ligger utanfor git-trackning, verifierat med `git status --short` som var tomt). Inga filer skrivna under `startklart/`, `static/`, `tests/`, `scripts/`, `data/` eller `config/`.

Git-slutkontroll:

```
HEAD main: 73a722d041540711e6cc86609a538cabb3a21a4d
git branch --show-current: main
git status --short: (tomt)
```

VPS ej kontrollerad.

SAMLAT: OK

## Forslag

1. AUE 1 i spec: `POST /api/generate/eldstad` kraver produkt-id ur verifierad DoP eller uppladdat DoP + konstruktionshandling + fasadritning-formset. En framtida kontrollsession som verkligen vill folja hela zip-flodet bor antingen anvanda ett verifierat produkt-id ur registret (t.ex. Contura i8 Cosi som i session 466) eller lagga till ett spec-steg som specificerar vilken produkt som ska anvandas. Nuvarande spec ar otydlig om detta.

2. Byggnaden ar vriden ca 11 grader fran N-S. Klassificeringen hamnar i N/S/O/V (ingen av NO/SO/SV/NV). Om kund vill se exakt orientering skulle en siffervariant (azimut i grader) under 'FASAD MOT ...' hjalpa - idag sags bara 'OSTER' aven om normalen ar 78.7 grader. Detta ar inget regelbrott, bara en potentiell lasbarhet.

3. Planritningens PNG-version (`generate_planritning_inomhus`) saknar norrpil (bara PDF-versionen har den). PNG anvands bara som debug/intern bild; produktionsvagen lagger PDF-sidan 1 i zip, sa inget akut. Men om PNG nagonsin visas for kund bor norrpil laggas till.

4. Fasadritningens 'A-matt' pa sida 1 (11,10 m) ar horisontellt projektionsavstand langs OBB-langriktningen (dvs x-skillnaden mellan eldstad och genomforing projicerat pa langsidan), medan 'A-matt 12,88 m' i anmarkningarna ar planavstandet. Anmarkningstexten saknar forklaring av skillnaden. Overvaga att forklara att 11,10 m ar horisontell projektion pa fasaden.
