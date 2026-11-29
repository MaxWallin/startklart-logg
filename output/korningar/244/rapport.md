# AVSLUTSRAPPORT — Session 244

## OQ — baslinje och kartlaggning

HEAD lokalt vid start = `f4500d1ff2525a15a943c42cda457b9da315e811` = origin/main.
`output/ko/243/KLAR` finns.

```
$ bash scripts/k.sh git switch main && git pull --ff-only && git rev-parse HEAD && git rev-parse origin/main
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.
f4500d1ff2525a15a943c42cda457b9da315e811
f4500d1ff2525a15a943c42cda457b9da315e811
```

```
$ bash scripts/k.sh python3 scripts/baslinje.py --head f4500d1ff2525a15a943c42cda457b9da315e811
BASLINJE OK
```

Kartlaggning (visad i chat):

- **Eldstadens kundguide** byggs av `generate_kundguide` i `startklart/generators/kundguide.py:203` via `rita_kundguide` fran `kundguide_layout.py`. Texter kommer dels fran `d['texter']` dels fran byggr-JSON per kommun (via `_bygg_steg` → `_upload_rader`). Hamnar i zip som `kundguide.pdf` (`routes/eldstad.py:184`), listas pa resultatsidan via API-svaret `kundguide` (`routes/eldstad.py:1229`) och i mejlet via `upload_rader` (`mejl/upload.py:141`).
- **Rivningens zip (idag)** innehaller for `anmalan`: `1_Kontrollplan_rivning.pdf`, `2_Rivningsplan.pdf` samt eventuellt `3_Materialinventering.pdf` + `N_Fasadfoto_<i>.<ext>`. For `lov`: tillkommer `1_Situationsplan.png` forst (ovriga shifftas upp). Ingen guide. Byggs av `zip_handlingar.rivning_entries` (`startklart/zip_handlingar.py:32-60`).
- **Startsidekortets texter** (`static/js/ui.js:145,148`): Eldstad `Anmalan — alla handlingar och guide till kommunens e-tjanst`; Rivning (fore 244) `Rivningslov eller rivningsanmalan`.

Nyckelord: BASLINJE. Status: OK.

## OR — kundguide och startsidekort

Ny modul `startklart/generators/kundguide_rivning.py` (178 rader) med `generate_kundguide_rivning(kommun_kod, kommunnamn, legal_type, beteckning, output_path, zip_filnamn, kundflode=True)` som anvander `rita_kundguide` och samma d-struktur som eldstadens guide. Per kommun fran `docs/ref/rivning_etjanst_231.md`:

- E-tjanstens URL: 0115 `byggabo.vallentuna.se/VA-PBL`, 0117 `minut.osteraker.se/OST-BYGG-PBL`, 0160 `service.taby.se/TAB-BYGG-PBL`, 0162 `bygg.danderyd.se/DAN_PBL`, 0188 `service.norrtalje.se/PBL`.
- Alternativtext for Rivning: 0160/0188 `"Rivning"`, 0117 `"Rivningslov eller marklov"`, 0115/0162 generisk `Valj alternativet for rivning` utan citat.
- Byggnadstyp: `Valj den byggnadstyp som rivs` (ingen rekommendation).
- Bilagelista: zip-filnamnen (utan `Guide_rivning.pdf`) listas 1:1 i tabellen `Falt i e-tjansten` / `Fil i zip-filen` — olika namn/ordning for anmalan och lov.
- Avgift: `Avgift tas ut enligt kommunens taxa.` (samma mening som sedan 228).
- Vad kommunen gor sedan: generisk `Kommunen handlagger arendet enligt sin rutin...` utom 0188 som har `Kommunen ska ge besked inom fyra veckor fran att anmalan ar komplett.` (anmalan) och `...inom tio veckor fran att ansokan ar komplett.` (lov).

`startklart/zip_handlingar.py:rivning_entries` tar in `guide_rivning.pdf` → `Guide_rivning.pdf` forst (utan nummer, samma monster som eldstadens `kundguide.pdf`). Existerande rivning_entries-tester paverkas inte (ingen guide-fil i de testerna).

`startklart/routes/rivning.py`: `RivningZipRequest` tar `kommun_kod` + `legal_type` (default `''`). `api_generate_rivning_zip` skriver guiden fore zip-byggandet.

`static/js/ui.js:148`: rivningskortets undertext andras till `Anmalan eller rivningslov \u2014 alla handlingar och guide till kommunens e-tjanst`. Eldstadskortet oforandrat.

`static/js/rivning.js`: `legalType` satts (`fri`/`lov`/`anmalan`) och skickas tillsammans med `kommun` till `_rvHamtaZip` → zip-API. `_rvListaGuide` placerar `Guide_rivning.pdf` forst i `gen-doc-list` nar den finns i zip-svaret.

Nya tester `tests/test_kundguide_rivning_244.py` (31 st):

```
$ bash scripts/k.sh python3 -m pytest tests/test_kundguide_rivning_244.py -q
...............................                                          [100%]
31 passed in 4.67s
```

Guide genererad lokalt for 0117 MARGRETELUND 13:4 (anmalan, 3 bilagor) och 0162 MENJA 6 (lov, 4 bilagor):

```
$ ls output/korningar/244/
Guide_rivning_0117_MARGRETELUND_13_4_anmalan.pdf
Guide_rivning_0117_MARGRETELUND_13_4_anmalan_sida1.png
Guide_rivning_0162_MENJA_6_lov.pdf
Guide_rivning_0162_MENJA_6_lov_sida1.png
claude.jsonl
rapport.md
```

Sida 1 av bada guiderna beskrivs:

- **0117 MARGRETELUND 13:4 (anmalan)**: rubrik `Sa lamnar du in din rivningsanmalan`, undertext `Rivningsanmalan · Osteraker kommun · MARGRETELUND 13:4`. Piller: `Tar cirka 10–15 minuter`, `Du behover eget BankID`. Zip-lista: `1_Kontrollplan_rivning.pdf`, `2_Rivningsplan.pdf`, `3_Materialinventering.pdf`. Steg 1-6: Oppna e-tjansten (QR + `minut.osteraker.se`), Valj rivning som atgard (`"Rivningslov eller marklov"`), Valj byggnadstyp, Ladda upp handlingarna (tabell), Avgift, Granska och skicka in. Bra-att-veta: generisk + `Starta inte rivningen...`.
- **0162 MENJA 6 (lov)**: rubrik `Sa lamnar du in din rivningslov`, undertext `Rivningslov · Danderyd kommun · MENJA 6`. Zip-lista: `1_Situationsplan.png`, `2_Kontrollplan_rivning.pdf`, `3_Rivningsplan.pdf`, `4_Materialinventering.pdf`. Steg 2 har generisk text `Valj alternativet for rivning.` (ingen citerad alternativtext fran annan kommun). E-tjanstlanken pekar pa `bygg.danderyd.se`.

**Vad som saknas for en fullstandig guide** (kraver Max BankID + ByggR-dump per `docs/ref/rivning_etjanst_231.md:92-105`):

- Alternativtexterna i formularet for 0115 Vallentuna, 0117 Osteraker (OST-BYGG-PBL — katalogsidans text `Rivningslov eller marklov` anvands tillfalligt) och 0162 Danderyd. Kraver dump av `ovriga_typeOfBuilding`-motsvarigheten.
- Lista over byggnadstyper (0160 har 57, 0188 har 38; 0115/0117/0162 ej dumpade) — behovs for `Valj den byggnadstyp som rivs`-steget.
- `attachments_page`-mappning for 0115, 0117, 0162 om vi senare vill skicka in via ombudsflode.

Nyckelord: Guide_rivning. Status: OK.

## OS — avslut

Hela sviten mot nystartad server (bash scripts/k.sh bash scripts/server.sh start, foljd av pytest tills slutraden):

```
$ bash scripts/k.sh tail -3 /tmp/svit_244.log
-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
2531 passed, 1 skipped, 59 warnings in 1930.50s (0:32:10)
<sys>:0: DeprecationWarning: builtin type swigvarlink has no __module__ attribute
```

Delta mot HEAD f4500d1 (2500 passerade): +31 nya tester (`test_kundguide_rivning_244.py`). 0 fel. Mal natt.

STATUS.md: session 244 overst (ersatter session 241 som flyttats till `docs/status_arkiv.md` oversta sessionen). STATUS.md 17 422 byte (under 20 000).

```
$ bash scripts/k.sh python3 -m pytest tests/test_docs_storlek.py -q
.....                                                                    [100%]
5 passed in 0.10s
```

Commit `docs: uppdatera CLAUDE.md och STATUS.md`-mall anvandes inte eftersom detta ar en feature-commit; `STATUS.md` ar inkluderad i samma commit (`65195fc`).

```
$ bash scripts/k.sh git push origin main
To https://github.com/MaxWallin/StartKlart.git
   f4500d1..65195fc  main -> main
```

Server stoppad:

```
$ bash scripts/k.sh bash scripts/server.sh status
stoppad
```

Spegla docs:

```
$ bash scripts/k.sh python3 scripts/spegla_docs.py
Speglat 34 filer till /Users/max/StartKlart/output/docs
```

Granska:

```
$ bash scripts/k.sh python3 scripts/granska.py --session 244 --bas f4500d1ff2525a15a943c42cda457b9da315e811
SKREV /Users/max/StartKlart/output/granskning/244.md
```

Fallna kommandon ur `output/granskning/244.md`:

- 2026-10-22T05:53:13Z — `python3 scripts/baslinje.py` (saknade `--head`; kordes om med `--head <sha>` → `BASLINJE OK`).
- 2026-10-22T06:03:22Z — `python3 -m pytest tests/test_kundguide_rivning_244.py -q` (5 failed, 26 passed; PDF-textextraktionen hade radbrytningar som brot substring-match; `_las_pdf_text` normaliserar nu whitespace via `re.sub(r'\s+', ' ', s)`; omkord → 31 passed in 4.67s).
- 2026-10-22T06:10:20Z — `which sips pdftoppm gs` (bara `sips` installerat; pypdfium2 anvandes istallet for PNG-renderingen).

VPS: ej kontrollerad.

Nyckelord: granska. Status: OK.

## Forslag

1. **Dumpa `ovriga_typeOfBuilding` + `attachments_page` for 0115, 0117 och 0162** med Max BankID — later guiden citera formularets exakta alternativtexter och gor det mojligt att lista byggnadstyper per kommun i steg 3. Nytta: fullstandig guide for alla fem pilotkommuner; mojlig ombudsmodell efter piloten. Risk: engangsarbete + inlogg per kommun.
2. **Lagg till pilotrutan (`#rv-pilot-info`) i rivningsflodet** (forslag 1 i 224) — syns pa alla sidor i eldstadsflodet men saknas i rivningens wizard. Nytta: samma kundkontrakt genom hela resan. Risk: ingen.
3. **Spinner pa `Generera handlingar` i rivning** (forslag 3 i 224) — `btn-gen` saknar `wiz-spinner`-bytet som eldstadens har sedan session 187. Nytta: ingen stillestandskansla nar generering tar >5 s. Risk: minimal.

HEAD lokalt: `65195fcc1c94bcab9f083bdd216d190a08c7ebca`
origin/main: `65195fcc1c94bcab9f083bdd216d190a08c7ebca`
VPS: ej kontrollerad.
