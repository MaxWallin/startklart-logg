# AVSLUTSRAPPORT Session 217

## KH — baslinje

Switch till main, HEAD-koll, FORSLAG-rader i rokror_215.csv.

```
On branch main
Your branch is up to date with 'origin/main'.
Already up to date.
d417e0d0008e1503b170a3aed100954b61ca29ca
d417e0d0008e1503b170a3aed100954b61ca29ca
```

```
output/ko/215: KLAR KOR PAGAR fortsatt.md prompt.md
```

FORSLAG-rader (ur `inbox/dop/rokror_215.csv`): 32 rader, varav 10 ur F 370-serien har TOC-prefix i kalla_rad.

```
48: F 370 Advance | 150 | 11.0 Garantibetingelser ................................26 Røykrørsdimensjon: Ø 150 mm
49: F 371 Advance | 150 | 11.0 Garantibetingelser ................................26 Røykrørsdimensjon: Ø 150 mm
50: F 371 Advance HT | 150 | 11.0 Garantibetingelser ................................26 Røykrørsdimensjon: Ø 150 mm
51: F 373 Advance | 150 | 11.0 Garantibetingelser ................................26 Røykrørsdimensjon: Ø 150 mm
52: F 377 Advance | 150 | 11.0 Garantibetingelser ................................26 Røykrørsdimensjon: Ø 150 mm
53: F 377 Advance HT | 150 | 11.0 Garantibetingelser ................................26 Røykrørsdimensjon: Ø 150 mm
54: F 378 Advance | 150 | 11.0 Garantibetingelser ................................26 Røykrørsdimensjon: Ø 150 mm
55: F 378 Advance HT | 150 | 11.0 Garantibetingelser ................................26 Røykrørsdimensjon: Ø 150 mm
71: F373 Advance | 150 | 11.0 Garantibetingelser ................................26 Røykrørsdimensjon: Ø 150 mm
72: F377 Advance | 150 | 11.0 Garantibetingelser ................................26 Røykrørsdimensjon: Ø 150 mm
```

Nyckelord: BASLINJE. Status: OK.

## KI — rättning (rokror_217.csv)

Rotorsak F 370-serien: pdfplumber limmade TOC-kolumn och brödtext på samma textrad eftersom båda ligger på samma y-koordinat i tvåkolumnslayouten. Regex `_RE_ROKROR` matchar fortfarande `Røykrørsdimensjon ... Ø 150 mm`, men kalla_rad = `line.strip()` innehöll TOC-prefixet.

Lösning i `scripts/hamta_rokror_nobb.py`:
- `_extrahera`: `kalla_rad = line[m.start():].strip()` (trimmar till keyword). Bygger också `variant_fynd: dict[variant, (sida, rad)]` genom per-sida/per-rad-scan av första 10 sidorna.
- Ny `_matcha_med_variant`: FORSLAG endast när varianten (exakt eller prefix) står i `variant_fynd`; annars OSAKER med flaggan `variant_ej_i_dokument`. Gamla `_matcha` kvar (3-tuple) för bakåtkompatibilitet med existerande tester.
- `--inga-nat`: ersätter `_hamta_pdf` så att enbart cachade PDF:er läses.
- `_UT_SESSION = rokror_217.csv` (gamla `_UT = rokror_215.csv` kvar för testet `test_ut_fil_pekar_pa_rokror_215`).

Körning:

```
Manifest-rader: 13
Jotul-rader utan rokror: 64
Skrivet: /Users/max/StartKlart/inbox/dop/rokror_217.csv
  FORSLAG: 24
  OSAKER: 0
  SAKNAS: 40
```

F 305-serien (8 rader) utgick ur listan eftersom session 214 skrivit `rokror_diameter_mm=150` till Neon för dem.

FORSLAG efter rättning (clean kalla_rad):

```
40: F 370 Advance | 150 | Røykrørsdimensjon: Ø 150 mm
41: F 371 Advance | 150 | Røykrørsdimensjon: Ø 150 mm
42: F 371 Advance HT | 150 | Røykrørsdimensjon: Ø 150 mm
43: F 373 Advance | 150 | Røykrørsdimensjon: Ø 150 mm
44: F 377 Advance | 150 | Røykrørsdimensjon: Ø 150 mm
45: F 377 Advance HT | 150 | Røykrørsdimensjon: Ø 150 mm
46: F 378 Advance | 150 | Røykrørsdimensjon: Ø 150 mm
47: F 378 Advance HT | 150 | Røykrørsdimensjon: Ø 150 mm
```

Variantfynd per FORSLAG (sida + rad i cachad PDF):

```
F 162 -> p1 'Jøtul F 162 Jøtul F 162 C Jøtul F 163 Jøtul F 163 C'
F 163 C -> p1 'Jøtul F 162 Jøtul F 162 C Jøtul F 163 Jøtul F 163 C'
F 230 -> p1 'Jøtul F 230'
F 232 -> p1 'Jøtul F 232 Jøtul F 233 Jøtul F 234 Jøtul F 235'
F 233 -> p1 'Jøtul F 232 Jøtul F 233 Jøtul F 234 Jøtul F 235'
F 370 Advance -> p1 'Jøtul F 370 Advance'
F 371 Advance HT -> p2 'Ildstedets modelvarianter Jøtul F 371 Advance, Jøtul F 371 Advance HT'
F 373 Advance -> p2 'Eldstadens modellvarianter Jøtul F 373 Advance,'
F 377 Advance HT -> p2 'Tulisijan mallitunnisteet Jøtul F 377 Advance, Jøtul F 377 Advance HT'
F 378 Advance HT -> p2 'Jøtul F 378 Advance, Jøtul F 378 Advance HT'
F 400 ECO -> p2 'Ildstedets modellvarianter Jøtul F 400' (prefix)
F 602 ECO -> p2 'Ildstedets modellvarianter Jøtul F 602' (prefix)
```

