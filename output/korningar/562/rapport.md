# Rapport 562 — A-matt + genomforing i tak pa annat stalle, invandig streckad rokkanal

## AJH — kartlaggning. Status: OK

Skriven till `output/korningar/562/kartlaggning.md`. Cite: `startklart/routes/eldstad.py:326-370` (`_bygg_fasad_dict`), `startklart/generators/fasadritning.py:1648-1680` (val av `_px/_py`), `startklart/rules/skorsten_genomforing.py:60-68` (sparr 3 — utkast → noll), `tests/test_sparr3_utkast_434.py:20-45` (sparrens bevakare). Inga andringar i `data/regler/`, `docs/regler/`, `_sparrar/` eller hooken behovs — sparr 3 blockerar fortfarande auto-sneddragning (regelgrenen), medan anvandarens punkt gar in via nytt formularfalt och forbigar regelanropet.

```
$ bash scripts/k.sh wc -c /Users/max/StartKlart/output/spec/562_a_matt_genomforing.md
    4206 /Users/max/StartKlart/output/spec/562_a_matt_genomforing.md
```

## AJI — indata och berakning. Status: OK

- Nya formularfalt `genomforing_x`, `genomforing_y` i `/api/eldstad/fasad_forhandsvisning` och `/generate/eldstad`.
- Ny helper `_parse_genomforing` validerar: inom polygon (400 om utanfor), och tomt → None.
- `_bygg_fasad_dict` tar `genomforing_x/y`, mappar via `fasad_geometri.skorsten_lage` → `genomforing_x_m, genomforing_y_m` i OBB-lokalt. `a_matt_m = round(hypot(dx, dy), 2)`.
- `fasadritning.py:_rita_fasadritning` bypassar auto-`genomforing()` nar anvandaren angivit punkt; satter `_px/_py = genomforing_*`, `_a_matt_m`, `_a_punkt_m = 0`.
- Validering `0 <= a_matt <= 6 m` i JS vid drag; backend klampar via polygon-constraint.
- Meta exponerar `a_matt_m`, `genomforing_x_m`, `genomforing_y_m`.

Verifierad mot lokal server (KUNDFLODE=1, MEJL_TRANSPORT=mock):

```
$ python3 -c "...urllib POST /api/eldstad/fasad_forhandsvisning..."
utan: a_matt_m= None gy= 2.5
med : a_matt_m= 1.5 gy= 4.0 cc= 0.35
utanfor status= 400 b'{"detail":"Genomf\xc3\xb6ringen m\xc3\xa5ste ligga inom byggnaden"}'
```

## AJJ — frontend steg 3. Status: OK

Tillagd i `static/index.html` (efter zoner-panel i `#eldp3`):
- Rubrik "Genomforing i tak" + fraga "Gar skorstenen genom taket rakt ovanfor eldstaden?" (seg Ja / Nej, forval Nej).
- Text under: "Rokkanalen dras inne i huset enligt tillverkarens anvisning."
- A-matt-falt (`#eld-amatt-m`) tvingar 0-6 m, med hint om drag.

I `static/js/eldstad.js`: `eldGenomforing`-state, canvas-drag av andra markoren (pointerdown/move/up med snap till polygon och 6 m-limit), `eldGenomfrSet`, `eldAmattInput`, `_eldAmattUppdatera`, `_eldGenomfrBlockUppdatera`. Nar `eldGenomfrVal === 'nej'` ritas: streckad linje eldstad→genomforing, vit kvadrat markor (ca 0,25 m), etikett "Genomforing" + A-matt-badge.

`?v=` bumpad till `20261118b` (12 forekomster i `static/index.html`).

Playwright-sanity (dator 1280x900 + iPhone-emulering 390x844 med touch) via `scripts/pw_a_matt_562.py` mot kor server KUNDFLODE=1, MEJL_TRANSPORT=mock:

```
$ python3 scripts/pw_a_matt_562.py
desktop: fore='0,00' efter='1,50'
mobile: fore='0,00' efter='1,50'
OK
```

## AJK — ritningar (fasad + planritning). Status: OK

