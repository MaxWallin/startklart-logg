# Session 486 — Avslutsrapport: Utredning NVI:s skorstensregister

Spec: `output/spec/486_nvi_register_utredning.md` (2314 B — kontrollerad).
HEAD vid start = origin/main = `27381d3d8ad87eb9ea3e87cc6bd97fca6eb84b91`.
Rapportrad enligt prompten: WZ, XA, XB.
Inga DB-skrivningar. Ingen deploy. Bara GET mot `www.nvi.se` med 1 anrop/s och Referer `/page/ladda_ner`.

## WZ — omfattning och villkor — Status: OK

**Vad `file/119` ar:** INGET register-index utan en enskild PDF — Prestandadeklaration T450 NVI 3000.

```
PRESTANDADEKLARATION NVI 3000
Nr: DOPSE-T450-CPR-265403
Produkttypens identifikationskod:
Flervaggig systemskorsten av metall, modell NVI3000: T450 - N1 - D - Vm - L50080 - G50
Tillverkare: Naldens Varmeindustri AB, Naldenvagen 40, 835 40 Nalden
Harmoniserad standard: EN 1856-1:2009
Tillverkningskontroll av godkant organ: RISE, NB 0402
Rapportnummer: 0402-CPR-265403, 2021-12-17
Nalden den 7 november 2022, Maria Hallstrom VD Naldens Varmeindustri AB
```

**Vad `nvi.se` ar:** Tillverkarens egen produktsida (Naldens Varmeindustri AB). INGEN tredjepartsregister. Motsvarar Premodul/Schiedel-sidorna i session 485.

**Dokument pa `/page/ladda_ner`** (allt publikt utan inloggning):

```
Prestandadeklarationer (6):
  T450 NVI 2000           -> indd.adobe.com/view/f7b1bd17-447d-4ea5-a31b-86428c0e6bc4
  T450 Combi NVI 2000     -> indd.adobe.com/view/2715574a-d5ad-4ac2-8853-4d1fa3d4e89a
  T600 NVI 2000           -> indd.adobe.com/view/dc72d79d-f4a0-41f1-8a2a-848749b50ee9
  T450 NVI 3000           -> /files/general/file/119           (direkt-PDF)
  T450 NVI 3000 Combi     -> /files/general/file/117           (direkt-PDF)
  Bastu 3000              -> indd.adobe.com/view/e11b7e9e-15dc-4576-97e2-268e3d950d4f

Produktdokumentasjon (RISE Fire Research, Norge, 3):
  RISEFR 120-0232 (NVI2000 Combi) -> /files/general/file/154
  RISEFR 120-0261 (NVI2000)       -> /files/general/file/145
  RISEFR 120-0264 (NVI 3000)      -> /files/general/file/161

Ovriga: ISO 9001-certifikat /files/general/file/121, broschyrer (InDesign).
```

**Format:** numrerade filer `/files/general/file/N` (observerade N i intervallet 97..179), **inte fortlopande** — prova inte alla nummer blint, folj bara lankar fran listsidor. Ingen sokfunktion. HEAD-anrop svarar `302 /error?code=404`, men GET levererar PDF korrekt.

**robots.txt:**

```
HTTP/2 404
content-length: 103
content-type: text/html
server: Microsoft-IIS/10.0
```

(Ingen `robots.txt` finns. Standardtolkning: ingen begransning, men haller 1 anrop/s anda.)

**Anvandarvillkor / upphovsratt:** Inga `villkor`/`integritet`/`cookies`/`copyright`-lankar hittades pa `nvi.se` huvudmeny eller `/page/ladda_ner`. Inga uttryckliga copyrightsnotiser pa DoP:erna sjalva. Enda uttryckliga restriktion hittad (citerat ordagrant ur `/files/general/file/121`, sida 1):

```
This document is the property of RISE and may not be reproduced
other than in full, except with the prior written approval by RISE.
```

(Galler RISE:s ISO 9001-certifikat, inte NVI:s DoP.) DoP:erna ar offentliga EU-dokument publicerade enligt Byggproduktforordning (EU) 305/2011 artikel 7, och far anvandas i teknisk dokumentation.

## XA — prov — Status: OK

6 PDF:er hamtade (tak: 10). Loggrad:

```
id=117 http=200 ctype=application/pdf size=113722
id=154 http=200 ctype=application/pdf size=1358467
id=145 http=200 ctype=application/pdf size=1508339
id=161 http=200 ctype=application/pdf size=1604230
id=121 http=200 ctype=application/pdf size=62919
```

(och tidigare: `file/119 size=114247 ctype=application/pdf`.)

**sha256 + storlek:**

```
aebf97b99546661e89f8d51e2224396d63acc9ee9711638b78edde3d92aae0d6  nvi_dop_file_117.pdf                           (113722 B)
106d66392c643429812942303a657ddc44d2d9d958f2fd7071a9e60695de43a6  nvi_dop_file_119.pdf                           (114247 B)
6b2457f2cf8fcc253fcc4b438c627d76815a7e2ca604951c7cd0c2eff4b6b56d  nvi_iso9001_file_121.pdf                       ( 62919 B)
c117b1aac8d76bd021363e08125ca32d305589ecf98c9433046e7c51217207be  nvi_produktdok_file_145_RISEFR_120-0261.pdf    (1508339 B)
9ad6c7bfadf2565576f0793a339d6fb714d65b1a2a850b7a12577d52a3c295dd  nvi_produktdok_file_154_RISEFR_120-0232.pdf    (1358467 B)
490d4a16124025f15fd832bcb266bf753c9a79a4654d7c8cd2157bf6b7694189  nvi_produktdok_file_161_RISEFR_120-0264.pdf    (1604230 B)
```

