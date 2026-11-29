# Session 693 - Avslutsrapport

## BGS - nulage

### 1. Var bestams vilka kommuner som ar valbara (server + klient)

```
Klient (static/js/kommuner.js):
  rad 1-291: var KOMMUNER = [{kod:'0114',namn:'Upplands Vasby'}, ...]  290 kommuner hardkodade
  rad 297:   var PILOTKOMMUNER = ['0115','0117','0123','0160','0162','0163','0186','0188','2321','2380','2580']
  rad 313-333: (IIFE) KOMMUN_KOD byggs, selekt-listor fylls:
    'rv-kommun': pilotSorted (11), 'kb-kommun': sorted (290),
    'eld-kommun': pilotSorted (11), 'sol-kommun': sorted (290)

Server (startklart/config/__init__.py):
  rad 40: from ..kommuner.profil import alla_profiler as _alla_profiler
  rad 43-50: _pilotkommuner_fran_profiler() laser profiler med pilot=true, ordningar 0115/0117/0160/0162/0188 forst
  rad 53: PILOTKOMMUNER = _pilotkommuner_fran_profiler()  (11 koder idag)
  rad 75: PILOTKOMMUNER_TEXT = _pilotkommuner_text_fran_profiler()
  rad 105: KOMMUNNAMN = _kommunnamn_med_profiler()  (18 OVRIGA + alla profiler)

Server-vallar (startklart/routes):
  eldstad.py:672  if kommun_kod not in _PILOTKOMMUNER: raise 422 _PILOT_TEXT  (generate/eldstad)
  eldstad.py:1702 if kommun_kod not in _PILOTKOMMUNER: raise 422 _PILOT_TEXT  (fasad_forhandsvisning)
  rivning.py:246  if kommun_kod not in _PILOTKOMMUNER: raise 422 _PILOT_TEXT  (generate/rivning)

Profilfiler (startklart/data/kommuner):
  11 pilot: 0115, 0117, 0123, 0160, 0162, 0163, 0186, 0188, 2321, 2380, 2580
  + _grund.json
```
Status: OK

### 2. Hur lagras niva per kommun i dag; vad hander utan egen profil

```
Falt: topp-niva-nyckel 'niva' i startklart/data/kommuner/<kod>.json (0-3). _grund.json har ingen 'niva' i topp (bara i inner 'dop_skorsten.niva' = 'kalla_saknas'; inte samma begrepp).

grep '"niva"' i topp (via '  "niva":'):
  0115: 3, 0117: 3, 0123: 2, 0160: 3, 0162: 3, 0163: 2, 0186: 2, 0188: 3, 2321: 2, 2380: 2, 2580: 2

Validering (startklart/kommuner/profil.py:52-56):
  if 'niva' in data: int 0-3 (optional)

API:
  profil.niva(kod)  returnerar int(profil.get('niva', 0)); 0 om ProfilFel (kommun saknar profil).

Anvandning i produktkod:
  Inget. grep 'profil.niva(' och 'from .kommuner.profil import niva' gav enbart tester:
    tests/test_grundprofil_620.py:61,65
    tests/test_skillnadsprofiler_635.py:84-85

Kommun utan egen profil:
  las_profil(kod) -> raise ProfilFel (filen saknas).
  Men PILOTKOMMUNER-vallen i eldstad.py:672,1702 och rivning.py:246 svarar 422 innan profilen slas upp.
  Om vallen tas bort: koden i eldstad.py anropar _handling_niva (mejl/upload.py:102) och _bygg_fasad_dict som laser profil — dessa skulle kasta ProfilFel idag. Maste losas via merge med _grund eller minimal profil per kommun.
```
Status: OK

### 3. Vilka tester laser pilotkommun-listan

```
PILOTKOMMUNER-grep (hardkodad eller importerad):
  tests/test_pilotkommuner_180.py:17  _TEXT (ordagrann)
  tests/test_pilotkommuner_180.py:18-20 _PILOT_NAMN (11 namn)
  tests/test_pilotkommuner_180.py:65,68,76,78 asserts opts == _PILOT_NAMN
  tests/test_pilotkommuner_180.py:92-97 test_generate_0180_ger_422
  tests/test_pilotkommuner_180.py:100-107 test_fasad_forhandsvisning_0180_ger_422
  tests/test_pilotkommuner_180.py:110-115 test_generate_0160_ger_inte_422
  tests/test_pilotkommuner_180.py:118-124 test_fasad_forhandsvisning_0160_ger_inte_422
  tests/test_rivning_pilot_223.py:24  assert sorted(PILOTKOMMUNER) == 11 koder
  tests/test_rivning_pilot_223.py:52  assert detail == PILOTKOMMUNER_TEXT
  tests/test_kommunprofil_571.py:76   assert list(PILOTKOMMUNER) == 11 koder
  tests/test_kommunprofil_571.py:77   PILOTKOMMUNER_TEXT ordagrann
  tests/test_pilotkontroll_657.py:17  assert len(profil_kommuner()) >= 11
  tests/test_kommunprofil_{2321,2380,2580}_*.py:assert KOD in PILOTKOMMUNER
  tests/test_kommunnamn_241.py:73,83,95,105  for kod in PILOTKOMMUNER
  tests/test_kommunprofil_572.py:79,141,155
```
Status: OK

### 4. Spar - pilotsparr, tak 12 kommuner/dygn, larm 6 kommuner/dygn