- Fasadritning `_rita_vy_langsida` + `_rita_vy_gavel`: ny helper `_rita_invandig_rokkanal` ritar streckad linje eldstad-anslutning (y=1,2 m) → genomforing (`sk_bot`), label "Rokkanal (invandig, dold)", horisontell "A-matt X,XX m" med tunna hjalplinjer. Ritas endast nar `_a_matt_m > 0` och ej utanpaliggande.
- Anmarkningar fick tva nya rader: "A-matt X,XX m" + teckenforklaring "Streckad linje = invandig rokkanal".
- Planritning `planritning_inomhus._draw_planritning_content`: nar `skorsten_pos_m` ges med a-matt > 0 ritas genomforingen som vit kvadrat med skorstenens bredd, streckad linje mellan markorerna och "A-matt X,XX m"-etikett.
- Bilder renderade (150 dpi) i `output/korningar/562/bilder/`:

```
$ ls -la output/korningar/562/bilder/
lahall_utan_amatt_F-01.png             124541
lahall_utan_amatt_F-02.png             133535
lahall_med_amatt_1_5_mot_nock_F-01.png 134149
lahall_med_amatt_1_5_mot_nock_F-02.png 152721
planritning_utan_amatt.png              44777
planritning_med_amatt_1_5.png           51401
```

## AJL — tester och avslut. Status: OK

Nytt: `tests/test_a_matt_562.py` (8 testfall). Alla rorande testfiler ur 559 AIS-listan + `test_pdf_layout_370` + `test_etiketter_overlapp_362` kordes gront:

```
$ python3 -m pytest tests/test_a_matt_562.py tests/test_fasadritning_tva_blad_501.py tests/test_sparr3_utkast_434.py tests/test_genomforing_410.py tests/test_rattning_411.py tests/test_fasad_nvi3000_408.py tests/test_skorstenshojd_544.py tests/test_skorsten_nock_475.py tests/test_pdf_layout_370.py tests/test_etiketter_overlapp_362.py tests/test_fasadlayout_449.py tests/test_lahall_vyer_449.py -q
163 passed, 10 skipped, 6 warnings in 128.77s (0:02:08)
```

```
$ python3 -m pytest tests/test_fasadritning_aa.py tests/test_fasadritning_y4.py tests/test_fasadritning_z5.py tests/test_skala_ritningar_409.py tests/test_fasad_steg2.py tests/test_matpunkt_546.py tests/test_skorsten_bredd_529.py tests/test_fasad_bredd_526.py tests/test_fasad_takbelaggning_326.py tests/test_fasad_takbel_placering_330.py tests/test_fasadritning_skorsten_langsida.py tests/test_fasadritning_skorsten_bas_langsida.py tests/test_firma_bock_459.py tests/test_namnruta_kommun_538.py -q
130 passed, 6 skipped, 6 warnings in 42.64s
```

```
$ python3 -m pytest tests/test_regelgaranti_434.py tests/test_steg4_rader_414.py tests/test_os_kvalitet_444.py tests/test_befintlig_skorsten_424.py -q
30 passed, 10 skipped, 6 warnings in 12.99s
```

```
$ python3 -m pytest tests/test_flamma_planritning_336.py tests/test_planritning_namnruta_537.py tests/test_planritning_pilar_355.py tests/test_planritning_rum_316.py -q
23 passed, 5 warnings in 11.93s
```

Playwright (ovan).

## Forslag

- STATUS.md/docs-uppdatering: kor en docs-commit efter denna.
- Overvag att stilla av A-matt-badge nar den krockar med eldstadens flamma (overlay). Mindre viktigt — ingen test fallerade.
- Pa langre sikt: lyft sparr 3 (regelstatus `skorsten_genomforing` -> `facit`) om Max vill att auto-sneddragning ska vara pavaloptionell default igen. Kraver Regelandring godkand: skorsten_genomforing.

## HEAD

```
$ bash scripts/k.sh git log -1 --oneline
169028a A-matt + genomforing i tak pa annat stalle, streckad invandig rokkanal (562)
$ bash scripts/k.sh git rev-parse origin/main
169028a2454b3da24d8f0b7942aae84d0b222f30
```

HEAD lokalt (main) = origin/main = `169028a`. VPS ej kontrollerad (ingen deploy).
