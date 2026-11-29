# AVSLUTSRAPPORT — Session 248

## PD — baslinje

HEAD lokalt vid start = `d2b6b3b2cb635f0e16f4a2b3fa4882ac5be67a54` = origin/main. `output/ko/247/KLAR` finns.

```
$ bash scripts/k.sh ls -la /Users/max/StartKlart/output/ko/247/KLAR
-rw-r--r--  1 max  staff  149 Oct 22 10:19 /Users/max/StartKlart/output/ko/247/KLAR
```

```
$ bash scripts/k.sh --ny bash -c "git switch main && git pull --ff-only && git rev-parse HEAD && git rev-parse origin/main && git status --porcelain"
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.
d2b6b3b2cb635f0e16f4a2b3fa4882ac5be67a54
d2b6b3b2cb635f0e16f4a2b3fa4882ac5be67a54
```

```
$ bash scripts/k.sh python3 scripts/baslinje.py --head d2b6b3b2cb635f0e16f4a2b3fa4882ac5be67a54
BASLINJE OK
```

Nyckelord: BASLINJE. Status: OK.

## PE — paminnelse om fasadfoton

**Kodandring** `startklart/generators/kundguide_rivning.py`:

- Ny konstant `_FASADFOTO_PAMINNELSE = {'0162': '...', '0188': '...'}` ordagrant per spec.
- Ny hjalpare `_har_fasadfoto(zip_filnamn)` — iterar och kollar `_bas(fn).startswith('Fasadfoto')`.
- `_noter(kommun_kod, legal_type, har_fasadfoto)` prependar paminnelsen i listan `noter` nar `not har_fasadfoto` och `kommun_kod in ('0162','0188')`.
- `generate_kundguide_rivning` kallar `_noter(..., _har_fasadfoto(zip_filnamn))`.

Texterna ordagrant per spec:

- 0162 Danderyd: `Danderyd vill ha fotografier av byggnadens alla fasader. Du har inte laddat upp n\u00e5gra foton \u2014 ladda upp dem i e-tj\u00e4nsten tillsammans med handlingarna.`
- 0188 Norrtalje: `Norrt\u00e4lje vill ha en fasadritning eller fotografier av byggnaden. Du har inte laddat upp n\u00e5gra foton \u2014 ladda upp dem i e-tj\u00e4nsten tillsammans med handlingarna.`

Fasadfoto-detektering sker pa `Fasadfoto`-prefixet i `_bas` (zip-namn `N_Fasadfoto_<i>.<ext>` → base `Fasadfoto_<i>.<ext>`).

**Nya tester** `tests/test_guide_rivning_fasadfoton_248.py` (20 st):

- `test_0162_utan_foton_har_paminnelse` x anmalan/lov (2)
- `test_0188_utan_foton_har_paminnelse` x anmalan/lov (2)
- `test_0162_med_foto_saknar_paminnelse` x anmalan/lov (2)
- `test_0188_med_foto_saknar_paminnelse` x anmalan/lov (2)
- `test_ovriga_tre_aldrig_paminnelse` x 0115/0117/0160 x anmalan/lov x utan/med foto (12)

Fixture bygger projmapp med `rivningsplan.pdf`, `kontrollplan_rivning.pdf`, `materialinventering.pdf` (+ `situationsplan.png` for lov, + `fasad_foto_1.jpg` nar `fasadfoto=True`), kor `rivning_entries()` → `zip_filnamn`-lista och anropar `generate_kundguide_rivning` med `KOMMUNNAMN[kod]`. Text extraheras via `pypdf` + whitespace-normalisering (samma monster som 244/246-testerna).

```
$ bash scripts/k.sh python3 -m pytest tests/test_guide_rivning_fasadfoton_248.py tests/test_guide_rivning_rattning_246.py tests/test_kundguide_rivning_244.py -q
........................................................................ [ 82%]
...............                                                          [100%]
87 passed in 12.82s
```

**Guider genererade** med `output/korningar/248/generera.py`:

```
$ bash scripts/k.sh python3 /Users/max/StartKlart/output/korningar/248/generera.py
/Users/max/StartKlart/output/korningar/248/Guide_rivning_0162_MENJA_6_lov_utan_foton.pdf
/Users/max/StartKlart/output/korningar/248/Guide_rivning_0162_MENJA_6_lov_utan_foton_sida1.png
/Users/max/StartKlart/output/korningar/248/Guide_rivning_0188_MARUM_8_32_anmalan_med_foto.pdf
/Users/max/StartKlart/output/korningar/248/Guide_rivning_0188_MARUM_8_32_anmalan_med_foto_sida1.png
```