```
Pilotsparr (startklart/routes/pilotkod.py:104, static/js/pilot.js:30,47):
  Cookie-baserad; paverkas INTE av antal valbara kommuner.

TAK_KOMMUNER_PER_DYGN=12 (startklart/config/__init__.py:118):
  startklart/skydd/tak.py:69-78 rakna_kommun(pid, kod); returnerar True och 429 om >12 unika kommuner per pilotkod/dygn.
  In-memory per process; nollstalls per dygn (Europe/Stockholm).

LARM_KOMMUNER_PER_DYGN=6 (startklart/config/__init__.py:119):
  startklart/skydd/larm.py:115-116 larmar nar antal_kommuner >=6 for en pilotkod/dygn.

Effekt av 290 valbara kommuner:
  Skyddet raknar per pilotkod, inte per kommunlistans langd. En kompromitterad pilotkod som idag skulle kunna prova 11 kommuner skulle vid 290 valbara kunna prova fler - men larmet trillar redan vid 6. Inga kodandringar behovs; dokumentera in larmbilagan.
```
Status: OK

### 5. Rakna 120/170 ur 685-datat

```
Kriterium (scripts/skordare_290/_290_rapport_lib.py:49-65):
  niva1_kandidat <=> r['eldstadsspecifik'] AND len(skord_ord_set(bilagor) & GRUND) >= 3
  GRUND = {'situationsplan','planritning','fasadritning','prestandadeklaration','kontrollplan'}

Resultat (egen omrakning over 290 filer):
  tot=290  n1=120  n0=170

Pilotoverlapp:
  Pilot-kommuner som ar niva1_kandidat: 7 (0115=5, 0117=4, 0123=3, 0186=3, 0188=3, 2321=5, 2580=5)
  Pilot-kommuner som INTE ar niva1_kandidat: 4 (0160 e=True n=2, 0162 e=True n=2, 0163 e=False n=0, 2380 e=False n=0)

Fordelning for 290:
  11 pilot (behaller nuvarande niva 2-3)
  113 nya niva 1 (120 niva1_kandidat - 7 pilot)
  166 nya niva 0 (170 ej-kandidat - 4 pilot)
  Summa: 11 + 113 + 166 = 290
```
Nyckelord: nulage
Status: OK

## BGT - forslag

Plan skriven till output/kartlaggning_693/plan.md (9070 bytes). Innehaller:
- a) 290 valbara: byt `eld-kommun: pilotSorted` till `sorted` i static/js/kommuner.js:316-317; ta bort/mjuka upp 422-vallarna i startklart/routes/eldstad.py:672,1702 (rivning kvar som pilot-only).
- b) Niva per kommun via nya minimala kommunprofiler (`startklart/data/kommuner/<kod>.json` for de 279 ovriga, med `niva: 0|1` ur 685-kriteriet; `byggr: _grund.json`). Rekommendation: en profil per kommun hellre an parallell datastruktur.
- c) Platshallare `VARNING_NIVA_0` / `VARNING_NIVA_1` i ny modul `startklart/mejl/niva_varning.py`; renderas i formularet (nytt DOM-element efter kommunval), mejlet (upload.py konkatenerar) och guiden (via niva_varning.py; kundguide_layout.py rors inte). PDF-forsattsblad enbart om Max vill (kraver andring i filnamnsregeln).
- d) Berorda tester (ingen andring i den har sessionen): test_pilotkommuner_180.py, test_rivning_pilot_223.py, test_kommunprofil_571.py, test_pilotkontroll_657.py, test_fasad_niva.py. Nya tester: alla 290 valbara i eld-kommun, profil.niva() for 113/166, niva-varning lika pa resultatsida/mejl/guide.
- e) Risker: pilot-downgrade om 685-kriteriet appliceras pa pilot (fix: pilotprofilerna rors inte), tak/larm skyddar fortfarande per pilotkod, kundflodes-reklamationsrisk vid niva 0, e-tjanstlank saknas for kommuner utan profil - loses via minimal profil per kommun.
- f) Uppdelning: 5 sessioner (data, server, frontend, text, valfritt PDF). Varje session kraver Max godkann for deploy.

Oppet for Max: exakt text VARNING_NIVA_0/1, rivning kvar som pilot-only?, PDF-forsattsblad behovs?, hoja TAK/LARM?, bekrafta att 0160/0162/0163/2380 behaller sin niva.

```
Spara: /Users/max/StartKlart/output/kartlaggning_693/plan.md (9070 bytes)
```
Nyckelord: SAMLAT
Status: OK

## Forslag

1. Nasta session: bygg `scripts/bygg_niva_279.py` som skriver 279 minimala kommunprofiler (data, inte kod). Start i las-bar lage; verifiera mot `tests/test_pilotkommuner_180.py`-forvantningar.
2. Bestam text for VARNING_NIVA_0 / VARNING_NIVA_1 innan frontend-session, sa text och funktion kan goras i samma deploy.
3. Overvag separat flaggsyntetisering i 685-kriteriet: 4 pilotkommuner missar 685-kriteriet (0160 har bara 2 ord i skord). Kan vara 685-rapportens ordmatchning som inte fangar formuleringarna "Produktblad/specifikation" (Taby) eller att Ostersund saknar eldstadsspecifik sida. Flagga som "verifierad genom pilotgranskning i stallet for skord".
4. Lat `tests/test_pilotkontroll_657.py:17` (`>= 11`) bli `>= 290` nar profilerna finns - testet triggar inte idag men behovs som regress-rail.

## HEAD

```
HEAD lokalt:  28aafad5cd5e49dd1806d8f5d51a52fa9c6e319d (Ko 689: A-matt mats fran oklampad placering)
origin/main:  f75f165fbed2208eb0e0b7ff8bf022be0d9258eb (Ko 687)
git status:   On branch main, ahead of 'origin/main' by 1 commit, nothing to commit, working tree clean
VPS:          ej kontrollerad (las-bar session)
```
