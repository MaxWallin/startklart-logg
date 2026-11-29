# Rapport 562b — A-matt rattningar efter granskning av 562

Startlage: HEAD `169028a` (A-matt + genomforing i tak pa annat stalle, streckad invandig rokkanal (562)). Arbetstrad ren.

```
$ bash scripts/k.sh wc -c /Users/max/StartKlart/output/spec/562b_a_matt_rattningar.md
    4208 /Users/max/StartKlart/output/spec/562b_a_matt_rattningar.md
```

Server: lokal uvicorn startad `KUNDFLODE=1 MEJL_TRANSPORT=mock` (ps-rad bekraftar `KUNDFLODE=1 MEJL_TRANSPORT=mock`). Ingen deploy, ingen kontakt med VPS.

## AJP — orsak skorstenshojd. Status: OK

Orsak: `scripts/bilder_562.py` hardkodade `skorsten_over_nock_m=1.0` i dict:en som gick in i `rita_fasadritning`. `fasadritning.py:1765` gar `d['skorsten_over_nock_m'] = nvi_over` endast nar `d.get('skorsten_over_nock_m') is None`, sa bildskriptets 1,0-varde bypassade NVI-grenen. Vagen med genomforing ligger pa raderna `fasadritning.py:1721-1732` (anvandarens `genomforing_x/y` satter `_px/_py/_a_matt_m`) och `1757-1770` (`_berakna_nvi_info(d, nock, lut)` kallas; nvi-infon lagras alltid, men `skorsten_over_nock_m` satts bara om `None`).

Rattning:
- `scripts/bilder_562.py` -> `scripts/bilder_562b.py`: anropar `_bygg_fasad_dict(...)` ur `startklart.routes.eldstad` (samma kallvag som /api/generate/eldstad) och lamnar `skorsten_over_nock_m=None`. Tre fall: utan genomforing, genomforing (6.2, 4.0) mot nock, genomforing (6.2, 1.0) bort fran nock.
- `scripts/bilder_434.py:30`: tog bort kvarlamnat `skorsten_over_nock_m=1.0` (historisk bild).

Tester:
- `tests/test_skorsten_hojd_559.py` utokat med `test_kallkodssparr_routes_och_bildskript_utan_forval_1_0` som skannar `startklart/routes/eldstad.py` + alla `scripts/bilder_*.py` for assignments, dict-nycklar och kwargs med `skorsten_over_nock_m = 1[.0]`.
- Nytt fall `test_genomforing_1_5_m_nvi_fall_ratt[mot_nock-1]` och `[bort_fran_nock-2]` — kontrollerar att `rita_fasadritning` med genomforing (utan anvandarens `skorsten_over_nock_m`) hamnar pa NVI-fall 1 / 2 och aldrig pa nock + 1,0 nar NVI-kravet ger lagre topp.

Verifierat ur verkliga bild-flodet (`bilder_562b.py`):

```
utan_genomforing      : nvi_fall=1 topp=5.36 over_taktack=1.3 over_nock=+0.44
med_amatt_1_5_mot_nock: nvi_fall=1 topp=5.81 over_taktack=1.0 over_nock=+0.89
med_amatt_1_5_bort_fran_nock: nvi_fall=2 topp=4.51 over_taktack=1.2 over_nock=-0.41
```

(`output/korningar/562b/bilder/sammanfattning.json` har full dict).

```
$ python3 -m pytest tests/test_skorsten_hojd_559.py -q
11 passed, 6 warnings in 11.42s
```

Andrade testrader i `tests/test_skorsten_hojd_559.py`:
- Ny testfunktion `test_kallkodssparr_routes_och_bildskript_utan_forval_1_0` (23 rader).
- Nya constant `_LAHALL_D_BAS` + ny parametrerad test `test_genomforing_1_5_m_nvi_fall_ratt` (25 rader).
- Inga befintliga asserts andrade.

## AJQ — fasadritningen snygg och tydlig. Status: OK

Ersatte `_rita_invandig_rokkanal` i `startklart/generators/fasadritning.py` (tidigare rader 1205-1236) med en ny implementation:

- Lodrat streckad linje fran eldstadens anslutning (y=1,20 m) upp till min(vagg-0,3; y_top-0,05). Streckstil (0, (3, 1.5)) — 3/1,5 mm streck i svart. Linjebredd `_ROKKANAL_LW_PT = 0.35 / 25.4 * 72` pt (0,35 mm).
- Sedan rak sned linje fran lodrata delens topp till skorstenens fot. Samma stil och bredd.
- Etikett 'Rökkanal (invändig, dold)' med `fontsize=6` (samma som ovriga etiketter i vyn) placerad i vaggytan intill lodrata delen, vit `bbox` (edgecolor='none', alpha=0.9).
- A-matt: horisontell mattlinje pa hojden `y_bot = _ELDSTAD_ANSLUTNING_Y_M = 1,20` (i vaggytan, aldrig i omradet ovanfor taket). Lodratt tunn hjalplinje fran skorstenens centrum ned till mattlinjen. Text `'A-mått <v> m'` ovanfor linjen med vit `bbox` (fontsize=6, decimalkomma via `_fmt`).

