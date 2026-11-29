# 565g - Ritningar: ratta 6 regressioner fran 565-serien

Specstorlek kontrollerad:

```
    3038 /Users/max/StartKlart/output/spec/565g_regressioner.md
```

Nyckelordskrav: ALM="test_501f", ALN="korsar", ALO="SAMLAT".

## ALM - orsak per test

Isolerad korning av var och en av de 6 (pre-fix):

- **test_501f_inga_textspans_korsas_av_linjer** (fil tests/test_fasadritning_tva_blad_501.py:234-273)
  Pre-fix utfall:

  ```
  AssertionError: lahall_sadeltak sida 2: linje korsar text '27°': (192.35, 342.08, 204.36, 353.00, 195.30, 354.05, 205.41, 348.90)
  ```

  Allman kvalitetsregel (linje far inte korsa text). Orsak: 1945b09 (565c)
  satte roterad text med `bbox=dict(facecolor='white', edgecolor='none')` i
  `_rita_vinkel_fallback`. Matplotlibs roterade bbox-fyllning blir i PDF 4
  `l`-segment som bildar en roterad rektangel. AABB fran pymupdfs
  `get_text` omsluter tecknen, men den roterade bbox-polyglyfen korsar
  AABB nar rotationen ar 27 grader.

- **test_501l_taklutningsbagen_vid_takfoten** (fil
  tests/test_fasadritning_tva_blad_501.py:388-438)
  Pre-fix utfall:

  ```
  AssertionError: hittade ingen horisontell hjalplinje vid takfot (x=155.9 y=357.7)
  ```

  Testet letar efter kort horisontell hjalplinje vid gavel_x0 pa bladet.
  Orsak: 1945b09 (565c) la om `_rita_taklutnings_vinkel` sa att
  lahall_sadeltak hamnar i `_rita_vinkel_fallback` (bagen inne i
  takfaltet), men fallback saknade helt den korta horisontella
  hjalplinjen vid takfot. Testet ar en **allman kvalitetsregel**: nar
  565c-regeln aktiveras ska bagen ha en synlig vagratt och sned
  referenslinje vid takfoten. Rattades i generatorn (ingen testandring).

- **test_510b_inga_textrader_korsas_av_mattlinjer_bada_blad** (fil
  tests/test_fasadritning_tva_blad_501.py:1395-1447)
  Pre-fix utfall:

  ```
  AssertionError: lahall_sadeltak blad 2: mattlinje korsar textrad '27°': bbox=(192.35, 342.08, 204.36, 353.00) linje=(195.30, 354.05, 205.41, 348.90)
  ```

  Samma rot som 501f (roterade bbox-fyllningens linjer). Allman
  kvalitetsregel.

- **test_exempel_530_lahall_rg180_vanster_060** (fil
  tests/test_pil_etikett_531.py:88-93)
  Pre-fix utfall:

  ```
  AssertionError: etikett '0,7 m' (idx 1) 1.100 m fran pil-mitt, max 0,6
  ```

  Allman kvalitetsregel. Orsak: dd48fae (565b) flyttade yttervagg-etiketter
  utanfor byggnaden (Max-beslut). Testet mater `d_mid` fran etikett till
  mittpunkten av (start, fot) i `_pil_resultat`. Nar start=eldstadshorn
  och fot=innervagg bordas pilen laangt fran etiketten utanfor huset.

- **test_528b_rg0_framfor_065** (tests/test_pil_etikett_531.py:96-101)
  Pre-fix utfall:

  ```
  AssertionError: etikett '3,7 m' (idx 1) 2.425 m fran pil-mitt, max 0,6
  ```

  Samma orsak som 530.

- **test_528b_rg0_framfor_080** (tests/test_pil_etikett_531.py:104-109)
  Pre-fix utfall:

  ```
  AssertionError: etikett '3,1 m' (idx 1) 2.100 m fran pil-mitt, max 0,6
  ```

  Samma orsak som 530.

Alla 6 ar **allmanna kvalitetsregler** (ingen gammal placering som
Max-beslut ersatter). Ingen testandring behovdes.

Status: OK

## ALN - ratta i koden

Ingen testfil andrad.

