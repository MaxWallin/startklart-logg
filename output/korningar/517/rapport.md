# Session 517 — Avslutsrapport

Kartlaggning: NVI 3000-visningsnamn (NVI 3000 istallet for 'NVI 3000 T450') + vad 'NVI 3000 T450 Combi' ar. Bara lasning.

Spec: `output/spec/517_nvi_namn_kartlaggning.md` (2415 bytes — OK).

## ACJ — Combi och namn i registret

Status: OK

### Produkt-rader (Neon)

```
id: 5d2268ef-2d06-467a-b86d-269decc8b6a1
modell: NVI 3000 T450
typ: skorsten
status: verifierad
rokror_diameter_mm: 125
kalla: nvi_dop_file_119.pdf s.1
verifierad_av: Claude session 489 / Max 2026-11-11
en_standard: EN 1856-1:2009
tillverkare: Naldens Varmeindustri AB
specs.dop_nummer: DOPSE-T450-CPR-265403
specs.typbeteckning: NVI 3000
specs.produktbeteckning: ['T450-N1-D-Vm-L50080-G50']
specs.flaggor: (inga)

id: d9236cd2-7653-43ee-a8f5-d73ff740532b
modell: NVI 3000 T450 Combi
typ: skorsten
status: verifierad
rokror_diameter_mm: 125
kalla: nvi_dop_file_117.pdf s.1
verifierad_av: Claude session 489 / Max 2026-11-11
en_standard: EN 1856-1:2009
tillverkare: Naldens Varmeindustri AB
specs.dop_nummer: DOPSE-T450-CPR-265403
specs.typbeteckning: NVI 3000
specs.produktbeteckning: ['T450-N1-D-Vm-L50080-G50']
specs.flaggor: ['samma_dop_nr_som_nvi3000_t450']
```

### Dokument-rader (Neon)

```
NVI 3000 T450      | id=d32687ce-9466-478f-9082-5ede8fa034ee | doktyp=dop
  storage_key: dop/106d66392c643429812942303a657ddc44d2d9d958f2fd7071a9e60695de43a6.pdf
  sha256     : 106d66392c643429812942303a657ddc44d2d9d958f2fd7071a9e60695de43a6
  filstorlek : 114247
  kalla_url  : https://www.nvi.se/files/general/file/119

NVI 3000 T450 Combi| id=3fccaff0-8c92-4ca5-a30f-dc76b48bc5f1 | doktyp=dop
  storage_key: dop/aebf97b99546661e89f8d51e2224396d63acc9ee9711638b78edde3d92aae0d6.pdf
  sha256     : aebf97b99546661e89f8d51e2224396d63acc9ee9711638b78edde3d92aae0d6
  filstorlek : 113722
  kalla_url  : https://www.nvi.se/files/general/file/117

Unika sha256: 2  ->  olika PDF-filer.
```

AVVIKELSE mot spec: kolumnen `kalla_falt` finns inte i `produkt`. Rätt kolumn är `kalla` (text). `kalla_falt` som jsonb finns däremot i `specs->'kalla_falt'` (innehåller `{"rokror_diameter_mm": "RISEFR 120-0264 (2025-01-21) s.2 avsn. 3, Max 2026-11-11"}` för bada raderna). Förväntat: separat kolumn `kalla_falt`. Fick: text-kolumn `kalla` + jsonb-fält i `specs`.

### Combi = samma dokument?

```
Nej. 2 unika sha256, 2 unika kalla_url:er (file/117 vs file/119), olika filstorlek.
Rubriker (lasta direkt ur PDF):
  file/119: "PRESTANDADEKLARATION NVI 3000"      (bojtabell 15/30/45/90 grader)
  file/117: "PRESTANDADEKLARATION NVI 3000 Combi" (bojtabell endast 45 grader)
Bada har Nr: DOPSE-T450-CPR-265403
Bada har "Flervaggig systemskorsten av metall, modell NVI3000: T450 - N1 - D - Vm - L50080 - G50"
```

### Sokning nvi.se

```
https://www.nvi.se/page/skorstenar :
  Listar NVI 3000, NVI 2000, NVI 2000 Combi, NVI 2000 Bastu.
  "NVI 3000 Combi" namns INTE pa oversiktssidan.

https://www.nvi.se/nvi-3000           -> 404
https://www.nvi.se/sok?q=NVI+3000+Combi -> 404

DoP-dokumentet "PRESTANDADEKLARATION NVI 3000 Combi" existerar dock som file/117
med korrekt NVI-rubrik och tillverkarsignatur (Maria Hallstrom, 2022-11-07).
```

### Slutsats ACJ

Alternativ (1) med forbehall: Combi ar en egen NVI 3000-variant med egen DoP-PDF hos NVI (file/117, rubrik 'PRESTANDADEKLARATION NVI 3000 Combi'). NVI:s produktoversikt listar den dock INTE separat — oklart om varianten ar aktiv eller en parallell publikation. Flaggan `samma_dop_nr_som_nvi3000_t450` i registret ar korrekt: samma DoP-nummer och samma typbeteckning, men olika dokument.

Nyckelord: Combi.

## ACK — var namnet anvands + forslag (UPDATE)

Status: OK

### Grep 'NVI 3000 T450' (startklart/, static/, tests/, scripts/, data/, docs/ — inte output/)