Fem stickprov med källrad ordagrant (2 ur F 370-serien):

1. Jøtul F 162 — `Røykrørsdimensjon: Ø150 mm/ Ø150 mm/` (sida 7)
2. Jøtul F 230 — `Røykrørsdimensjon: Ø 150 mm` (sida 4)
3. Jøtul F 370 Advance — `Røykrørsdimensjon: Ø 150 mm` (sida 5)
4. Jøtul F 371 Advance HT — `Røykrørsdimensjon: Ø 150 mm` (sida 5)
5. Jøtul F 602 ECO — `Røykrørsdimensjon: Ø 125 mm/123 cm2 tverrsnitt` (sida 8)

Ingen HTTP-trafik: `--inga-nat` ersätter `_hamta_pdf` med en version som bara läser cache; sex PDF:er cachade under `inbox/dop/nobb/`.

Nya tester (8 st) i `tests/test_hamta_rokror_217.py`:

```
tests/test_hamta_rokror_217.py tests/test_hamta_rokror_215.py tests/test_hamta_rokror_nobb.py
31 passed in 6.18s
```

Fallna kommandon under utvecklingen (fångade av k.sh/granska.py):
- `2026-10-20T08:42:21Z` python3 -m pytest tests/test_hamta_rokror_217.py -q — 1 failed (OSAKER-testet föll innan jag tog bort serie-check-kravet i `_matcha_med_variant`).
- `2026-10-20T08:43:14Z` python3 -m pytest tests/test_hamta_rokror_217.py tests/test_hamta_rokror_215.py tests/test_hamta_rokror_nobb.py -q — 6 failed (när `_matcha` tillfälligt bytte signatur till 6-tuple innan den bakåtkompatibla splittningen).

Båda är åtgärdade: `_matcha` ligger kvar som 3-tuple, `_matcha_med_variant` är ny.

Nyckelord: rokror_217.csv. Status: OK.

## KJ — avslut (granska)

Hela sviten mot standardserver:

```
1 failed, 2349 passed, 1 skipped, 54 warnings in 1735.16s (0:28:55)
FAILED tests/test_knapp_efter_utskick.py::test_andrad_kundinfo_aktiverar_knappen
```

Omkörning i isolation:

```
tests/test_knapp_efter_utskick.py::test_andrad_kundinfo_aktiverar_knappen
1 passed in 85.77s (0:01:25)
```

AVVIKELSE: instabil Playwright-test (samma mönster som 116/209/211/212/214/216).

`tests/test_docs_storlek.py`: `5 passed in 0.07s`.

Commit + push:

```
[main d9752b3] fix(session217): rattar kalla_rad for F 370-serien och lagger till variantkontroll
 5 files changed, 222 insertions(+), 40 deletions(-)
 create mode 100644 tests/test_hamta_rokror_217.py
To https://github.com/MaxWallin/StartKlart.git
   d417e0d..d9752b3  main -> main
```

spegla_docs:

```
Speglat 32 filer till /Users/max/StartKlart/output/docs
```

Server stoppad:

```
lsof -i :8000  (exit=1, inga rader)
```

granska.py:

```
SKREV /Users/max/StartKlart/output/granskning/217.md
```

Fallna kommandon i `output/granskning/217.md` (motsvarar k.log-tidsstämplar):
- `2026-10-20T08:42:21Z` python3 -m pytest tests/test_hamta_rokror_217.py -q (1 failed, 6 passed)
- `2026-10-20T08:43:14Z` python3 -m pytest tests/test_hamta_rokror_217.py tests/test_hamta_rokror_215.py tests/test_hamta_rokror_nobb.py -q (6 failed, 24 passed)
- `2026-10-20T09:00:03Z` ls docs/status_arkiv.md (granska loggade felkoden från föregående pytest-rad som sista rad för denna; kommandot i sig returnerade exit=0, men k.log kopplade fel sista rad)
- `2026-10-20T09:21:02Z` lsof -i :8000 (ingen process på porten — det är den förväntade statusen efter server stop)

VPS: ej kontrollerad (inga serverkommandon).

Nyckelord: granska. Status: OK.

## Förslag

1. Lägg till kolumnerna `variant_sida` + `variant_rad` i `inbox/dop/rokror_<NNN>.csv` så att granskaren slipper öppna docs/ref för att verifiera variantfyndet (idag syns bara i stdout + manuellt kopierat i docs).
2. `_RE_VAR` i `scripts/hamta_rokror_nobb.py` tappar bokstavs-varianter som `C` när det följs direkt av `Jøtul` på samma rad (`Jøtul F 162 Jøtul F 162 C ...` ger `F 162` före `F 162 C`); fungerar för prefix-match men skulle falla om ett dokument saknar den exakta `C`-raden. Lägg till en förutseende typ-regex som backar om nästa token är `Jøtul`.
3. Överväg att utvidga `_matcha_med_variant` med variant-aliasing i manifestet (`F 400 ECO` ↔ titelns `F 400`) så prefix-match inte behövs för serier där titelsidan inte namnger ECO-varianten explicit.

## HEAD

```
HEAD lokalt : d9752b39d741258b363695e16c0d6666c3395a62
origin/main : d9752b39d741258b363695e16c0d6666c3395a62
VPS         : ej kontrollerad
```
