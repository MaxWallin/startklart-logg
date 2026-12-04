# 766 - Ritmotor del b: kartlaggning och designforslag sektion eldstad

Session utan kodandringar, utan commits, utan servern, utan deploy, utan
mejl. Loggkrav: ja, Nyckelordskrav: ja.

## BOG

Nyckelord: generators

Kartlagging av fasadritningens kedja och de indata som sektionsflodet
behover.

### Kommandon

```
$ bash scripts/k.sh wc -c /Users/max/StartKlart/output/spec/766_sektion_kartlaggning.md
    2108 /Users/max/StartKlart/output/spec/766_sektion_kartlaggning.md

$ bash scripts/k.sh bash -c 'for d in /Users/max/StartKlart/output/ko/*/; do
    id=$(basename "$d"); if [ -f "$d/PAGAR" ] && [ ! -f "$d/KLAR" ]
    && [ ! -f "$d/AVBRUTEN" ]; then echo "$id"; fi; done'
766

$ bash scripts/k.sh wc -l startklart/generators/fasad_geometri.py \
    startklart/generators/fasadritning.py \
    startklart/generators/fasadritningar.py \
    startklart/generators/sektionsritning.py \
    startklart/generators/planritning_eldstad.py
     266 fasad_geometri.py
    2387 fasadritning.py
      92 fasadritningar.py
      56 sektionsritning.py
      94 planritning_eldstad.py
```

### Fasadritningens kedja (filer + funktioner)

`startklart/generators/fasad_geometri.py` (266 rader):

- `byggnad_matt(polygon)` rad 40 -> `(langd_m, bredd_m, vinkel_grader)`
  ur OBB.
- `takyta_hojd(takform, bredd, vagghojd, nockhojd, y, x, langd)` rad 54.
- `skorsten_lage(polygon, placement)` rad 82 -> OBB-lokal `(sx_m, sy_m)`.
- `utanpaliggande_lage(polygon, placement)` rad 135 -> utanpa-vagg.
- `wall_info(polygon)` rad 216, `valj_vyer(polygon, nearest,
  placement_m)` rad 239.

`startklart/generators/fasadritning.py` (2387 rader) - ritmotor,
`A3 420x297 mm`, matplotlib + `PdfPages`:

- Indata-valet: `_validera(d, nock)` rad 89. Validerar `takform`,
  `vagghojd_m` (2.0-8.0), `taklutning_grader` (0-60), `nockhojd_m`,
  `skorsten_x_m`/`skorsten_y_m` inom byggnaden.
- `_rakna_nock(d)` rad 65 raknar nock ur `taklutning_grader` nar
  `nockhojd_m` saknas.
- NVI: `_berakna_nvi_info(d, nock, lut)` rad 127, `_nvi_over_m(d, nock)`
  rad 116.
- Namnruta: `_rita_namnruta(fig, pap_w_mm, pap_h_mm, blad, kommunnamn,
  beteckning, datum_str, innehall_text, skala_text, rubrik=...,
  ritnings_prefix='F', totala_blad=2, status_text='For anmalan')`
  rad 621.
- Takpolygoner: `_tak_poly_langsida` rad 147, `_tak_poly_gavel` rad 161,
  `_rita_tak_langsida` rad 172, `_rita_tak_gavel` rad 214.
- Rokkanal: `_rita_skorsten_pa_tak` rad 1175,
  `_rita_invandig_rokkanal` rad 1207.
- Toppniva: `rita_fasadritning(d)` rad 1878 -> `(pdf_bytes, png_bytes,
  meta)`. Blad 1: langsida (`_bygg_blad_1` rad 2187), Blad 2: gavel
  (`_bygg_blad_2` rad 2029).

`startklart/generators/fasadritningar.py` (92 rader) - attefall-stub,
inte eldstad.

`startklart/generators/sektionsritning.py` (56 rader) - attefall-stub,
anropas fran `routes/attefall.py:124` (`generate_sektionsritning(width,
wall_h, ridge_h, output_path)`). Den har ingen koppling till eldstads-
flodet, ingen rokkanal, ingen genomforing, ingen mattkedja, ingen
namnruta - inte lamplig som grund.

`startklart/generators/planritning_eldstad.py` (94 rader) - plan med
eldstad + rokkanal, **saknar** snittlinje A-A idag.

### Indata som eldstadsritmotorn far

Kallan ar `_bygg_fasad_dict(...)` i `startklart/routes/eldstad.py:357`.
Falten i returnerade `d`:

- `kommunnamn`, `beteckning`
- `langd_m`, `bredd_m` (ur `byggnad_matt`)
- `takform` (`platt`, `pulpettak`, `sadeltak`, `valmat`)
- `vagghojd_m`, `taklutning_grader`, `nockhojd_m`
- `skorsten_x_m`, `skorsten_y_m` (OBB-lokala)
- `polygon`, `skorsten_punkt` (SWEREF-koord)
- `rokkanal_typ` (`invandig` / `utanpaliggande` / `befintlig`)
- `genomforing_x_m`, `genomforing_y_m`, `a_matt_m`,
  `genomforing_punkt`
- `befintlig_skorsten_hojd_over_tak_m`, `skorsten_bredd_m`,
  `fasad_skala`, `taktackningsmaterial`, `_utanpa_nearest`

`antal_vaningar`, `bjalklag_m`, `takkonstruktion` och `takisolering_m`
**finns inte** i `d` idag. LM-datan innehaller `antal_vaningar` for
byggnaden (ej uppladdad till `_bygg_fasad_dict`). Rokror-diametern tas
via produktregistret / formular (`rokror_diameter_mm`) och syns i
exempelpaketet men inte i `d`.

### PDF-bygget

- `rita_fasadritning(d)` rad 2021-2068 ritar tva matplotlib-figurer och
  packar dem i `PdfPages` till `pdf_buf` (BytesIO). Utanordning
  fardigpackas inte - `routes/eldstad.py:1285` skriver filen med
  namnet `fasadritning_1.pdf`.
- Namnrutan ligger i papperskoordinater (mm, `fig.transFigure`). Den
  kan aterbrukas som-ar for en sektion med `rubrik='SEKTIONSRITNING'`
  och `ritnings_prefix='S'`.

### Bilagor och kommunprofiler

Falt "Sektionsritning" finns i `startklart/data/byggr/`:

- `0114.json:84` `lage=kravs`, `logiska_nycklar=[]`
- `0138.json:78` `lage=kravs`, `logiska_nycklar=[]`
- `0139.json:67`
- `0183.json:53`
- `0184.json:79`
- `0187.json:72`
- 0188.json rad 197 (gaard endast komplementbyggnad, inte eldstad).

`startklart/mejl/upload.py:17` `_ROLL_KEYS` har inget `sektion`. Nar
byggr-konfigen har `lage=kravs` men `logiska_nycklar=[]` kommer
`_filer_fran_nycklar` (upload.py rad 162) returnera tomt och bilagan
blir "saknad". `_HANDLING_DEFAULT_ETIKETT` rad 30 har ingen
`'sektion': 'Sektionsritning'`.

`startklart/merge.py:22-23` har redan `'sektionsritning.png' /
'sektion.png' -> 'Sektionsritning'`. Zip-filen tar PNG-filen direkt.

`startklart/rules/fasad.py` (81 rader) ar enda stallet som avgor
fasadritning. Analog modul `startklart/rules/sektion.py` saknas.

Status: OK

## BOH

Nyckelord: 766_design_sektion

### Kommandon

```
$ bash scripts/k.sh wc -c /Users/max/StartKlart/output/spec/766_design_sektion.md
    9541 /Users/max/StartKlart/output/spec/766_design_sektion.md
```

Designdokumentet omfattar:

1. Ny generator `startklart/generators/sektion.py` med
   `rita_sektion_eldstad(d)` och interna `_rita_bjalklag`,
   `_rita_rokkanal`, `_rita_mattkedja_lodr`, `_rita_namnruta_sektion`.
2. Innehall enligt regelrundan: platta +0,00, bjalklag, takfall,
   taktackningslinje, eldstad, rokkanal med genomforingar och
   avstands-/isoleringstyper, mattkedjor mynning over taktackning,
   over/under nock och avstand till nock, stag-not, titelblock
   "Schematisk sektion A-A".
3. Antaganden som pa ritningen visas som varningstext: bjalklag 200 mm
   isolering, kallvind, antal vaningar=1.
4. Kommunprofiler: 0114 Upplands Vasby, 0138 Tyreso, 0139 Botkyrka,
   0183 Sundbyberg, 0184 Solna, 0187 Taby; 0136 Haninge laggs in som
   ny byggr-fil.
5. Testplan med nya testfiler och lista over befintliga tester som
   paverkas; regelexpert-granskning kravs.
6. Uppdelning i fyra sessioner BA/BB/BC/BD med tydliga skarningar.

