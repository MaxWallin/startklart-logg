# Avslutsrapport Session 527 - Kartlaggning: skorstenens verkliga yttermatt

Datum: 2026-11-14. HEAD: 72d2618. Bara lasning.

## ADN - kartlaggning

Status: OK

Nyckelord: matt.csv

Resultat sparat:
- `output/kartlaggning_527/rapport_matt.md` (full kartlaggning med 4 avsnitt + kallor)
- `output/kartlaggning_527/matt.csv` (28 rader: rubrik + 27 skorstensmodeller)

### 1. Produkt-tabellens kolumner och fyllnadsgrad

Tabell: `produkt` (migrationer 001/002/003). Ingen dedikerad kolumn for yttermatt.

```
# produkt-kolumner:
  id uuid
  typ text
  tillverkare text
  modell text
  specs jsonb
  status text
  kalla text
  verifierad_av text
  verifierad_datum timestamp with time zone
  skapad timestamp with time zone
  en_standard text
  varumarke text
```

Antal rader typ='skorsten':

```
antal skorstensrader: 27

status-fordelning:
  kandidat 17
  verifierad 10
```

Narliggande nycklar i `specs` (jsonb):

```
rokror_diameter_mm 16   (INRE diameter pa rokroret - ej yttermantel)
stos_ytterdiameter_mm 0 (anvands bara pa typ='eldstad')
installationsbeteckningar 11 (innehaller isolering_mm for Schiedel SMOOTH)
```

Ingen rad har ett falt som direkt motsvarar "skorstenens yttermatt pa mantel":

```
Fyllnadsgrad for yttermatt-falt: 0/27
```

### 2. Verkligt yttermatt per modell

Se `output/kartlaggning_527/matt.csv`. Tva modeller har kalla:

```
NVI 3000;rund;0,224;0,224;output/dop/nvi/nvi_produktdok_file_161_RISEFR_120-0264.pdf s.2 avsn. 3;"Diameter pa innvendig roykror oppgis til 125 mm med godstykkelse 0,80 mm. Tilsvarende verdier for ytterror oppgis til henholdsvis 224 mm og 0,60 mm."
NVI 2000 T450 Combi;rund;0,265;0,265;output/dop/nvi/nvi_produktdok_file_154_RISEFR_120-0232.pdf s.2 avsn. 3;"NVI2000 Combi er en stalskorstein med doble vegger med diameter henholdsvis 150 mm og 265 mm."
```

Ovriga 25 rader: `saknas` (NVI Bastu 3000, NVI 2000 T450, NVI 2000 T600, NVI 3000 Combi, Premodul 130/150/200, Schiedel PERMETER 25 x7, PERMETER SMOOTH 130-200 x5, PERMETER SMOOTH AIR 120-200 x6).

### 3. Hur ritningen far mattet idag

```
startklart/generators/fasadritning.py:23:   _SKORSTEN_BREDD_M = 0.5
startklart/generators/fasadritning.py:230:  def _skorsten_bredd_matt_m(d):
startklart/generators/fasadritning.py:253,274,304,1089,1214,1216,1226-1234,1248-1249,1365-1368,1408-1409: anvander konstanten direkt for att rita konturen
startklart/generators/fasadritning.py:1323-1327, 1406-1412: anvander hjalpfunktionen for mattsattningstext
startklart/generators/planritning_eldstad.py:67-68: skorstenen ritas som en 'o'-marker, ingen bredd anvands
data/regler/skorsten_genomforing.json:17: skorsten_ytterdiameter_m=0.5 (bara for sneddragningsregel 410, status=utkast)
```

Konsekvens: hjalpfunktionen `_skorsten_bredd_matt_m` tar emot `d['skorsten_bredd_m']` idag, men konturen ritas alltid med konstanten 0,50 - mattsattning och kontur kan komma isar.

Ett per-modell-varde bor foras in dar input-dict byggs (resolvern / `rita_fasadritning`-callers), och alla direkt-referenser till `_SKORSTEN_BREDD_M` i rittfunktionerna bor ersattas med `_skorsten_bredd_matt_m(d)` (fallback 0,50 kvarstar).

### 4. Forslag (Max beslutar)

- Kolumnnamn: specs-jsonb-nycklar `yttermatt_form`, `yttermatt_bredd_m`, `yttermatt_djup_m` + `kalla_falt.yttermatt_bredd_m`. Ingen tabellmigrering.
- Datamigrering: tva rader kan fyllas pa (NVI 3000, NVI 2000 Combi) via `scripts/skriv_*_527.py --apply --bekrafta 2`. 25 rader forblir tomma.
- Tester: `tests/test_skorsten_matt_527.py` + utokat `tests/test_fasad_bredd_526.py` + ersatt direktreferenser till konstanten med hjalpfunktionen i 501/410-tester.
- Nar matt saknas: tre alternativ (A behall 0,50, B rita utan mattsatt text, C visa "yttermatt ej fastställt"). Rekommendation: B default, C per kommun.

## ADO - avslut

Status: OK

Nyckelord: granska

Rapporten skriven till bade `output/kartlaggning_527/rapport_matt.md` och `output/korningar/527/rapport.md`. Inga commits.

```
granska
```

## Forslag

- Innan skrivning till Neon for NVI 3000/NVI 2000 Combi bor en spec skapas som beskriver 434-krav (kalla_falt + kontrollerad_av + status; detta ar dock produktdata, inte regler).
- Om Max vill borja fylla pa fler modeller, skicka installationsanvisning-PDF:er for Premodul 130/150/200 och Schiedel PERMETER SMOOTH till `output/dop/` sa kan en forlangd kartlaggning genomforas.
- Byt den direkta anvandningen av `_SKORSTEN_BREDD_M` pa rad 253-304, 1089-1248, 1365-1409 till hjalpfunktionen `_skorsten_bredd_matt_m(d)` for att konturen och mattsattningen alltid foljs at.

## HEAD

```
HEAD lokalt:  72d2618352e7d71cbf360dd3a0e2dc05eba61448
origin/main:  72d2618352e7d71cbf360dd3a0e2dc05eba61448
VPS:          ej kontrollerad (sparr mot ssh)
```