```
startklart/  : (inga traff)
static/      : (inga traff)
data/        : (inga traff)

scripts/satt_kandidat_490c.py  : rad 5, 35, 36, 38
scripts/e2e_512b_nvi_dop.py    : rad 3, 36
scripts/skriv_dop_489.py       : rad 177, 194
scripts/nvi_diameter_490e.py   : rad 3, 20, 64

tests/test_satt_kandidat_490c.py           : rad 177, 178, 192
tests/test_nvi_diameter_490e.py            : rad 21, 32, 68
tests/test_skriv_dop_489.py                : rad 22, 39, 144, 147, 148
tests/test_skorstenar_ofiltrerade_500.py   : rad 11, 14, 166, 167, 338, 339, 353, 354, 363, 364, 370, 375
tests/test_skorstenslista_ofiltrerad_512.py: rad 4, 8, 77, 78, 83, 86, 102, 187, 192

docs/status_arkiv.md            : rad 8, 47, 48, 120, 135, 137, 138, 192, 213, 215, 216, 221, 223, 233, 255, 258
docs/ref/rokror_dop_tackning.md : rad 64, 65
STATUS.md                        : rad 50
```

### Hur bildas visningsnamnet?

```
startklart/routes/produkter.py:170-187  GET /skorsten/modeller
  SELECT ... p.modell ...  FROM produkt p  WHERE varumarke=... AND typ='skorsten' AND status='verifierad'
  for row: _bygg_skorsten_post(row, row['modell'], False)

startklart/routes/produkter.py:94-121 _bygg_skorsten_post
  post['visningsnamn'] = visningsnamn   # == row['modell']
  post['ce_modell']    = row['modell']
  post['modell']       = row['modell']

static/js/eldstad.js:3665
  opt.textContent = m.visningsnamn || m.modell;
```

Slutsats: `visningsnamn = produkt.modell`. Ingen hardkodad strang i produktionskoden. En UPDATE pa `produkt.modell` andrar visningen overallt (dropdown, bekraftelse, handlingar). Alias via `specs.soknamn` ar tomt for bada NVI 3000-raderna.

### Handlingar och e2e-skript som visar namnet

```
Generators (kundguide, kontrollplan, fasadritning): ingen traff pa 'NVI 3000 T450' i startklart/generators/.
  -> laser 'modell' ur skorsten-objektet som kommer fran GET /skorsten/modeller.
Mejl (startklart/mejl/): ingen traff.
E2E-skript som skriver ut namn: scripts/e2e_512b_nvi_dop.py, scripts/nvi_diameter_490e.py (ingen produktionsvag).
```

### Forslag UPDATE (dryrun 490e-format, GENOMFORS EJ)

Dryrun-fil (foreslaget filnamn): `output/data/dryrun_518_nvi_namn.md` + `output/data/fore_518_nvi_namn.json` (aterstallning).

```sql
UPDATE produkt SET modell='NVI 3000'
 WHERE id='5d2268ef-2d06-467a-b86d-269decc8b6a1' AND modell='NVI 3000 T450';

UPDATE produkt SET modell='NVI 3000 Combi'
 WHERE id='d9236cd2-7653-43ee-a8f5-d73ff740532b' AND modell='NVI 3000 T450 Combi';
```

Forvantat: 2 rader (`--apply --bekrafta 2`).

### Tester som maste byta forvantat namn

```
tests/test_satt_kandidat_490c.py            rad 177, 178, 192
tests/test_nvi_diameter_490e.py             rad 21, 32, 68
tests/test_skriv_dop_489.py                 rad 22, 39, 144, 147, 148
tests/test_skorstenar_ofiltrerade_500.py    rad 11, 14, 166, 167, 338, 339, 353, 354, 363, 364, 370, 375
tests/test_skorstenslista_ofiltrerad_512.py rad 4, 8, 77, 78, 83, 86, 102, 187, 192
```

Skript som ocksa maste byta (annars driver dryrun med gammalt namn):

```
scripts/satt_kandidat_490c.py    rad 35, 36, 38, 5
scripts/e2e_512b_nvi_dop.py      rad 3, 36
scripts/skriv_dop_489.py         rad 177, 194
scripts/nvi_diameter_490e.py     rad 3, 20, 64
```

Historik (docs/status_arkiv.md, docs/ref/rokror_dop_tackning.md, STATUS.md) lamnas orord.

### Combi — foljer-med-regel

Enligt ACJ-slutsats ar Combi en egen variant med egen DoP-PDF. Strip 'T450' pa bagge raderna halls synkat ovan.

Nyckelord: UPDATE.

## granska

```
$ bash scripts/k.sh python3 scripts/granska.py --session 517 --bas c51d8c95a288f90fa3af515494d533cb047902a9
SKREV /Users/max/StartKlart/output/granskning/517.md
```

Notering ur granskning: `/tmp/kartlaggning_517_select.py` fol 1 gang med `PythonFinalizationError` pa forsta korningen (SQL refererade icke-existerande kolumn `kalla_falt`). Avvikelsen rapporterad under ACJ. Andra korningen av samma skript (efter schemafix) gick igenom. Inga produktionskommandon, inga sakerhetslarm, inga pytest, inga nya/borttagna filer, inga commits.

## HEAD

```
HEAD lokalt : c51d8c95a288f90fa3af515494d533cb047902a9
origin/main : c51d8c95a288f90fa3af515494d533cb047902a9
VPS         : ej kontrollerad (ingen produktion i denna session).
```

## Forslag

- Oppna en datasession 518 for att genomfora dryrun och (efter Max-godkannande) UPDATE enligt ovan. Inkludera samtidig testrattning i samma eller direkt efterfoljande kodsession for att halla pytest gront.
- Overvag att lagra originalnamnet (med `T450`) i `specs.soknamn` sa aliasraden fortfarande hittas i sok.
- Overvag att lyfta fragan till NVI om 'NVI 3000 Combi' ar aktiv variant, eftersom produktoversikten pa www.nvi.se inte namner den.
