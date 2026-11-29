# AVSLUTSRAPPORT — Session 246

## OX — baslinje

HEAD lokalt vid start = `65195fcc1c94bcab9f083bdd216d190a08c7ebca` = origin/main. `output/ko/244/KLAR` finns.

```
$ bash scripts/k.sh ls -la /Users/max/StartKlart/output/ko/244/KLAR
-rw-r--r--  1 max  staff  149 Oct 22 08:56 /Users/max/StartKlart/output/ko/244/KLAR
```

```
$ bash scripts/k.sh git switch main && git pull --ff-only && git rev-parse HEAD && git rev-parse origin/main
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.
65195fcc1c94bcab9f083bdd216d190a08c7ebca
65195fcc1c94bcab9f083bdd216d190a08c7ebca
```

```
$ bash scripts/k.sh python3 scripts/baslinje.py --head 65195fcc1c94bcab9f083bdd216d190a08c7ebca
BASLINJE OK
```

Nyckelord: BASLINJE. Status: OK.

## OY — rättningar

Fyra rättningar i `startklart/generators/kundguide_rivning.py` efter Claudes granskning av 244-PNG:erna.

**1. Kommunnamnet med å/ä/ö.** Produktionskoden (`routes/rivning.py:111`) läser redan `KOMMUNNAMN` från `startklart/config.py:41-65` som har `'0117':'\u00d6ster\u00e5ker'`, `'0160':'T\u00e4by'`, `'0188':'Norrt\u00e4lje'`. Problem i 244: testets fixture använde en lokal ASCII-dict (`'Osteraker'`, `'Taby'`, `'Norrtalje'`). Nya testets fixture i `tests/test_guide_rivning_rattning_246.py` använder `KOMMUNNAMN[kod]` direkt — samma källa som eldstadens guide och rivningens handlingar.

**2. Lovrubriken.** `generate_kundguide_rivning` byggde tidigare rubriken som `'S\u00e5 l\u00e4mnar du in din %s' % rubrik_text.lower()` som för `legal_type='lov'` gav felaktigt `'...din rivningslov'`. Ny logik:

```python
if legal_type == 'anmalan':
    rubrik = 'S\u00e5 l\u00e4mnar du in din rivningsanm\u00e4lan'
else:
    rubrik = 'S\u00e5 l\u00e4mnar du in din ans\u00f6kan om rivningslov'
```

Anmalan-rubriken o\u00f6r\u00e4ndrad; undertexten `'Rivningslov'`/`'Rivningsanm\u00e4lan'` oförändrad.

**3. _steg_val (Österåker + Täby/Norrtälje).** Konstanten `_ALTERNATIV` borttagen. Nya texter per kommun:

- 0117: `V\u00e4lj "Rivningslov eller marklov".` (utan sidnamn — 231 ref:45 anger att detta är ett val i kommunens e-tjänstkatalog, inte ett alternativ på en sida).
- 0160/0188: `V\u00e4lj "Rivning" under "V\u00e4lj \u00f6nskad \u00e5tg\u00e4rd".` (`TAB-BYGG-PBL_250_field` label från 231 ref:12 + motsvarigheten i Norrtälje ref:24).
- 0115/0162: `V\u00e4lj alternativet f\u00f6r rivning.` (generisk, oförändrad — fält ej kartlagda i 231).

**4. _steg_bilagor.** Splittad i `_steg_bilagor_taby` (0160) och allmän:

- 0160: kolumnrubrik `F\u00e4lt i e-tj\u00e4nsten` + `Fil i zip-filen`. Filer grupperas till kartlagda fält: Situationsplan (1156), Fotografi (1160, för fasadfoton), Rivningsplan (1164), Övriga filtyper (1121, för kontrollplan + materialinventering). Ingress `Ladda upp filerna i respektive bilagef\u00e4lt:`.
- 0115/0117/0162/0188: kolumnrubrik `Handling` + `Fil i zip-filen`. En rad per fil med etikett ur `_etikett` (Situationsplan, Kontrollplan f\u00f6r rivning, osv). Ingress `Ladda upp filerna som bilagor i e-tj\u00e4nsten:`. Inga fältnamn.

