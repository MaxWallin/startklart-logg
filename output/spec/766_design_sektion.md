# 766 - Designforslag: schematisk sektionsritning for eldstadsflodet

## Syfte

Generera en schematisk sektion A-A automatiskt for kommuner som kraver
"Sektionsritning" vid anmalan av eldstad. Falt finns idag i byggr-konfigen
for 0114 Upplands Vasby, 0138 Tyreso, 0139 Botkyrka, 0183 Sundbyberg,
0184 Solna, 0187 Taby med `logiska_nycklar: []` - genereras alltsa ej.
Bilagan gar som PNG i zipen och renderas som en A4-sida i
`handlingspaket.pdf` via `startklart/merge.py` (sektion.png /
sektionsritning.png finns redan i `_DISPLAY_NAMES`).

Regelrunda: `output/spec/regelrunda_sektion_eldstad_2026-12-03.md` (facit).
Sektion kravs inte uttryckligen i lag (PBL 9:86 p.7, "de ritningar...
som behovs"), men Haninge/Tyreso/Upplands Vasby skriver ut sektion i
e-tjanstens anvisning. Haninge: "redovisa rokkanalens dragning genom
byggnaden" + "skorstenens hojd over taktackningsmaterialet med avstand
till nock". Tyreso: sektion med "golv, bjalklag, tak och skorsten".

## 1. Ny generator `startklart/generators/sektion.py`

Den gamla `sektionsritning.py` (56 rader) ar attefalls-stubben; den ar inte
anpassad for eldstad. Lamna den kvar tills vidare for
`routes/attefall.py:124`, men en separat funktion for eldstadssektionen
far egen fil sa titelblock och geometri blir enhetlig med
`fasadritning.py`.

Toppnivafunktion:

```
def rita_sektion_eldstad(d):
    '''Ritar schematisk sektion A-A som PNG+PDF. d har samma falt som
    rita_fasadritning med tillagg av vaningar och bjalklag.'''
    ...
    return pdf_bytes, png_bytes, meta
```

Indatadict `d` ar samma som `_bygg_fasad_dict` i `routes/eldstad.py:357`
plus:

- `vaningar` (int, default 1 ur LM `antal_vaningar`; annars fallback 1
  for 1-plan, 2 om nockhojd_m / vagghojd_m > 1.6 rimligt-hint - varnas)
- `bjalklag_m` (list[float], tjocklek per bjalklag; default 0.20 m,
  varnas i noten)
- `takkonstruktion` (string: 'kallvind'/'inredd_vind'/'oppen_nock';
  default 'kallvind')
- `takisolering_m` (float, default 0.4 m ovanfor overbjalklaget nar
  kallvind; varnas)

Interna hjalpfunktioner (prefix `_`):

- `_rakna_nock(d)` - aterbrukas direkt fran `fasadritning._rakna_nock`;
  flytta vid behov till `startklart/generators/tak_geometri.py`.
- `_rita_vy_sektion(ax, d, nock, over, lut, vaningar, bjalklag_m)`.
- `_rita_bjalklag(ax, y, tjocklek)`.
- `_rita_rokkanal(ax, x, y_golv, y_topp, diameter, genomforingar)` -
  genomforing_bjalklag + yttertak; etiketter om avstand till brannbart
  och G-klass ur tillverkarens data.
- `_rita_mattkedja_lodr(ax, x, y0, y1, text)` - overtar dimensions-
  stilen fran `fasadritning._matt_v` rad 252.
- `_rita_marklinje(ax, x0, x1)` - aterbrukas fran
  `fasadritning._marklinje` rad 133.
- `_rita_namnruta_sektion(fig, ...)` - egen variant av
  `fasadritning._rita_namnruta` rad 621 med `rubrik='SEKTIONSRITNING'`
  och `ritnings_prefix='S'`.
- `_rita_snittlinje_pa_plan(ax, ...)` - kallas av planritnings-
  generatorn, inte sektion. Sektion lagger A pa vanster, A pa hoger
  som text i egen ritning; planritningen far en streck-prick-strecks-
  linje genom rokkanalens x-lage (se punkt 4).

Papper: A3 (420x297 mm) lika `_PAPPER_A3` i `fasadritning.py:22`.
Skala: `1:100` (gavelbredd maximalt 20 m => 200 mm => ryms med marg).
Enhet mm_per_m = 10.

## 2. Vad sektionen ska innehalla (ur regelrundan)

Snittet tas vinkelratt mot nock genom rokkanalens x-lage i plan.
Ritningen visar foljande (fran regelrunda-rad 23):

1. Marklinje och platta/golv +0,00 (groen linje som i
   `fasadritningar.py:30`).
2. Byggnadens tvarsnitt: ytterv\u00e4ggar, bjalklag per vaning, tak
   (sadeltak/pulpettak/valmat/platt via `_tak_poly_gavel` rad 161 i
   fasadritning.py - aterbruka geometrin).
3. Taktackningslinje ovanpa takflakarna (3-4 cm offset, etikett med
   `taktackningsmaterial` ur d).
4. Eldstad som rektangel enligt produktens matt (eller default
   0,6x0,6 m, h\u00f6jd 1,0 m). Avstand till brannbar vagg etiketteras
   enligt tillverkarens avstandsregel (ur produktregistret eller
   fallback 0,5 m som varnas).
5. Rokkanal som dubbellinje med diameter (ur `rokror_diameter_mm`,
   default 150). Dragningen galler rakt lodratt genom bjalklag och
   yttertak, med forankring vid takgenomforing enligt
   `rules/skorsten_genomforing.py`.
6. Genomforing bjalklag: etikett med G-klass + avstand till brannbart
   enligt tillverkarens anvisning. Vid Premodul O130 (regelrunda):
   50 mm vid 200 mm bjalklagsisolering, 75 mm vid 300-600, 100 mm vid
   500. StartKlart hittar inte pa - visar tillverkarens anvisning
   ordagrant som etikett nar produktdata ar kand, annars noten
   "Kontrollera monteringsanvisningen".
7. Genomforing yttertak: etikett G(x) eller schakt EI60/EI30 per BFS
   2024:7 4:19. Yttemperatur <=100 C (4:14) som anmarkning.
8. Mattkedjor till vanster (A-sida):
   - Mynning over taktackning (regel: NVI3000 `nvi_over_m` fall 1/2/3).
   - Mynning over/under nock (negativ om under).
   - Avstand horisontellt till nock (fran nvi3000.avstand_till_nock_m).
9. Mattkedja hoger (B-sida): sammanlagd skorstenshojd fran bjalklag/
   fastpunkt till mynning.
10. Stag-noten: "Fristaende hojd over tak > 1,8 m - kravs stag eller
    arbetsplattform" (NVI 3000) + "max 2 m over sista stod" (Premodul).
11. Titelblock "Schematisk sektion A-A" via namnrutan (punkt 1).
12. Anmarkningar-ruta till hoger med tillverkartexter ur regelrundan +
    4:14 (<=100 C), 4:16 (>=1 m over taktackning), 4:19 (G/EI-klass).

## 3. Antaganden vid saknade indata (visas pa ritningen)

Sektionen behover tre indata som fasadflodet idag inte efterfragar:

- Antal vaningar: hamtas ur Lantmateriets `antal_vaningar` for byggnaden
  nar fastigheten laddas (se `startklart/api/lantmateriet.py`).
  Saknas -> antag `1` och skriv i anmarkningar: "Antal vaningar ej
  tillgangligt i LM; antog 1 plan. Kontrollera."
- Bjalklagstjocklek: default 0,20 m per bjalklag (vanlig regelbjalklag
  med 200 mm isolering). Skrivs ut som "Bjalklag 200 mm - antagande".
- Takkonstruktion: default `kallvind` (kallt vindsutrymme ovanfor
  overbjalklaget). Under lineart valm/sadeltak ritas ett kallvinds-
  utrymme utan golv. "Kallvind antagen - kontrollera for inredd vind".

Dessa faller inte formuleret med fler steg. De far enbart visas som
anmarkningar pa ritningen och i resultatsidans varningstext (samma
kanal som fasad-varningarna i `routes/eldstad.py` rad 1296-1328).
Nar kunden eller monitoren vet ratt matt kan sidan kompletteras i en
senare session.

## 4. Snittlinje i planritningen

Planritningen (`startklart/generators/planritning_eldstad.py`) far en
streck-prick-strecks linje som markerar sektionens plan:

- Vinkelratt mot nock.
- Gar genom rokkanalens (eller genomforingens) x-lage i det koordinat-
  system som planritningen anvander (bounds-forskjuten polygon).
- Pilhuvuden pekar ut fran byggnaden i plan.
- Text "A" vid ovre andan och "A" vid nedre andan.

Enbart denna cosmetiska andring behovs i `planritning_eldstad.py`.
Ingen ny indata - koordinater kommer fran `d['skorsten_x_m']` och
polygonens OBB-axel.

## 5. Kommunprofiler och falt som fylls

Falten "Sektionsritning" finns redan i byggr-konfigen med
`logiska_nycklar: []`. De far nycklar genom:

- `startklart/data/byggr/0114.json` rad 84: `logiska_nycklar: ['sektion']`.
- `startklart/data/byggr/0138.json` rad 78: `logiska_nycklar: ['sektion']`.
- `startklart/data/byggr/0139.json` rad 67: `logiska_nycklar: ['sektion']`.
- `startklart/data/byggr/0183.json` rad 53: `logiska_nycklar: ['sektion']`.
- `startklart/data/byggr/0184.json` rad 79: `logiska_nycklar: ['sektion']`.
- `startklart/data/byggr/0187.json` rad 72: `logiska_nycklar: ['sektion']`.
- 0136 Haninge: byggr-fil saknas idag; adderas med motsvarande falt nar
  kommunen laggs in.

`startklart/mejl/upload.py` `_ROLL_KEYS` rad 17-28 behover ingen ny
rad eftersom `logiska_nycklar` lases direkt ur byggr-konfigen (se
`upload.py` rad 161).

`startklart/mejl/upload.py` `_HANDLING_DEFAULT_ETIKETT` rad 30-38 far
`'sektion': 'Sektionsritning'`.

`startklart/merge.py` rad 22-23 har redan `'sektionsritning.png' ->
'Sektionsritning'`. Byt filnamn pa generatorns utdata till
`sektion.png` eller `sektionsritning.png` - bada mappas.

## 6. Beslutsregel: nar sektion ska genereras

Ny modul `startklart/rules/sektion.py` i sessionen efter denna:

```
def sektionsritning_niva(kommun_kod, rokkanal_typ, arendetyp='eldstad'):
    '''Analog med fasadritning_niva i startklart/rules/fasad.py.
    Returnerar 'kravs'/'valfri'/None utifran byggr-falt med
    logiska_nycklar som innehaller 'sektion'.'''
```

Resultatsidan, kundguiden, mejlet, `/api/actions/kommunkrav/{kod}`
(nytt falt `sektionsritning_niva_per_rokkanal`) och eldstads-flodet
laser harifran. JS ska inte dubblera beslutet (speglar kravet i
CLAUDE.md om fasadritningen).

## 7. Testplan

Nya tester (session efter implementation):

- `tests/test_sektion_geometri.py` - ritar en kand indata-dict och
  kontrollerar att PNG+PDF genereras, att titelblocket innehaller
  "Schematisk sektion A-A", att filstorleken ar > 0 byte.
- `tests/test_sektion_mattkedjor.py` - ritar med indata dar
  mynning_over_taktackning = 1,0 m och kontrollerar att det stralar
  ut som text i ritningen (readback via meta-dicten).
- `tests/test_sektion_antaganden.py` - saknad vaningsinfo ger en
  varning i meta.
- `tests/test_sektion_profiler.py` - verifierar att falten i
  0114/0138/0139/0183/0184/0187 har `sektion` i `logiska_nycklar` efter
  implementation.
- `tests/test_sektion_bilagor_lika.py` - speglar tester som finns
  for fasad (att resultatsidan, mejlet och guiden visar samma rad).

Befintliga tester som paverkas:

- `tests/test_byggr_fallt_falt_structurer.py` - om namnet finns; pass
  efter uppdatering.
- `tests/test_mejl_bilagor_upload.py` - raknar antalet rader; sektion
  tillkommer for 0114/0138/0139/0183/0184/0187.
- `tests/test_handlingspaket_pdf.py` - en ny sida (Sektionsritning)
  for dessa kommuner.

Regelexpert-granskning (regel 433) kravs eftersom sektion rorr
kundtext och kommunkrav. Granskningsfilen laggs vid specen for
implementation-sessionen.

## 8. Uppdelning i sessioner

- **Session X+1 (767?)**: BA. Lagg `rules/sektion.py:sektionsritning_niva`
  + `sektionsritning_niva_per_rokkanal`. Bind dem i
  `/api/actions/kommunkrav/{kod}` och i eldstads-resultatet. Inga
  byggr-andringar. Tester for regeln (mockad byggr-konfig).
  Regelexpert-granskning.
- **Session X+2 (768?)**: BB. Skriv `startklart/generators/sektion.py`
  med `rita_sektion_eldstad(d)`. Minsta innehall: bjalklag, tak,
  rokkanal, mattkedja mynning-over-taktackning, titelblock. Anropas
  i `routes/eldstad.py` nar `sektionsritning_niva` != None och
  `rokkanal_typ != 'befintlig'`. Tester for geometrin (pixelsnapshot
  eller meta-dict). Snittlinje i `planritning_eldstad.py`.
- **Session X+3 (769?)**: BC. Lagg till produkt-beroende etiketter
  (Premodul, NVI 3000) ur produktregistret. Tillverkarens avstand
  till brannbart och genomforingskrav skrivs som text pa ritningen.
  Tester for olika produkter.
- **Session X+4 (770?)**: BD. Uppdatera byggr-konfigen med
  `logiska_nycklar: ['sektion']` + `_HANDLING_DEFAULT_ETIKETT`-rad.
  Lagg till 0136 Haninge som ny byggr-profil. Uppdatera tester som
  bevakar bilaga-sedda radantal.

Ingen session gor allt. BA + BB racker for att fylla ett
"minsta krav"-flode for Tyreso och Upplands Vasby.

## 9. Rattelser efter granskning (Claude 2026-12-03)

Genomgangen av 766 (session 767) ledde till tre rattningar som galler
kommande sessioner (BA/BB/BC/BD):

- Mynningshojden hamtas ALLTID fran samma regelmotor som fasadritningen
  (NVI 3000-regeln i `startklart/rules/nvi3000.py`). Max beslut
  2026-12-03: behall NVI 3000 som sanning. Sektionsgeneratorn far
  inte ha en fast "+1,0 m over nock" som skissen under punkt 2 ovan
  antydde, utan ska lasa `nvi_over_m` och `avstand_till_nock_m` ur
  samma falt som fasadritning.py.
- Skalan i sektionsritningen ar 1:100 i Haninge (regelrundan avsnitt
  5). Samma titelblock och typsnitt som `fasadritning.py` anvands, sa
  att sektion och fasad hanger ihop visuellt.
- Falten i avsnitt 5 ovan (0139/0183/0184/0187) far nycklar
  (`logiska_nycklar: ['sektion']`) forst i session BD efter Max beslut
  - inte i 767. Session 767 lagger bara beslutsregeln
  `rules/sektion.py`; eftersom ingen byggr-fil har 'sektion' i
  logiska_nycklar idag returnerar funktionen None for alla kommuner
  tills BD kor.