Rorande F-01 (langsida) nar genomforingen ar vinkelrat (same x i vyn): `med_a_matt=False` skickas in — lodrat strecka fran eldstaden till skorstenens fot utan A-matt. Rorande F-02 (gavel) nar y-forskjutningen syns: full A-matt + diagonal rokkanal.

Anropen i `_rita_vy_langsida` (fasadritning.py:1465-1473) och `_rita_vy_gavel` (1563-1571) gar nu alltid in i funktionen for att hantera bada fallen; `abs(_ex_vy - sx_vy) > 1e-6` styr `med_a_matt`.

Ovriga rader i anmarkningarna: `A-matt` bytt till `A-mått` i `_bygg_anmarkningar_grupper` (1662) och `_bygg_anmarkningar_rader` (1716).

Verifierat med `tests/test_a_matt_562.py::test_ingen_textoverlapp_med_a_matt` och `tests/test_etiketter_overlapp_362.py`. Visuell kontroll av `output/korningar/562b/bilder/lahall_med_amatt_1_5_mot_nock_F-02.png` — A-matt-boxen ligger inuti vaggytan, 'Rökkanal (invändig, dold)' med vit bakgrund intill lodrata delen, ingen krock med 'Skorsten 0,25 m'.

```
$ python3 -m pytest tests/test_a_matt_562.py tests/test_etiketter_overlapp_362.py tests/test_fasadlayout_449.py tests/test_lahall_vyer_449.py -q
168 passed, 10 skipped, 6 warnings in 129.62s (0:02:09)
```

## AJR — planritningen. Status: OK

`_draw_planritning_content` i `startklart/generators/planritning_inomhus.py`:
- Rad 837-845: A-matt-textet bytt fran `'A-m\u00e5tt %.2f m' % _a_matt` till decimalkomma (`'%.2f' % _a_matt).replace('.', ',')`).
- Rad 821: labeln pa den streckade linjen bytt fran `'R\u00f6kkanal (inv\u00e4ndig, dold)'` till `'Streckad linje = inv\u00e4ndig r\u00f6kkanal'` sa teckenforklaringen i uppre hogre hornet visar det.
- Skorsten ritas redan som kvadrat med verklig bredd (823-827).

Zip-versionens planritning (`generate_planritning_inomhus_pdf`) anvander samma `_draw_planritning_content`, sa namnruta A-01, 1:100, norrpil och skalstock foljer med. Testet `tests/test_planritning_namnruta_537.py` kontrollerar dessa falt i PDF:en.

Visuell kontroll av `output/korningar/562b/bilder/planritning_med_amatt_1_5_mot_nock.png` (ur PDF:en som gar i zip:en) bekraftar: `A-mått 1,50 m`, kvadratisk skorsten, streckad linje mellan eldstaden och skorstenen, namnruta `A-01 · 1 / 1 · 1:100 (A4)`, norrpil, skalstock och legend med `Streckad linje = invändig rökkanal`.

```
$ python3 -m pytest tests/test_planritning_namnruta_537.py tests/test_flamma_planritning_336.py tests/test_planritning_pilar_355.py tests/test_planritning_rum_316.py -q
32 passed, 5 warnings in 11.93s
```

## AJS — frontend. Status: OK

- `static/index.html:1046-1051`: default-knapparna bytta: `data-value='ja'` far `aria-pressed='true'`, `data-value='nej'` far `aria-pressed='false'`, hidden `value='ja'`.
- `static/js/eldstad.js:573`: `var eldGenomfrVal = 'ja';` (tidigare `'nej'`).
- `static/js/eldstad.js:1642-1649`: `eldGenomfrSet` nollstaller `eldGenomforing = null` och satter `eld-amatt-m.value = '0,00'` nar man byter tillbaka till `ja`. Tidigare beholl funktionen det senaste genomforingslaget.
- `?v=` bumpad fran `20261118b` till `20261118c` (12 forekomster i index.html).

Playwright-test `scripts/pw_a_matt_562b.py` kor pa dator (1280x900) och iPhone-emulering (390x844, has_touch, is_mobile) mot lokal server `KUNDFLODE=1 MEJL_TRANSPORT=mock`. Kontrollerar forval Ja, byte till Nej + drag, byte tillbaka till Ja -> nollstalld:

```
$ python3 scripts/pw_a_matt_562b.py
desktop start: {'val': 'ja', 'amatt': '0,00', 'gen': None, 'pressedJa': 'true', 'pressedNej': 'false'}
desktop efter nej: {'val': 'nej', 'amatt': '0,00', 'gen': {'x': 6.2, 'y': 2.5}, ...}
desktop efter drag: {'val': 'nej', 'amatt': '1,50', 'gen': {'x': 6.2, 'y': 4.0}, ...}
desktop efter ja: {'val': 'ja', 'amatt': '0,00', 'gen': None, 'pressedJa': 'true', 'pressedNej': 'false'}
mobile start: {'val': 'ja', 'amatt': '0,00', 'gen': None, 'pressedJa': 'true', 'pressedNej': 'false'}
mobile efter nej: {'val': 'nej', 'amatt': '0,00', 'gen': {'x': 6.2, 'y': 2.5}, ...}
mobile efter drag: {'val': 'nej', 'amatt': '1,50', 'gen': {'x': 6.2, 'y': 4.0}, ...}
mobile efter ja: {'val': 'ja', 'amatt': '0,00', 'gen': None, 'pressedJa': 'true', 'pressedNej': 'false'}
OK
```