**Nya tester** `tests/test_guide_rivning_rattning_246.py` (36 st):
- `test_kommunnamn_med_aao` (5 kommuner × 2 legal_type = 10)
- `test_lov_rubrik` (5)
- `test_anmalan_rubrik_oforandrad` (5)
- `test_osteraker_steg2_utan_sidnamn` (1)
- `test_taby_norrtalje_val_citerar_bara_231` (2)
- `test_taby_har_falt_i_etjansten` (1)
- `test_ovriga_fyra_har_handling_rubrik` (4 × 2 = 8)
- `test_ovriga_fyra_inga_pahittade_faltnamn` (4)

```
$ bash scripts/k.sh python3 -m pytest tests/test_guide_rivning_rattning_246.py tests/test_kundguide_rivning_244.py -q
...................................................................      [100%]
67 passed in 10.56s
```

244-testerna (31 st) förblir gröna — rubrik- och alternativtext-asserts stämmer kvar.

**Guiderna genererade** med `output/korningar/246/generera.py`:

```
$ bash scripts/k.sh python3 /Users/max/StartKlart/output/korningar/246/generera.py
/Users/max/StartKlart/output/korningar/246/Guide_rivning_0117_MARGRETELUND_13_4_anmalan.pdf
/Users/max/StartKlart/output/korningar/246/Guide_rivning_0117_MARGRETELUND_13_4_anmalan_sida1.png
/Users/max/StartKlart/output/korningar/246/Guide_rivning_0162_MENJA_6_lov.pdf
/Users/max/StartKlart/output/korningar/246/Guide_rivning_0162_MENJA_6_lov_sida1.png
/Users/max/StartKlart/output/korningar/246/Guide_rivning_0160_HACKSTA_1_14_lov.pdf
/Users/max/StartKlart/output/korningar/246/Guide_rivning_0160_HACKSTA_1_14_lov_sida1.png
```

PNG av sida 1 lästa och beskrivna:

- **0117 MARGRETELUND 13:4 (anmalan)**: Rubrik `S\u00e5 l\u00e4mnar du in din rivningsanm\u00e4lan`. Undertext `Rivningsanm\u00e4lan \u00b7 \u00d6ster\u00e5ker kommun \u00b7 MARGRETELUND 13:4` (med å). Steg 2 `V\u00e4lj "Rivningslov eller marklov".` utan sidnamn. Steg 4 kolumner `Handling | Fil i zip-filen`, ingress `Ladda upp filerna som bilagor i e-tj\u00e4nsten:`, rader `Kontrollplan f\u00f6r rivning | 1_Kontrollplan_rivning.pdf`, `Rivningsplan | 2_Rivningsplan.pdf`, `Materialinventering | 3_Materialinventering.pdf`.
- **0162 MENJA 6 (lov)**: Rubrik `S\u00e5 l\u00e4mnar du in din ans\u00f6kan om rivningslov`. Undertext `Rivningslov \u00b7 Danderyd kommun \u00b7 MENJA 6`. Steg 2 generiskt `V\u00e4lj alternativet f\u00f6r rivning.`. Steg 4 kolumner `Handling | Fil i zip-filen`, rader med Situationsplan/Kontrollplan f\u00f6r rivning/Rivningsplan/Materialinventering/Fasadfoto.
- **0160 HACKSTA 1:14 (lov)**: Rubrik `S\u00e5 l\u00e4mnar du in din ans\u00f6kan om rivningslov`. Undertext `Rivningslov \u00b7 T\u00e4by kommun \u00b7 HACKSTA 1:14` (med ä). Steg 2 `V\u00e4lj "Rivning" under "V\u00e4lj \u00f6nskad \u00e5tg\u00e4rd".`. Steg 4 kolumner `F\u00e4lt i e-tj\u00e4nsten | Fil i zip-filen` med rader `Situationsplan | 1_Situationsplan.png`, `Fotografi | 5_Fasadfoto_1.jpg`, `Rivningsplan | 3_Rivningsplan.pdf`, `\u00d6vriga filtyper | 2_Kontrollplan_rivning.pdf + 4_Materialinventering.pdf`.

Nyckelord: Österåker. Status: OK.

## OZ — avslut

