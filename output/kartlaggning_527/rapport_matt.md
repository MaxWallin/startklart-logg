# Kartlaggning 527 - skorstenens verkliga yttermatt

Datum: 2026-11-14. Bara lasning: SELECT mot Neon + lokala PDF:er under output/dop/.

## 1. Produkt-tabellen (Neon)

Tabell: `produkt` (migrationer 001/002/003).

Kolumner:
- id (uuid)
- typ (text, = 'skorsten' for skorstensmodeller)
- tillverkare (text) - legal entity
- varumarke (text) - market brand
- modell (text)
- en_standard (text) - t.ex. 'EN 1856-1:2009'
- specs (jsonb) - all tekniska data lagras har
- status (text) - 'skelett' | 'kandidat' | 'verifierad'
- kalla (text), verifierad_av, verifierad_datum, skapad

Antal skorstensrader: **27** (10 verifierad, 17 kandidat).

Ingen dedikerad kolumn for yttermatt/bredd/diameter finns pa tabellniva.

I `specs` (jsonb) forekommer narliggande nycklar:
- `rokror_diameter_mm` (16/27 ≈ 59 %): INRE diameter pa rokroret (liner). Ej yttermantel.
- `stos_ytterdiameter_mm`: anvands i eldstadsposter (typ='eldstad'), ej i skorstensposter. Avser anslutningsstosens ytterdiameter, ej skorstenens mantel.
- `installationsbeteckningar` med `isolering_mm`: finns for Schiedel PERMETER SMOOTH (25 eller 50 mm) men inte for manga andra; kan inte ensamt ge yttermatt utan inner.

**Fyllnadsgrad for faltet som narmast motsvarar "yttermatt pa mantel": 0/27 (ingen rad har det idag).**

## 2. Verkligt yttermatt per modell

Se `matt.csv`. Sammanfattning:

| Modell | Status | Form | Yttermatt (m) | Kalla |
|---|---|---|---|---|
| NVI 3000 | verifierad | rund | **0,224** | RISEFR 120-0264 s.2 avsn. 3 |
| NVI 2000 T450 Combi | kandidat | rund | **0,265** | RISEFR 120-0232 s.2 avsn. 3 |
| NVI Bastu 3000 | kandidat | rund | saknas | - |
| NVI 2000 T450 | kandidat | rund | saknas | RISEFR 120-0261 s.2 anger isolering 60 mm men ej inner/outer |
| NVI 2000 T600 | kandidat | rund | saknas | samma |
| NVI 3000 Combi | verifierad | rund | saknas | DoP-nr delas med NVI 3000; separat RISEFR-rad for Combi saknas |
| Premodul 130 / 150 / 200 | verifierad | rund | saknas | iav_Premodul_*.pdf listas i specs men ej lokalt |
| Schiedel PERMETER 25 (alla Bet.) | kandidat | rund | saknas | DoP saknar yttermatt; ingen katalog lokalt |
| Schiedel PERMETER SMOOTH 130-200 | verifierad | rund | saknas | DoP saknar yttermatt; ingen katalog lokalt |
| Schiedel PERMETER SMOOTH AIR 120-200 | kandidat | rund | saknas | ingen DoP/katalog lokalt |

Citat for de tva funna:

- **NVI 3000** (RISEFR 120-0264 s.2):  
  "Diameter pa innvendig roykror oppgis til 125 mm med godstykkelse 0,80 mm. Tilsvarende verdier for ytterror oppgis til henholdsvis 224 mm og 0,60 mm."

- **NVI 2000 Combi** (RISEFR 120-0232 s.2):  
  "NVI2000 Combi er en stalskorstein med doble vegger med diameter henholdsvis 150 mm og 265 mm."

Observera skillnaden mellan rorets ytterdiameter (det som star i RISEFR som "ytterror") och en eventuell mantel/inklädnad som syns i fasaden. For NVI 2000 och NVI 3000 verkar ingen separat mantel finnas - bara dubbelväggigt ror med isolering mellan. Yttermattet i fasaden = rorets ytterdiameter. For Schiedel PERMETER SMOOTH ligger en ytterkappa runt isoleringen; yttermattet skulle vara innerdiameter + 2 * isolering + 2 * kappatjocklek, men varken total matt eller kappatjocklek finns i hamtade dokument.

## 3. Hur ritningen far mattet idag

**Fasadritning** (`startklart/generators/fasadritning.py`):

- Rad 23: modulkonstant `_SKORSTEN_BREDD_M = 0.5` (0,50 m).
- Rad 230-234: hjalpfunktion `_skorsten_bredd_matt_m(d)`. Laser `d['skorsten_bredd_m']` om nyckeln finns (None -> inget matt ritas); annars fallback till konstanten 0,50. Det tar bara emot matt via input-dict till `rita_fasadritning` - ingen koppling till produktregistret.
- Konstanten `_SKORSTEN_BREDD_M` anvands direkt (inte via hjalpfunktionen) pa rad 253, 274, 304, 1089, 1214, 1216, 1226-1229, 1233-1234, 1248-1249, 1365-1368, 1408-1409 for att faktiskt rita skorstenens kontur i vyerna. Mattsattningen (text "Skorsten X,XX m") pa rad 1326-1327 och 1411-1412 anvander dock `_bredd_val` fran hjalpfunktionen.
  
  Konsekvens: om caller skickar `skorsten_bredd_m = 0.30` ritas mattlinjen med texten "Skorsten 0,30 m" men den faktiska skorstenen i vyerna ritas fortfarande 0,50 m bred. Detta ar redan en diskrepans.