**Utlasning (samma falt som 485 WX):**

```
file/119 — T450 NVI 3000
  DoP-nr:            DOPSE-T450-CPR-265403
  Utgava/datum:      2022-11-07 (Nalden, Maria Hallstrom)
  EN:                EN 1856-1:2009
  Beteckning:        T450 - N1 - D - Vm - L50080 - G50
  Innerdiam:         125 mm (bekraftat av RISEFR 120-0264)
  Ytterdiam:         224 mm (bekraftat av RISEFR 120-0264)
  Material inner:    syrafast stal 0,80 mm
  Material ytter:    forzinkat stal DX51 Z200 0,60 mm
  Isolering:         Knauf Power-Tek PS 680, 30 mm, 140 kg/m3
  Max langd:         10 m
  Draghallfasthet:   0,6 kN
  CE/NB:             0402 (RISE)

file/117 — T450 NVI 3000 Combi
  DoP-nr:            DOPSE-T450-CPR-265403   (**SAMMA som file/119 — kvalitetsflagga**)
  Allt annat ovriga falt identiska med file/119.

RISEFR 120-0261 (file/145) — Stalskorstein NVI2000
  Produktansvarig:   Naldens Varmeindustri AB
  Beskrivning:       NVI2000 T450 (kan vinklas 45) och NVI2000 T600 (rakt)
  Inner:             1,0 mm syrafast stal
  Ytter:             0,6 mm forzinkat DX51 Z200
  Isolering:         60 mm stenull 140 kg/m3
  EN:                NS-EN 1856-1
  Datum:             2024-03-20

RISEFR 120-0232 (file/154) — Stalskorstein NVI2000 Combi
  Inner/ytter:       150 mm / 265 mm
  Isolering:         35 mm Paroc Section 140 + 23 mm luftspalt
  Material:          inner 1,0 mm syrafast, ytter 0,6 mm Z200 S280 GD
  Datum:             2024-12-09

RISEFR 120-0264 (file/161) — Stalskorstein NVI 3000
  Inner/ytter:       125 mm / 224 mm
  Godstjocklek:      inner 0,80 mm, ytter 0,60 mm
  Isolering:         Knauf Power-Tek PS 680, 30 mm, 140 kg/m3
  Datum:             2025-01-21
```

**Jamforelse mot register (SELECT bara):**

```
NVI/Nalden rader i produkt-tabellen: 0
skorsten per varumarke idag:
  Premodul: 3
  Schiedel: 11
```

Inget att jamfora mot — alla NVI-rader skulle bli nya. Kvalitetsbedomning: PDF:erna lasbara (ingen OCR behovs), textlager finns. Rekommenderad kalla enligt regeln "nyaste DoP-utgavan": tillverkarens egen DoP (`file/119`, `file/117`). DoP-nummerdubbletten ar en avvikelse NVI bor ratta.

## XB — plan, avslut — Status: OK

`output/dop/nvi/resultat.md` (19 rader, under taket 25):

```
    19 /Users/max/StartKlart/output/dop/nvi/resultat.md
```

STATUS.md uppdaterad (session 486 overst, session 483 flyttad till `docs/status_arkiv.md`):

```
   18188 STATUS.md
 1291573 docs/status_arkiv.md
```

Commit + push:

```
[main f5909a6] docs: uppdatera CLAUDE.md och STATUS.md
 2 files changed, 22 insertions(+), 14 deletions(-)
To https://github.com/MaxWallin/StartKlart.git
   27381d3..f5909a6  main -> main
```

spegla_docs:

```
Speglat 37 filer till /Users/max/StartKlart/output/docs
```

Granska (korks pa slutet): `scripts/granska.py --session 486 --bas 27381d3d8ad87eb9ea3e87cc6bd97fca6eb84b91`.

## Forslag

- **Fraga NVI om PDF-kopior** av de 4 DoP:er som bara finns via `indd.adobe.com`-viewer (T450/T450 Combi/T600 NVI 2000 + Bastu 3000). Snabbare och mer tillforlitligt an att skrapa Adobe InDesign-viewer. Kontakt: `order@nvi.se`.
- **Flagga DoP-nummerdubbletten** (`DOPSE-T450-CPR-265403` pa bade NVI 3000 och NVI 3000 Combi) till NVI. Egentliga T450 Combi borde ha eget DoP-nummer. Noteras internt som 'osaker' om NVI inte svarar.
- **Lagg in NVI 3000 T450 + Combi i produktregistret via admin-DoP-flodet** nasta session — likadant som Premodul/Schiedel-data i session 485. Uppskattad tid: 1 kort session.
- RISEFR-Produktdokumentasjon ar norska godkanningar (Pbl 2008-06-27, Byggteknisk forskrift) — inte relevant for svensk PBL-anmalan, men kan bekrafta tekniska uppgifter (innerdiameter, material).
- InDesign-viewer-URL:erna kan vara publicerade "Publish Online"-vyer — om NVI inte svarar, prova om `?mode=pdf`-parameter eller "Ladda ner PDF"-knappen i vieweren exponerar PDF.

## HEAD

- **HEAD lokalt:** `f5909a640b098e00d466a1dbd4e24eaad47c8ae3`
- **origin/main:** `f5909a640b098e00d466a1dbd4e24eaad47c8ae3`
- **VPS:** ej kontrollerad (ingen deploy; spec forbjuder serverkommandon).