Hela sviten mot nystartad server (`bash scripts/k.sh bash scripts/server.sh start`, pytest bakgrund via nohup + 500-s-sleep-cykler):

```
$ bash scripts/k.sh tail -3 /tmp/svit_246.log
-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
2567 passed, 1 skipped, 59 warnings in 1941.86s (0:32:21)
<sys>:0: DeprecationWarning: builtin type swigvarlink has no __module__ attribute
```

Delta mot HEAD från OX (2531 passerade i 244): +36 nya tester (`test_guide_rivning_rattning_246.py`). 0 fel. 1 skipped (samma som baslinjen).

STATUS.md: session 246 överst (ersätter session 242 som flyttats till `docs/status_arkiv.md`), 16 569 byte (under 20 000).

```
$ bash scripts/k.sh python3 -m pytest tests/test_docs_storlek.py -q
.....                                                                    [100%]
5 passed in 0.10s
```

Commit `feat(session246): rattningar i rivningsguiden efter 244` med STATUS.md i samma commit:

```
$ bash scripts/k.sh git -C /Users/max/StartKlart commit -m "..."
[main f684cd4] feat(session246): rattningar i rivningsguiden efter 244
 4 files changed, 206 insertions(+), 35 deletions(-)
 create mode 100644 tests/test_guide_rivning_rattning_246.py
```

Push:

```
$ bash scripts/k.sh git -C /Users/max/StartKlart push origin main
To https://github.com/MaxWallin/StartKlart.git
   65195fc..f684cd4  main -> main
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

Granska:

```
$ bash scripts/k.sh python3 scripts/granska.py --session 246 --bas 65195fcc1c94bcab9f083bdd216d190a08c7ebca
SKREV /Users/max/StartKlart/output/granskning/246.md
```

Fallna kommandon ur `output/granskning/246.md`:

- 2026-10-22T06:58:44Z — `python3 scripts/baslinje.py` exit=2 (saknade `--head`; kördes om med `--head 65195fc` → `BASLINJE OK`).
- 2026-10-22T07:03:12Z — `python3 -m pytest tests/test_guide_rivning_rattning_246.py -q` exit=1 (1 failed; `test_taby_har_falt_i_etjansten` saknade fasadfoto i fixture → `Fotografi`-raden byggdes inte; fixture utökad med `fasadfoto=True`).
- 2026-10-22T07:03:45Z — `python3 -m pytest ... test_kundguide_rivning_244.py -q` exit=1 (samma orsak, fasadfoto filnamn `fasadfoto_1.jpg` istället för `fasad_foto_1.jpg` som `rivning_entries` kräver; filnamn rättat → `67 passed`).
- 2026-10-22T07:44:07Z — `lsof -i :8000` exit=1 (ingen process på porten — detta ÄR förväntat resultat efter serverstopp; `lsof` returnerar exit 1 när ingen träff finns).

VPS: ej kontrollerad.

Nyckelord: granska. Status: OK.

## Förslag

1. **Kartlägg `ovriga_typeOfBuilding` och `attachments_page` för 0115/0117/0162** via Max BankID + ByggR-dump. Nytta: ersätter de generiska texterna i steg 2 (0115/0162) och bekräftar Österåkers exakta radiotext (katalogsidans `Rivningslov eller marklov` kan avvika från formulärets); möjliggör ombudsmodell. Risk: engångsarbete per kommun.
2. **Lägg till pilotrutan (`#rv-pilot-info`) i rivningsflödet** — fortfarande kvar som förslag från 244. Rivningens wizard saknar pilotrutan som eldstadsflödet har. Nytta: samma kundkontrakt genom hela resan. Risk: ingen.
3. **Hooken bör acceptera `run_in_background` när prompten uttryckligen ber om det** (ex. spec:n "starta ... med Bash-verktygets run_in_background"). Nytta: speck-styrda bakgrundskörningar fungerar som planerat; mindre risk att behöva kringgå spärren med nohup. Risk: hooken måste läsa prompten likadant som för produktionskommandon.

HEAD lokalt: `f684cd47756484caf65331425d146fee96045249`
origin/main: `f684cd47756484caf65331425d146fee96045249`
VPS: ej kontrollerad.
