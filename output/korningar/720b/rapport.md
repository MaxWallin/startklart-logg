# Session 720b - Rapport

## BJO - fixturdiff

Status: AVVIKELSE

Nyckelord: fixtur

### 1. git status fore start

```
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

Arbetstradet ar rent fore start.

### 2. git diff 7156473..422daa2 -- tests/fixtures/

Diffen omfattar tva filer:

- `tests/fixtures/kommunprofil_baslinje_571.json` (hunks pa raderna 392, 655, 928, 2327, 2519, 2788, 3633, 3647, 3662, 3845, 4271, 5222-5244)
- `tests/fixtures/skillnadsprofiler_fore_635.json` (hunks pa raderna 707, 1029, 1037, 1049)

Kommunmappning (per_kod-starter i baslinjefilen):
0114@3, 0115@153, 0117@412, 0123@680, 0125@953, 0126@1103, 0127@1253, 0128@1403, 0136@1553, 0138@1703, 0139@1853, 0160@2003, 0162@2272, 0163@2544, 0180@2813, 0181@2963, 0182@3113, 0183@3263, 0184@3413, 0186@3563, 0187@3870, 0188@4020, 0191@4296, 0192@4446, 0684@4596, 2321@4746, 2380@4943, 2580@5247.

#### 2a. Bilagor/dokument-andringar (TILLATNA)

| Fil | Rad | Kommun | Falt | Fore | Efter |
|---|---|---|---|---|---|
| baslinje | 2327 | 0162 | Broschyr.dokument | `dop_eldstad` | `dop_eldstad, dop_skorsten` |
| baslinje | 3633 | 0186 | Produktinformation.dokument | `konstruktionshandling` | `monteringsanvisning_eldstad, monteringsanvisning_skorsten` |
| baslinje | 3647 | 0186 | Ovriga bilagor.dokument | `[]` | `konstruktionshandling` |
| baslinje | 3662 | 0186 | Prestandadeklaration.dokument | `dop_eldstad` | `dop_eldstad, dop_skorsten` |
| skillnad | 707 | 0162 | Broschyr.dokument | `dop_eldstad` | `dop_eldstad, dop_skorsten` |
| skillnad | 1029 | 0186 | Produktinformation.dokument | `konstruktionshandling` | `monteringsanvisning_eldstad, monteringsanvisning_skorsten` |
| skillnad | 1037 | 0186 | Ovriga bilagor.dokument | `[]` | `konstruktionshandling` |
| skillnad | 1049 | 0186 | Prestandadeklaration.dokument | `dop_eldstad` | `dop_eldstad, dop_skorsten` |

Alla bilagor/dokument-andringar ar i 0162 och 0186. Omfattas av produktbladsregeln (DoP dar inget separat DoP-falt) och Lidingos monteringsanvisning / konstruktionshandling-flytt. TILLATNA per spec.

#### 2b. Stegtexter: sokanderoll_steg rewording - AVVIKELSE

8 kommuner (0115, 0117, 0123, 0162, 0163, 0186, 0188, 2380) far samma reword av `sokanderoll_steg[0][1]`:

Fore:
```
Valj <b>Privatperson</b>. Fyll i/kontrollera dina uppgifter. Valj
<b>Samma person och adress som ovan</b> under <b>Fakturamottagare</b>
och <b>Nej</b> under <b>Medsokande</b>. Klicka Nasta.
```

Efter:
```
Valj <b>Privatperson</b>, kontrollera uppgifterna. Under
<b>Fakturamottagare</b>: <b>Samma person och adress som ovan</b>.
Under <b>Medsokande</b>: <b>Nej</b>. Klicka Nasta.
```

Kallan ar `startklart/mejl/innehall.py` `sokanderoll_steg` for `kommun_kod in ('0115','0117','0123','0162','0163','0186','0188','2380')`, andrad i commit 422daa2.

Forvantat (per spec): Bara "sista knapp, Fyll i-tabell, kartpunkt" bland stegtexter.
Fick: sokanderoll_steg rewording for 8 kommuner.

AVVIKELSE - sokanderoll_steg ar inte "sista knapp", inte "Fyll i-tabell", inte "kartpunkt".

#### 2c. 2380 steg_lista restructure (baslinje rad 5232-5244) - BLANDAT

Fore (3 steg): "Typ av ansokan/anmalan" (Valj alternativet ...), "Valj fastighet" (med kartpunkt), "Valj atgard".
Efter (2 steg): "Typ av ansokan/anmalan" (Valj ... - utan "alternativet"), "Valj fastighet och atgard" (med kartpunkt + atgardsval).

- Sammanslagning av "Valj fastighet" + "Valj atgard" till "Valj fastighet och atgard" inklusive kartpunkt-text -> TILLATEN (kartpunkt-stegtext).
- Reword av steg 1 "Valj alternativet <b>Lov...</b>" -> "Valj <b>Lov...</b>" (ordet "alternativet" borttaget) -> AVVIKELSE (ej sista knapp, ej Fyll i-tabell, ej kartpunkt).

Kallan: `startklart/mejl/innehall.py` `steg_lista` for `kommun_kod == '2380'`.

### 3. Sammanfattning BJO

- Tillatna andringar: bilagor/dokument i 0162 och 0186 (produktbladsregeln + Lidingo monteringsanvisning + konstruktionshandling flyttad till Ovriga bilagor), samt 2380 steg_lista-sammanslagning med kartpunkt-text.
- AVVIKELSER:
  - `sokanderoll_steg` reword for 8 kommuner (0115, 0117, 0123, 0162, 0163, 0186, 0188, 2380). Ej bland tillatna stegtext-kategorier (sista knapp, Fyll i-tabell, kartpunkt).
  - 2380 steg 1 reword ("Valj alternativet" -> "Valj"). Ej bland tillatna stegtext-kategorier.
- Ingen rattning gors per spec. Ingen commit. STOPP efter BJO per spec rad 10.

## BJP - hela sviten

Status: EJ KÖRD (STOPP efter BJO per BJO-regel 2 pa grund av AVVIKELSE i stegtexter).

Nyckelord: SVIT RESULTAT

## Forslag

- Lat Max besluta om `sokanderoll_steg` rewording och 2380 steg 1 "alternativet"-borttagning ska accepteras som avsiktliga stegtext-andringar i Ko 720 (i sa fall uppdatera spec/granskningsregel), eller om fixturen ska aterstallas pa de punkterna.
- Om Max accepterar: sviten bor kunna koras i en uppfoljningssession utan andringar.
- Om Max inte accepterar: separat session for att plocka ut sokanderoll-rewording ur `startklart/mejl/innehall.py` och regenerera fixturerna.

## Git-status

HEAD main (lokalt):
```
422daa2 Ko 720: produktbladsregeln (DoP dar inget separat DoP-falt, Lidingo monteringsanvisning) + kundguiden en sida for alla 10
```

origin/main:
```
422daa2 Ko 720: produktbladsregeln (DoP dar inget separat DoP-falt, Lidingo monteringsanvisning) + kundguiden en sida for alla 10
```

git status (efter):
```
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

VPS: ej kontrollerad.