- Session 410 regel-modul (`startklart/rules/skorsten_genomforing.py`): laser `skorsten_ytterdiameter_m` ur `data/regler/skorsten_genomforing.json` (=0.5 idag, status='utkast'), anvands bara for sneddragningsberakning, inte for ritningens bredd.

**Planritning** (`startklart/generators/planritning_eldstad.py`): skorstenen ritas som en enda punkt (`'o'`-marker pa rad 67-68), ingen bredd eller djup anvands. Rad 63-64 placerar skorstenen; rad 65-66 drar rokkanalen som streckad linje fran eldstad till skorsten.

**Fasadritning v2** (`startklart/generators/fasadritningar.py`): grep visade ingen anvandning av `_SKORSTEN_BREDD_M` dar; alternativ ritmotor som ej anvander bredden.

**Var ett per-modell-varde skulle in**:
- Caller (resolvern som anropar `rita_fasadritning`) bor slå upp skorstensmodellen i produkt-tabellen och skicka in `skorsten_bredd_m` (bredd) och eventuellt `skorsten_djup_m` (for runda: samma; for rektangulara: olika) i input-dict.
- Konstanten `_SKORSTEN_BREDD_M` behalls som default men alla ritfunktioner (rad 253-304, 1089-1248, 1365-1409) bor gå via hjalpfunktionen `_skorsten_bredd_matt_m(d)` for att resolve faktiskt varde per ritning.
- Alternativt infors en modul `startklart/rules/skorsten_matt.py` som laser varden fran produkt-tabellens specs och faller tillbaka pa 0,50 m nar matt saknas.

## 4. Forslag (Max beslutar)

### Kolumn

Nytt specs-falt per skorstensrad (inga schemaandringar; bara jsonb-nycklar):
- `yttermatt_form` = `'rund'` | `'rektangular'`.
- `yttermatt_bredd_m` = decimaltal (bredd i fasaden; for runda = ytterdiametern).
- `yttermatt_djup_m` = decimaltal (djup; for runda = samma varde).
- `kalla_falt.yttermatt_bredd_m` = ovanfor matta citatet (regel 434).

Att lagga till det i specs-jsonb undviker schemaandring, foljer befintligt monster (sa som `rokror_diameter_mm` ligger idag).

### Migrering

Ingen tabellmigrering behovs (specs ar jsonb). Datamigrering:
- Skriv till specs for de tva modeller dar matt finns: NVI 3000 (0,224), NVI 2000 Combi (0,265).
- Lamnas tomt for ovriga (27 - 2 = 25 rader utan matt).
- Kravmanual fore skrivning: regel 434 kraver `kalla_falt` + `kontrollerad_av` + status; exempelpatch bor foljas av `scripts/skriv_*_527.py` med `--apply --bekrafta 2`.

### Tester

1. Ny enhetstest: `tests/test_skorsten_matt_527.py` som bygger ett input-dict till `rita_fasadritning` med `skorsten_bredd_m=0.224` for NVI 3000 och kontrollerar att alla fyra konturhorn (xl, xr) och mattlinjen i bada vyerna anvander 0,224, inte 0,5.
2. Utok `test_fasad_bredd_526.py` (`_har_bredd_matt`) med fall `skorsten_bredd_m=0.224` och `0.265` sa att mattsattningen ger "Skorsten 0,22 m" respektive "Skorsten 0,27 m" (tva decimaler).
3. Regression: `test_fasadritning_tva_blad_501.py` och `test_genomforing_410.py` som anvander konstanten direkt bor flyttas till hjalpfunktionen och bekrafta kompatibilitet nar matt saknas (defaultar till 0,50).
4. Integrationstest: `tests/test_resolver_skorsten_matt_527.py` som bygger dict fran produktregistrets specs och verifierar att `skorsten_bredd_m` kommer med nar faltet finns, annars None (ritar inte mattet).

### Vad ritningen visar nar matt saknas

Tre alternativ (Max valjer):

A. **Behall dagens falltillbaka pa 0,50 m** och rita mattet "Skorsten 0,50 m" oavsett modell. Enkelt, men riskerar missvisande text pa ritningen.

B. **Rita konturen med 0,50 m men utan mattsattning** nar yttermatt saknas (callern skickar `skorsten_bredd_m=None` for att undertrycka mattet; `_skorsten_bredd_matt_m` returnerar redan None i detta fall). Konturen ritas med defaultkonstanten men ingen text med metermatt skrivs. Minsta andringen; dolju vad vi inte vet.

C. **Visa "Skorsten (yttermatt ej fastställt)" i textblocket** och rita konturen med 0,50 m. Tydligast for lovhandläggaren. Kraver ny textformattering men bara i fasadritning.py.

Rekommenderas B som default tills matt kan fyllas i for fler modeller; vid riskkanslig kommun (Danderyd, session 526) kan alternativ C aktiveras per kommunkrav.

## Kallor

- Neon: SELECT mot `produkt` (typ='skorsten') 2026-11-14.
- RISEFR 120-0264: `output/dop/nvi/nvi_produktdok_file_161_RISEFR_120-0264.pdf` s.2 avsn. 3.
- RISEFR 120-0232: `output/dop/nvi/nvi_produktdok_file_154_RISEFR_120-0232.pdf` s.2 avsn. 3.
- RISEFR 120-0261: `output/dop/nvi/nvi_produktdok_file_145_RISEFR_120-0261.pdf` s.2 (otillrackligt for yttermatt).
- Kodreferens: `startklart/generators/fasadritning.py` rad 23, 230-234, 1323-1327, 1406-1412; `startklart/generators/planritning_eldstad.py` rad 63-70; `data/regler/skorsten_genomforing.json`.
