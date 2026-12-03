# Session 747 - Fas B valbara: STOPP fore commit

Spec: /Users/max/StartKlart/output/spec/747_fasB_pilot.md (2273 bytes OK)
Ko: output/ko/747/ (PAGAR, ej KLAR/AVBRUTEN - endast denna session)
Main lika med origin/main vid start: 6b87438...

## BMI - pilot pa

Status: OK (filandringar) / EJ KORD (formular-kontroll i browser)

Pilot-flaggan satt till true i 7 kommunprofiler och PILOTKOMMUNER-listan utokad i static/js/kommuner.js.

```
startklart/data/kommuner/0114.json:  "pilot": true
startklart/data/kommuner/0139.json:  "pilot": true
startklart/data/kommuner/0183.json:  "pilot": true
startklart/data/kommuner/0184.json:  "pilot": true
startklart/data/kommuner/0187.json:  "pilot": true
startklart/data/kommuner/0191.json:  "pilot": true
startklart/data/kommuner/0380.json:  "pilot": true
```

Valbarheten styrs pa tre stallen (ingen env-variabel):

1. `startklart/data/kommuner/<kod>.json` falt `pilot` - kallan som backend lasa via `startklart/kommuner/profil.py:alla_profiler()` och `startklart/config/__init__.py:_pilotkommuner_fran_profiler()` (bygger PILOTKOMMUNER-listan).
2. `static/js/kommuner.js:297` - hardkodad `var PILOTKOMMUNER = [...]`. Frontend filtrerar `eld-kommun` och `rv-kommun` dropdowns via denna lista (`kommuner.js:315`).
3. `scripts/pilotklart.py` MATRIS - matris for kontrollkor.

Backend-verifiering:

```
bash scripts/k.sh python3 -c "from startklart.config import PILOTKOMMUNER, PILOTKOMMUNER_TEXT; print(list(PILOTKOMMUNER))"
['0115', '0117', '0160', '0162', '0188', '0114', '0123', '0139', '0163', '0183', '0184', '0186', '0187', '0191', '0380', '2321', '2380', '2580']
```

Frontend-verifiering (statisk JS):

```
Antal: 18
Koder: ['0114', '0115', '0117', '0123', '0139', '0160', '0162', '0163', '0183', '0184', '0186', '0187', '0188', '0191', '0380', '2321', '2380', '2580']
Nya 7: ['0114', '0139', '0183', '0184', '0187', '0191', '0380']
Gamla 11: ['0115', '0117', '0123', '0160', '0162', '0163', '0186', '0188', '2321', '2380', '2580']
```

Formularets kommunval i browser EJ KORD (ingen server startad i sessionen; den statiska JS ar verifierad listmassigt).

Nyckelord: pilot

## BMJ - pilotkontroll pa riktigt

Status: STOPP - 5 FAIL i Fas B-kommunerna. Rotorsaken ligger i filer utanfor tillatna listan.

Kommando: `python3 scripts/pilotklart.py --alla --ut output/korningar/747/pilotklart`

Totalt: 12/18 PASS, 5 FAIL, 1 KAND LUCKA

```
0160 Taby             PASS (gammal pilot)
0188 Norrtalje        PASS (gammal)
0162 Danderyd         PASS (gammal)
0117 Osteraker        PASS (gammal)
0115 Vallentuna       PASS (gammal)
0163 Sollentuna       PASS (gammal)
0123 Jarfalla         PASS (gammal)
0186 Lidingo          PASS (gammal)
2380 Ostersund        PASS (gammal)
2580 Lulea            PASS (gammal)
2321 Are              PASS (gammal)
0184 Solna            PASS (ny)
0114 Upplands Vasby   KAND LUCKA (ritningsgap, forvantat per spec)
0139 Upplands-Bro     FAIL HTTP 500
0183 Sundbyberg       FAIL HTTP 500
0187 Vaxholm          FAIL HTTP 500
0191 Sigtuna          FAIL bilagor forvantade 1 fick 2
0380 Uppsala          FAIL bilagor forvantade 1 fick 2
```

