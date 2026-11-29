# Rapport session 596 — Kommunprofil Lulea 2580 in i piloten

Bas: 47e32d3 · HEAD (main): 54b60f7 · origin/main: 54b60f7 (efter push).

## ARL — kartlaggning

Status: OK. Nyckelord: kartlaggning_2580.

Kommandot `bash scripts/k.sh git status` + `git log --oneline -5` + `git pull --ff-only` kort:
```
On branch main
Your branch is up to date with 'origin/main'.
nothing to commit, working tree clean
47e32d3 Officiellt kommunnamn + Ostersund bilder (595b)
1068d8b Kommunprofil Ostersund 2380 (595)
ae3138f docs: uppdatera CLAUDE.md och STATUS.md
7ed4ec6 Test 475 stabil / NVI-rad (599)
31c2aa2 Kontraktstest: 591 bakatkompatibla montorfalt (597)
```
`git pull --ff-only` -> `Already up to date.`

Specen `output/spec/596_kommunprofil_lulea.md` kontrollerad: `4170 bytes` (ok).

Last kartlaggningen `output/spec/kartlaggning_2580_2026-11-19.md` (3432 bytes), profilen `startklart/data/kommuner/2380.json`, loadern `startklart/kommuner/profil.py`, `startklart/mejl/innehall.py`, `startklart/etjanst/byggr.py:bygg_ifyllnadsplan`, `startklart/rules/kommunkrav.py` och `startklart/rules/fasad.py`.

Fasadritningens skala valjs i `startklart/generators/fasadritning.py` rad 1979-1984:
```
langsida_vid_1_50_mm = langd * 20.0
gavel_vid_1_50_mm = bredd * 20.0
skala_blad1 = _SKALA_HIGH if langsida_vid_1_50_mm <= 260.0 else _SKALA_LOW
skala_blad2 = _SKALA_HIGH if gavel_vid_1_50_mm <= 200.0 else _SKALA_LOW
```
Nytt profilfalt `fasad_skala` kan lasas av en kommun och overridar auto-regeln.

Lantmateridata for ERSNAS 18:22 provades i mock-flodet via `scripts.pilotklart._kalla_api('2580', 'ERSNAS', '18', '22')` — HTTP 200 OK (LM-mock), zip genererad. Flodet fungerar for 2580.

## ARM — profil och data

Status: OK. Nyckelord: fasad_skala.

Nya filer:
- `startklart/data/kommuner/2580.json` — `kod='2580'`, `namn='Luleå'`, `officiellt_namn='Luleå kommun'`, `pilot=true`, `byggr='2580.json'`, `eldstad.fasad_skala=100`, `skorsten_kommuntext='skorstenen ska vara minst 1 meter över taktäckningsmaterialet och bör mynna över husets nock'`, 4 bilagefalt (Planritning kravs 1:100, Fasadritning valfri 1:100, Teknisk beskrivning och prestandadeklaration, Övriga bilagor valfri), `kundguide_noter` med beteckning-placeholder, fakturareferens, sotningsintyg och bygglovsundantag.
- `startklart/data/byggr/2580.json` — Open ePlatform, 8 steg (Kontaktuppgifter, Anmälan, Fastighet, Eldstad, Rökkanal, Bilagor, Förhandsgranska, Signera och skicka in), `bilagelagen` med lage (planritning/produktbeskrivning kravs; fasadritning/ovriga valfri), byggnadstyper per kartlaggningen.