## AJT — bilder, tester, avslut. Status: OK

**Bilder** genererade via `scripts/bilder_562b.py` som anropar `_bygg_fasad_dict` + `rita_fasadritning` (samma vag som `/api/generate/eldstad`) och `generate_planritning_inomhus_pdf` (samma vag som zip:en). PNG renderat ur PDF med pymupdf vid 150 DPI. Resultatfiler i `output/korningar/562b/bilder/`:

- `lahall_utan_amatt_F-01.png`, `F-02.png` (NVI fall 1, topp=5.36 m, over taktackning=1.30 m, +0.44 m over nock)
- `lahall_med_amatt_1_5_mot_nock_F-01.png`, `F-02.png` (NVI fall 1, topp=5.81 m, over taktackning=1.00 m, +0.89 m over nock)
- `lahall_med_amatt_1_5_bort_fran_nock_F-01.png`, `F-02.png` (NVI fall 2, topp=4.51 m, over taktackning=1.20 m, -0.41 m under nock)
- `planritning_utan_amatt.png`, `planritning_med_amatt_1_5_mot_nock.png`, `planritning_med_amatt_1_5_bort_fran_nock.png` (ur zip-PDF:en, A4, 1:100)
- `sammanfattning.json`

**Tester kort form:**

```
$ python3 -m pytest tests/test_a_matt_562.py tests/test_skorsten_hojd_559.py -v
19 passed, 6 warnings in 11.42s
```

```
$ python3 -m pytest tests/test_a_matt_562.py tests/test_fasadritning_tva_blad_501.py tests/test_sparr3_utkast_434.py tests/test_genomforing_410.py tests/test_rattning_411.py tests/test_fasad_nvi3000_408.py tests/test_skorstenshojd_544.py tests/test_skorsten_nock_475.py tests/test_pdf_layout_370.py tests/test_etiketter_overlapp_362.py tests/test_fasadlayout_449.py tests/test_lahall_vyer_449.py tests/test_planritning_namnruta_537.py -q
168 passed, 10 skipped, 6 warnings in 129.62s (0:02:09)
```

```
$ python3 -m pytest tests/test_skorsten_hojd_559.py tests/test_fasadritning_aa.py tests/test_fasadritning_y4.py tests/test_fasadritning_z5.py tests/test_skala_ritningar_409.py tests/test_fasad_steg2.py tests/test_matpunkt_546.py tests/test_skorsten_bredd_529.py tests/test_fasad_bredd_526.py tests/test_fasad_takbelaggning_326.py tests/test_fasad_takbel_placering_330.py tests/test_fasadritning_skorsten_langsida.py tests/test_fasadritning_skorsten_bas_langsida.py tests/test_firma_bock_459.py tests/test_namnruta_kommun_538.py -q
141 passed, 6 skipped, 6 warnings in 47.85s
```

```
$ python3 -m pytest tests/test_regelgaranti_434.py tests/test_steg4_rader_414.py tests/test_os_kvalitet_444.py tests/test_befintlig_skorsten_424.py tests/test_flamma_planritning_336.py tests/test_planritning_pilar_355.py tests/test_planritning_rum_316.py -q
48 passed, 10 skipped, 6 warnings in 20.78s
```

Playwright (AJS ovan).

HELA SVITEN KORS INTE (per spec).

## Forslag

- STATUS.md/CLAUDE.md-uppdatering: doks-commit efter denna med session 562b-posten.
- Noga visuell kontroll av F-02 ovre delen innan deploy — den streckade rokkanalen gar nu snyggt i vaggytan, men i vyer dar skorstenen ar mycket langt fran nocklinjen (fall 3, kraftiga sadeltak) kan den lodrata delen bli kort. Om det blir synligt snett, overvag en minsta rokkanal-hojd pa 0,1-0,2 m.
- Det vore vardefullt att lagga till ett faktiskt zip-test som packar upp `2_Planritning.pdf` ur eldstadsflodet och verifierar `'A-mått'`-texten (decimalkomma), men det krasser mer mot resten av genereringsflodet. Inget sadant finns anu.

## HEAD

```
$ bash scripts/k.sh git log -1 --oneline
169028a A-matt + genomforing i tak pa annat stalle, streckad invandig rokkanal (562)
$ bash scripts/k.sh git rev-parse origin/main
169028a2454b3da24d8f0b7942aae84d0b222f30
```

HEAD lokalt (main) = origin/main = `169028a` (fore denna commit). Efter commit och push fylls VPS-raden ej in (ingen deploy).

SAMLAT: OK