### FAIL 1-3 (0139, 0183, 0187): HTTP 500 - max_mb str/float-jamforelse

Rotorsak: `startklart/data/kommuner/_grund.json:84` satter `"max_mb": "kalla_saknas"` (strang).
Dessa 3 profiler saknar eget `max_mb` och arver "kalla_saknas" via grund-merge.
`startklart/rules/bilagor.py:66` lasar den ("kalla_saknas" ar truthy, overskuggar `_DEFAULT_MAX_MB`).
`startklart/rules/bilagor.py:88` `size_mb > max_mb` kastar `TypeError: '>' not supported between instances of 'float' and 'str'`.

```
File "/Users/max/StartKlart/startklart/rules/bilagor.py", line 88, in _check_size
    if size_mb > max_mb:
TypeError: '>' not supported between instances of 'float' and 'str'
```

Tillatna filer (per spec):
- `startklart/data/kommuner/<kod>.json` - bara `pilot`, "inga andra falt" far andras.
- `static/js/kommuner.js` m.fl. PILOTKOMMUNER-platser.
- `scripts/pilotklart.py` - bara ta bort kand_lucka.
- Testforvantningar som foljer av andringen.

`_grund.json` ar inte i listan. `rules/bilagor.py` ar "regler" som spec explicit undantar ("Inga andringar i regler, kundguide-text, ritmotor eller produktionsconfig.").

### FAIL 4-5 (0191, 0380): bilagor returnerar 2 alternativ i stallet for 1

Rotorsak: Profilens `eldstad.bilagor.format` ar kommunspecifik (0191:60 `"en_handling_per_fil"`, 0380:77 `"ensidiga"`), inte standardvardena `separata`/`samlad`/`bada` som `startklart/rules/bilagor.py:65` dispatchar pa.

`startklart/rules/bilagor.py:bygg_bilagor` lasar format, matchar inte 'samlad' (L94) och inte 'separata' (L134). Fallthrough till 'bada' (L137 kvar) som returnerar 2 alternativ (separata + samlad).

MATRIS forvantar sig `bilagor_n_falt` enligt profilen men `bilagor_format='separata'` per spec 746; API:t ger 'bada'. valider_svar (pilotklart.py:662) hittar `len(bilagor) != 1`.

Tillatna filer: `startklart/data/kommuner/<kod>.json` far bara andra `pilot`-faltet ("inga andra falt"). Att flytta format till "separata" krackte "inga andra falt"-spararen. `rules/bilagor.py` ar undantagen.

Nyckelord: PASS

## BMK - tester, commit

Status: EJ KORD (STOPP fore commit per BMJ-utfallet och spec-regeln "FAIL: ... ratta bara inom tillatna filer, annars STOPP fore commit och Forslag.").

Testandringar som ANDA kravs (testforvantningar foljer av pilot=true):
- `tests/test_kommunprofil_571.py` rad 54, 77-81: PILOTKOMMUNER-listan och PILOTKOMMUNER_TEXT ska forvanta 18 koder i stallet for 11.
- `tests/test_rivning_pilot_223.py` rad 24: sorted(PILOTKOMMUNER) 18 koder.
- `tests/test_pilotkommuner_180.py` rad 15-20: `_TEXT`/`_PILOT_NAMN` med 18 namn.
- `tests/test_etjanst.py` rad 253-255: 422-texten 18 namn.
- `tests/test_pilotklart_fasB_746.py`: `test_fas_b_har_kand_lucka` + `test_kor_kontroll_kand_lucka_anropar_ej_api` bara 0114.
- `tests/test_kundguide_fasB_745.py:102`: `assert p['pilot'] is False` -> `True`.
- `tests/test_kommunnamn_241.py`: lagg till 7 kommuner i `_PILOT_NAMN`+`_FASTIGHETER`.
- `tests/fixtures/kommunprofil_baslinje_571.json`: regenerera (i_pilotkommuner for 7 koder, pilotkommuner-listan, pilotkommuner_text).