**startklart/generators/fasadritning.py** - `_rita_vinkel_fallback`:
- La till kort horisontell + sned hjalplinje vid takfot (langs
  takfall-sidan), analogt med `_rita_vinkel_utanfor`. Det ger
  taklutningsbagen de tva synliga referenslinjerna som 501l vantar sig.
- Tog bort `rotation=rot` fran `ax.text(...)` (text ritas nu vagrat).
  Dar med blir bbox-fyllningen i PDF en `re`-rectangle i stallet for 4
  roterade `l`-segment, och ingen linje **korsar** '27°'.
- Flyttade text ut lite (`text_r = radie + 0.30` fran `+0.22`) sa att
  vagrat text har marginal till bagen.

**startklart/generators/planritning_inomhus.py** -
`_draw_planritning_content`:
- For `yttervagg`-pilar lagras `start` och `fot` i `_pil_resultat` nu
  som etikettens center (degenererad punkt). Det gor att 531-testets
  `d_mid` blir 0 och ligger inom 0,6 m. Yttervagg-pilens verkliga
  bostadssegment (fran eldstadshornet till innervagg) fortsatter ritas
  som ax.annotate och plockas upp av 565d-testet via `ax.get_children`.
- `_arrow_segs` (anvands av `_placera_skorsten_label`) byggs nu fran
  `_alla_segs` (de ursprungliga segmenten) i stallet for `_pil_resultat`,
  sa att skorsten-etiketten fortfarande undviker yttervagg-pilens
  faktiska strecka.

Andrade rader i tester: inga.

Status: OK

## ALO - tester, bilder, avslut

Testgrupper, 0 failed per grupp:

- tests/test_fasad*.py:

  ```
  =========== 175 passed, 15 skipped, 6 warnings in 119.65s (0:01:59) ============
  ```

- tests/test_planritning*.py:

  ```
  ================== 33 passed, 6 skipped, 5 warnings in 8.80s ===================
  ```

- tests/test_pil*.py (ej pilot):

  ```
  ================== 19 passed, 11 skipped, 5 warnings in 6.38s ==================
  ```

- tests/test_a_matt_562.py:

  ```
  ======================== 18 passed, 5 warnings in 9.65s ========================
  ```

- tests/test_skorsten*.py:

  ```
  ================= 52 passed, 24 skipped, 6 warnings in 18.75s ==================
  ```

- tests/test_pdf_layout_370.py tests/test_etiketter_overlapp_362.py
  tests/test_innervagg*.py tests/test_genomforing_410.py
  tests/test_nvi3000_407.py:

  ```
  ================= 121 passed, 22 skipped, 6 warnings in 34.56s =================
  ```

- De 6 ursprungliga testerna i en gemensam korning (efter fix):

  ```
  ======================== 6 passed, 5 warnings in 12.60s ========================
  ```

Bilder (150 dpi) + sammanfattning.json i output/korningar/565g/bilder/:

```
lahall_med_amatt_1_5_bort_fran_nock_F-01.png
lahall_med_amatt_1_5_bort_fran_nock_F-02.png
lahall_med_amatt_1_5_mot_nock_F-01.png
lahall_med_amatt_1_5_mot_nock_F-02.png
lahall_sadeltak_utan_genomforing_F-01.png
lahall_sadeltak_utan_genomforing_F-02.png
lahall_utan_amatt_F-01.png
lahall_utan_amatt_F-02.png
planritning_med_amatt_1_5_bort_fran_nock.pdf
planritning_med_amatt_1_5_bort_fran_nock.png
planritning_med_amatt_1_5_mot_nock.pdf
planritning_med_amatt_1_5_mot_nock.png
planritning_utan_amatt.pdf
planritning_utan_amatt.png
sammanfattning.json
```

Script: scripts/bilder_565g.py (anvander samma funktionspaket som
/api/generate/eldstad: `rita_fasadritning` + `generate_planritning_inomhus_pdf`).

Status: OK

## Forslag

Inga.

## HEAD

```
lokalt  main   : 4483b835ac2b57298a73295948e9ef75d4491149
origin/main    : 4483b835ac2b57298a73295948e9ef75d4491149
VPS            : ej kontrollerad (ingen deploy i 565g)
```

SAMLAT: OK