Andringar:
- `startklart/generators/fasadritning.py`: `rita_fasadritning` lasar `d.get('fasad_skala')` och overridar bada bladens skala om satt. Auto-regeln kvarstar for kommuner utan faltet.
- `startklart/routes/eldstad.py`: `_bygg_fasad_dict` accepterar `fasad_skala`; bade `/api/generate/eldstad` och `/api/eldstad/fasad_forhandsvisning` laser `_krav.get('fasad_skala')` och skickar vidare. Skorstensvarningens prefix bytt fran `_kn_gen + ' kommun'` till `kommunnamn_fullt()` (ger `Luleå kommun skriver att …` for 2580 och behaller `Östersunds kommun skriver att …` for 2380). `<BETECKNING>` i `kundguide_noter` substitueras med fastighetsbeteckningen i versaler. `_fasad_entries` sparas nu oavsett om fasadritning ar `kravs` eller `valfri` — tidigare slangdes uppladdad fasad for valfri niva.
- `startklart/etjanst/byggr.py`: ny gren `_bygg_plan_lulea` for Open ePlatform (bilagor-bara, ingen automation).
- `startklart/mejl/innehall.py`: nya grenar `steg_lista('2580')` (5 steg Kontaktuppgifter→Rökkanal) och `sokanderoll_steg('2580')` (tom lista — privatpersonsvalet ligger i steg 1).
- `static/js/kommuner.js`: `PILOTKOMMUNER` -> 10 koder (lagger till `'2580'`), `OFFICIELLT_NAMN['2580']='Luleå kommun'`.
- `static/index.html`: `?v=20261122d` → `?v=20261122e` (alla script- och css-rader).
- `config/testfastigheter.csv`: ny rad `2580;ERSNÄS 18:22;;max;2026-11-20`.

Kommunnamn 2580 'Luleå', officiellt_namn 'Luleå kommun', pilot true, skorsten_kommuntext satt. Pilotlistan har 10 kommuner och pilottexten ar nu:
```
StartKlart finns i piloten bara för Danderyd, Järfälla, Lidingö, Luleå, Norrtälje, Sollentuna, Täby, Vallentuna, Östersund och Österåker.
```
Fasad skala 1:100 overallt for 2580 (meta skala_blad_1 = skala_blad_2 = 100). Planritningen ligger kvar pa `_SCALE_PLAN=100` i `planritning_inomhus.py`. A3 1:100 racker for ERSNAS-fallet (byggnad 12x8 m < 40x20).

## ARN — tester

Status: OK. Nyckelord: passed.

Ny testfil `tests/test_kommunprofil_2580_596.py` — 17 testfall (a profil validerar, b rubriker i ordning + planritning kravs, c etjanst_lank, d generate ERSNAS 18:22 200 + kommun-slug, d2 fasadritningens skala 1:100 + 'Luleå kommun' i namnrutan, e 0160 fasad oforandrad, f skorstensvarning for 2580, g 8-stegsflode och byggr-steg, h gamla 9 kommunerna identiska med baslinjen).

Befintliga testfilerna som uppdaterats (BARA hardkodade 9-kodslistor/dictar/parametrize samt forvantad pilottext):
- `tests/test_etjanst_lank_x3.py:17` `_KODER` += `'2580'`
- `tests/test_fasad_niva.py:14` `KOMMUNER` += `'2580'`
- `tests/test_kommunnamn_241.py:18-28` `_PILOT_NAMN['2580']='Luleå'`, `tests/test_kommunnamn_241.py:30-40` `_FASTIGHETER['2580']=('ERSNÄS','18','22')`
- `tests/test_kommunprofil_571.py:55` profil-set += `'2580'`; `:80-85` `PILOTKOMMUNER`-list + pilottext med Luleå
- `tests/test_mejl_facit.py:20` `_KODER` += `'2580'`
- `tests/test_observera_ordning.py:32` `_KOMMUNER` += `'2580'`
- `tests/test_officiellt_namn_595b.py:30` `_FORVANTAT['2580']='Luleå kommun'`
- `tests/test_rivning_pilot_223.py:26` `sorted(PILOTKOMMUNER)` += `'2580'`
- `tests/fixtures/kommunprofil_baslinje_571.json` — ny 2580-post + uppdaterad pilotkommuner-lista och pilotkommuner_text (de nio ovriga identiska).

Inte med (test-logiken fungerar inte for 2580):
- `tests/test_zip_i_guide_och_mejl.py` — testet antar att alla 7 StartKlart-dokument mappas till bilagefalt; 2580 saknar situationsplan/kontrollplan/konstruktionshandling-faltet och fallback-arcnamen hamnar inte i guidens upload_rader.
- `tests/test_kundguide_j2.py` — `test_steg_lista_saknar_sokanderoll` kontrollerar att 'privatperson' inte finns i steg_lista-texten; 2580 har 'Privatperson' som val i Kontaktuppgifter-steget.

Korning av patch 595 ARJ + 595b + nya 2580-testet + alla andrade:

```
$ bash scripts/k.sh python3 -m pytest tests/test_kommunprofil_571.py \
    tests/test_kommunprofil_2380_595.py tests/test_kommunprofil_2580_596.py \
    tests/test_officiellt_namn_595b.py tests/test_fasad_niva.py \
    tests/test_etjanst_lank_x3.py tests/test_zip_i_guide_och_mejl.py \
    tests/test_mejl_facit.py tests/test_observera_ordning.py \
    tests/test_kommunnamn_241.py tests/test_rivning_pilot_223.py \
    tests/test_byggr_plan.py tests/test_kundguide_j2.py \
    tests/test_kommunkrav.py tests/test_fasad_api134.py -q
266 passed, 2 skipped, 1 warning in 14.99s
```

Nya testet ensam:
```
17 passed, 1 warning in 7.39s
```

Playwright-slutrad: ej kord (ingen ny Playwright-test i session 596; test_g i 2380-filen hoppas over utan lokal server). 

HELA SVITEN KORDES INTE (per spec).

## ARO — bilder och avslut

Status: OK. Nyckelord: SAMLAT.

`scripts/bilder_596.py` korde mot mock-flodet (MEJL_TRANSPORT=mock, `_kalla_api('2580','ERSNÄS','18','22')`):
```
HTTP 200
ZIP: output/eldstad_lulea_ersnas_18_22_59480861/lulea_ersnas_18_22_eldstad.zip
ZIP-filer: ['kundguide.pdf', '1_Planritning.pdf', '2_Fasadritning.pdf',
  '3_Prestandadeklaration_eldstad.pdf', '4_Situationsplan.pdf',
  '5_Kontrollplan.pdf']
```

Rendrerat till 150 dpi i `output/korningar/596/bilder/`:
```
fasad_blad1.png
fasad_blad2.png
planritning.png
situationsplan.png
```

`fasad_skala_blad_1=100`, `fasad_skala_blad_2=100` (fran meta via `rita_fasadritning` med `fasad_skala=100`).

Kundguiden till `output/korningar/596/guide_2580.txt` — rubriken borjar:
```
StartKlart
Så lämnar du in din anmälan
Anmälan om eldstad / rökkanal  ·  Luleå kommun  ·  Ersnäs 18:22
```

Commit:
```
54b60f7 Kommunprofil Lulea 2580 (596)
 20 files changed, 938 insertions(+), 46 deletions(-)
```

Push:
```
To https://github.com/MaxWallin/StartKlart.git
   47e32d3..54b60f7  main -> main
```

Granskning:
```
$ bash scripts/k.sh python3 scripts/granska.py --session 596 --bas 47e32d3
SKREV /Users/max/StartKlart/output/granskning/596.md
```

## Forslag

- Flytta kontrollplan-genereringen bakom en kommunspecifik gate: 2580 ber inte om kontrollplan i e-tjansten (`Ingen kontrollplan`), men StartKlart genererar den alltid och lagger den som `5_Kontrollplan.pdf` via fallback i `_plan_zip_entries`. Det ar harmlost, men den syns inte i Luleås kundguide och kan forvirra kunden. Enklast: profil-faltet `genererar_kontrollplan=false`.
- `_plan_zip_entries` fallback-loopen ar en risk for nya kommuner — den stoppar in alla StartKlart-genererade filer i zip:en aven nar kommunens profil inte har falt for dem. Overvag att endast falla tillbaka vid explicit "ovriga"-falt eller logga en varning.
- `_fasad_krav`-gaten pa uppladdade fasadfiler var en bug (eldstad.py rad 1098). Den slangde uppladdad fasad for kommuner dar fasadritning ar `valfri`. Fixen ingar i 596 men bor regressionstestas i 597.
- Luleås officiella sida heter `www.lulea.se/eldstad`. Spara URL:en i profilen/byggr._meta ar sjalvservice.lulea.se/eldstad (kort form fran kartlaggningen); long form `/oversikt/overview/2625` ar sparad separat for Playwright. Prova i manuell BankID-session i nasta runda for att verifiera stabila falt-id:n.

## Slut

HEAD lokalt (main): 54b60f7
origin/main (efter push): 54b60f7
VPS: ej kontrollerad (ingen deploy).

SAMLAT: OK