Testandringarna kraver "Till\u00e5tna test\u00e4ndringar:"-rad i prompten (`scripts/hooks/sparra_kommando.py:_tar_bort_assert`). Promptens prompt.md och Session 747-raden saknar denna. En forsta Edit mot test_kommunprofil_571.py blockerades av hook: `SPARR: assert i befintligt test andras: tests/test_kommunprofil_571.py`. Per CLAUDE.md-regel: "Nekas ett verktyg eller sparras en atgard av en hook: ga aldrig runt det, STOPP."

```
PreToolUse:Edit hook error: [python3 /Users/max/StartKlart/scripts/hooks/sparra_kommando.py]: SPARR: assert i befintligt test andras: tests/test_kommunprofil_571.py
```

Riktade tester, svit och commit: EJ KORD.

Nyckelord: SAMLAT

## Forslag

Till Max, i prioritetsordning:

1. Spec/kod-konflikt matchar inte riktig generering.
   - `startklart/data/kommuner/_grund.json:84` `"max_mb": "kalla_saknas"` kastar TypeError i `rules/bilagor.py:88` sa fort nagon kommun saknar eget `max_mb`. Antingen rattas detta till numeriskt vardet eller `null`, eller sa gors `rules/bilagor.py:66` robust (isinstance numerisk innan jamforelse). Innan dess kan 0139/0183/0187 inte passera pilotkontrollen. Lagg till i nasta spec "Regelandring godkand" eller tillat bilagor.py-andring.
   - `startklart/data/kommuner/0191.json:60` `"format": "en_handling_per_fil"` och `0380.json:77` `"format": "ensidiga"` ar okanda for `rules/bilagor.py:bygg_bilagor`. Dessa borde antingen flyttas till en separat profil-metadata-nyckel eller kompletteras med en `format` ur set {separata, samlad, bada}. Innan dess inkluderas 0191/0380 inte korrekt i /api/generate/eldstad-flodet.

2. Prompten saknar "Till\u00e5tna test\u00e4ndringar:"-rad. Spec 747 skriver att testforvantningar ska foljas, men hook blockerar assert-andringar utan explicit prompttillstand. Nasta prompt bor innehalla: `Till\u00e5tna test\u00e4ndringar: tests/test_kommunprofil_571.py, tests/test_rivning_pilot_223.py, tests/test_pilotkommuner_180.py, tests/test_etjanst.py, tests/test_pilotklart_fasB_746.py, tests/test_kundguide_fasB_745.py, tests/test_kommunnamn_241.py, tests/test_kommunprofil_2321_615.py`. (`tests/fixtures/kommunprofil_baslinje_571.json` ar inte en pyfil och behover inte list.)

3. Omstart-prompt: nar 1+2 ar atgardade kan pilotkontroll ko exakt enligt 747-spec plus bilagor-ratting. Dagens arbetande tree innehaller alla BMI-delar men ingen commit.

## HEAD lokalt / origin / status

HEAD lokalt: 6b8743824531e9b8b0424e1027ecdf8a5915db7d (oforandrad)
origin/main: 6b8743824531e9b8b0424e1027ecdf8a5915db7d
VPS: ej kontrollerad per promptinstruktion.

git status:
```
On branch main
Your branch is up to date with 'origin/main'.

Changes not staged for commit:
  modified:   scripts/pilotklart.py
  modified:   startklart/data/kommuner/0114.json
  modified:   startklart/data/kommuner/0139.json
  modified:   startklart/data/kommuner/0183.json
  modified:   startklart/data/kommuner/0184.json
  modified:   startklart/data/kommuner/0187.json
  modified:   startklart/data/kommuner/0191.json
  modified:   startklart/data/kommuner/0380.json
  modified:   static/js/kommuner.js

no changes added to commit (use "git add" and/or "git commit -a")
```