```
$ bash scripts/k.sh head -3 /Users/max/StartKlart/output/spec/766_design_sektion.md
# 766 - Designforslag: schematisk sektionsritning for eldstadsflodet

## Syfte
```

Status: OK

## BOI

Nyckelord: sektion_skiss

### Kommandon

```
$ bash scripts/k.sh ls /Users/max/StartKlart/output/exempelpaket_760/indata.json
/Users/max/StartKlart/output/exempelpaket_760/indata.json

$ bash scripts/k.sh python3 /Users/max/StartKlart/output/korningar/766/sektion_skiss.py
/Users/max/StartKlart/output/korningar/766/sektion_skiss.png
OK

$ bash scripts/k.sh ls -l /Users/max/StartKlart/output/korningar/766/sektion_skiss.png
-rw-r--r--  1 max  staff  203067 Dec  3 18:30 sektion_skiss.png
```

Skripten `output/korningar/766/sektion_skiss.py` laser
`output/exempelpaket_760/indata.json` (Lahall 12:9: bredd 8,7 m,
vagghojd 2,6 m, taklutning 27 grader, sadeltak, rokror 150 mm,
cc-skorsten-till-nock 2,175 m) och ritar en schematisk sektion med
platta, bjalklag, takfall, taktackning, eldstad, rokkanal,
genomforings-etiketter, mattkedjor och titelblock. Ingen import fran
`startklart/`. Skriver PNG 203 067 byte.

Status: OK

## BOJ

Nyckelord: status

### Kommandon

```
$ bash scripts/k.sh git status
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

Ingen fil utanfor `output/` har andrats; `output/` ligger i
`.gitignore`. Inga commits genomforda.

Status: OK

---

## Avslutsrapport

**BOG. Kartlagging generators-kedja.** OK. Fasad-kedjan har noga
atergetts med filer, radnummer och funktionssignaturer. Indata-dicten
(`_bygg_fasad_dict` i `routes/eldstad.py:357`) ar samma grund som
sektionen behover + tre falt (`vaningar`, `bjalklag_m`,
`takkonstruktion`) som saknas och maste antas eller lasas ur LM.

**BOH. Designspec `output/spec/766_design_sektion.md` skriven.** OK.
9541 byte med 8 sektioner: ny generator, innehall ur regelrundan,
antaganden, snittlinje i plan, kommunprofiler, beslutsregel, testplan,
uppdelning i fyra sessioner (BA-BD).

**BOI. Skiss-PNG renderad.** OK.
`output/korningar/766/sektion_skiss.png` (203 067 byte) genererad av
fristaende `sektion_skiss.py` ur `output/exempelpaket_760/indata.json`.

**BOJ. git status ren utanfor output/.** OK. `nothing to commit,
working tree clean`.

**Lokalt HEAD:** `ece1570` (ingen andring sedan sessionens start).
**origin/main:** `ece1570` (upp till datum, inga push gjordes).
**VPS:** ej kontrollerad - sessionen rorde inte produktion.

### Forslag

1. Session BA (nasta session): lagg `startklart/rules/sektion.py` med
   `sektionsritning_niva(...)` och `sektionsritning_niva_per_rokkanal(...)`
   plus binding i `/api/actions/kommunkrav/{kod}`. Inga byggr-andringar.
   Regelexpert-granskning fore kon enligt regel 433.
2. Session BB: skriv `startklart/generators/sektion.py` med minsta
   innehallet (bjalklag + tak + rokkanal + mattkedja mynning over
   taktackning + titelblock). Lagg till snittlinje A-A i
   `startklart/generators/planritning_eldstad.py`. Anrop fran
   `routes/eldstad.py` nar `sektionsritning_niva != None`.
3. Session BC: produkt-specifika etiketter (Premodul-avstand per
   bjalklag-isolering, NVI 3000-stag).
4. Session BD: fylla `logiska_nycklar: ['sektion']` i byggr-filer
   (0114, 0138, 0139, 0183, 0184, 0187) och lagga `'sektion':
   'Sektionsritning'` i `_HANDLING_DEFAULT_ETIKETT`. Skriv ny byggr-fil
   for 0136 Haninge.
5. Sakert val for mynningshojd: `max(1,0 m over taktackning, over
   nock)`. Projektets NVI3000-regel fall 1/2/3 behalls eftersom Max
   besluta - under-nock-anvisningen anvands ej som sakert val, bara
   som grund for ritningsvarningen.