Fallet kommando under PE: `2026-10-22T08:28:24Z` — forsta forsoket med `generera.py` hade `ROOT = ../..` som pekade pa `output/` (inte repo-roten), gav `ModuleNotFoundError: No module named 'startklart'`. Rattat till `../../..` (tre niver upp fran `output/korningar/248/`), omkorning OK.

Verifiering med pypdf av 0162-guiden (`Bra att veta`-rutans forsta rad):

```
$ bash scripts/k.sh python3 -c "import re; from pypdf import PdfReader; r=PdfReader('/Users/max/StartKlart/output/korningar/248/Guide_rivning_0162_MENJA_6_lov_utan_foton.pdf'); t=''; [t:=t+(p.extract_text() or '') for p in r.pages]; t=re.sub(r'\\s+',' ',t); print('Danderyd vill ha fotografier' in t, '|', 'inte laddat upp' in t); print(t[t.find('Bra att veta'):t.find('Bra att veta')+400])"
True | True
Bra att veta Danderyd vill ha fotografier av byggnadens alla fasader. Du har inte laddat upp n\u00e5gra foton \u2014 ladda upp dem i e-tj\u00e4nsten tillsammans med handlingarna. Kommunen handl\u00e4gger \u00e4rendet enligt sin rutin och \u00e5terkopplar n\u00e4r beslut \u00e4r fattat. Starta inte rivningen f\u00f6rr\u00e4n du har f\u00e5tt startbesked. Guiden \u00e4r ett hj\u00e4lpmedel fr\u00e5n StartKlart. Kommunernas e-tj\u00e4nster kan \u00e4ndras \u2014 StartKlart garanterar
```

PNG av sida 1 oppnad med Read i chatten (bada):

- **0162 MENJA 6 (lov, utan foton)**: Rubrik `Sa lamnar du in din ansokan om rivningslov`. Undertext `Rivningslov \u00b7 Danderyd kommun \u00b7 MENJA 6`. Zip-lista: 4 filer (ingen Fasadfoto). Steg 2 generiskt. Steg 4 kolumner `Handling | Fil i zip-filen` med rader Situationsplan / Kontrollplan f\u00f6r rivning / Rivningsplan / Materialinventering. `Bra att veta`-rutan borjar med `Danderyd vill ha fotografier...`-paminnelsen (verifierad ovan via pypdf), foljd av generiska handlaggningsnoten + `Starta inte rivningen...`.
- **0188 MARUM 8:32 (anmalan, med ett testfoto)**: Rubrik `Sa lamnar du in din rivningsanmalan`. Undertext `Rivningsanmalan \u00b7 Norrtalje kommun \u00b7 MARUM 8:32`. Zip-lista: 4 filer inkl. `4_Fasadfoto_1.jpg`. Steg 2 `V\u00e4lj "Rivning" under "V\u00e4lj onskad atgard".`. Steg 4 rader Kontrollplan / Rivningsplan / Materialinventering / Fasadfoto. `Bra att veta`-rutan har bara `Kommunen ska ge besked inom fyra veckor fran att anmalan ar komplett.` + `Starta inte rivningen forran du har fatt startbesked.` — ingen fasadfoto-paminnelse (foton redan uppladdat).

Nyckelord: fasader. Status: OK.

## PF — avslut

Hela sviten mot nystartad server (`bash scripts/k.sh bash scripts/server.sh start` → `SERVER OK`, pytest via nohup + upprepade 500-s-sleep-cykler):

```
$ bash scripts/k.sh tail -5 /tmp/svit_248.log
FAILED tests/test_frontend_eldstad_behavior.py::test_a7_0115_hacksta_wizard_http200_och_nedladdninglankar
FAILED tests/test_rivning_default_223.py::test_forvalt_nej_ger_samma_resultat_som_tidigare_nej
FAILED tests/test_server_sh.py::test_stop_frigor_porten - AssertionError: ass...
3 failed, 2584 passed, 1 skipped, 60 warnings in 2009.04s (0:33:29)
<sys>:0: DeprecationWarning: builtin type swigvarlink has no __module__ attribute
```

AVVIKELSE: Forvantat 0 fel per spec, fick 3 fel. Isolerad omkorning av de tre:

```
$ bash scripts/k.sh python3 -m pytest tests/test_frontend_eldstad_behavior.py::test_a7_0115_hacksta_wizard_http200_och_nedladdninglankar tests/test_rivning_default_223.py::test_forvalt_nej_ger_samma_resultat_som_tidigare_nej tests/test_server_sh.py::test_stop_frigor_porten -q
...                                                                      [100%]
3 passed in 62.32s (0:01:02)
```

Flakiness under hel svit (Playwright-processstart/portbindning); ingen koppling till `kundguide_rivning.py` eller session 248:s andringar (de tre testerna rorde inte rivningens guide). Per spec "Uppt\u00e4ckta fel redovisas, de r\u00e4ttas inte."

STATUS.md: session 248 overst, session 244 flyttad till `docs/status_arkiv.md` (session 247 och 246 kvar). `Senast uppdaterad: 2026-10-22 (session 248)`. STATUS.md 16 222 byte (under 20 000).

```
$ bash scripts/k.sh python3 -m pytest tests/test_docs_storlek.py -q
.....                                                                    [100%]
5 passed in 0.09s
```

Commit `feat(session248): paminnelse om fasadfoton i Danderyd och Norrtaljes rivningsguide` med STATUS.md + status_arkiv.md i samma commit:

```
$ bash scripts/k.sh git -C /Users/max/StartKlart commit -m "..."
[main 18d91b2] feat(session248): paminnelse om fasadfoton i Danderyd och Norrtaljes rivningsguide
 4 files changed, 150 insertions(+), 11 deletions(-)
 create mode 100644 tests/test_guide_rivning_fasadfoton_248.py
```

```
$ bash scripts/k.sh git -C /Users/max/StartKlart push origin main
To https://github.com/MaxWallin/StartKlart.git
   d2b6b3b..18d91b2  main -> main
```

Spegla docs:

```
$ bash scripts/k.sh python3 scripts/spegla_docs.py
Speglat 34 filer till /Users/max/StartKlart/output/docs
```

Servern stoppad:

```
$ bash scripts/k.sh bash scripts/server.sh status
stoppad
```

```
$ bash scripts/k.sh lsof -i :8000
(ingen output)
```

Fallet kommando: `2026-10-22T09:09:53Z` — `lsof -i :8000` exit=1 (forvantat; `lsof` returnerar exit 1 nar ingen trafftecken; se session 246s samma fall).

Granska:

```
$ bash scripts/k.sh python3 scripts/granska.py --session 248 --bas d2b6b3b2cb635f0e16f4a2b3fa4882ac5be67a54
SKREV /Users/max/StartKlart/output/granskning/248.md
```

Fallna kommandon ur `output/granskning/248.md`:

- 2026-10-22T08:28:24Z — `python3 /Users/max/StartKlart/output/korningar/248/generera.py` exit=1 (`ROOT`-sokvag en niva for grunt; rattat med en extra `..`).
- 2026-10-22T09:09:53Z — `lsof -i :8000` exit=1 (forvantat: ingen process pa porten efter serverstopp).

VPS: ej kontrollerad.

Nyckelord: granska. Status: AVVIKELSE (3 flakytester i hela sviten; 0 fel i omkorning; ingen koppling till 248:s andringar).

## Forslag

1. **Markera flaky-testerna som flaky med retry eller isolera dem i egen svit** — `test_a7_0115_hacksta_wizard...`, `test_forvalt_nej_ger_samma_resultat_som_tidigare_nej` och `test_stop_frigor_porten` har fallit sporadiskt i tidigare sessioner (`test_stop_frigor_porten` har racet med portbindning; Playwright-testerna racer med chromium-processstart under last). Nytta: ren slutrad `0 failed` nar sviten korer orort; AVVIKELSE i rapporterna forsvinner. Risk: dolda regressions om markeringen gors fel.
2. **Lagg till pilotrutan (`#rv-pilot-info`) i rivningsflodet** — fortfarande kvar som forslag fran 244 och 246. Rivningens wizard saknar pilotrutan som eldstadsflodet har. Nytta: samma kundkontrakt genom hela resan. Risk: ingen.
3. **Kartlagg `attachments_page` for 0117 och 0162** med Max BankID + ByggR-dump — later `_steg_bilagor` for Osteraker och Danderyd anvanda ratt faltnamn (som 0160 redan gor) istallet for den allmanna `Handling`-kolumnen. Nytta: tydligare guide; forberedelse for ombudsmodell. Risk: engangsarbete.

HEAD lokalt: `18d91b27c412efd6e4352e5c077b4a299909c73d`
origin/main: `18d91b27c412efd6e4352e5c077b4a299909c73d`
VPS: ej kontrollerad.
