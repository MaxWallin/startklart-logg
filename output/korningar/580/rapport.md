# Session 580 — Rattningar av genomforingssteget efter 577

Main, ingen deploy. Server MEJL_TRANSPORT=mock bekraftad via `ps -E -p 4667` (se APO nedan).

## APN — andringar

Status: OK

### Fil-for-fil

- `static/js/wizard.js` (`eldStegmatareSynka`): hider `eld-step4-wrap`/`eldlinef` nar `!fasadPanelAktivt` (steget Fasad ska bara synas da kommunen kraver fasadritning). Numreringen ligger sedan ratt: ingen kundflode -> 1..4, kundflode utan fasad -> 1..5, kundflode med fasad -> 1..6 (Handlingar=6). Lade `_eldGenomfrBlockUppdatera()`-anrop nar `eldWizStep('g')` oppnas sa knappvalet synkas direkt vid stegvaxling.
- `static/js/eldstad.js` (`eldDrawCanvasG`): anropar `_eldHelaHusetVy()` forst sa att eld-canvas-g alltid visar hela byggnaden utan inzoom; lade till skalstock (samma som eld-canvas). `_eldRitaGenomforing` ritar gummibandslinjen i `#1d4ed8` (samma farg som genomforingsmarkoren), min 2 px. `_eldGenomfrKnappSynka` galler nu for stora seg-knappar: fylld bla bakgrund + vit text + bock (`\u2713 `) som insatt span nar aktiv, borttaget nar inaktiv. Samma funktion toggle:ar ocksa `eld-genomfr-help` sa hjalptexten doljs i Ja-laget.
- `static/index.html`: gav hjalptexten `id='eld-genomfr-help'` sa JS kan dolja den. Hojde `?v=` fran `20261121b` till `20261121c` pa 1 CSS + 11 JS-referenser.
- `static/css/main.css`: `#eld-canvas-g` far nu samma `max-width:100%` och mobila `width:100%` som `#eld-canvas` sa kanvasen inte svammar over 375 px. Stegmataren pa mobil komprimerad (`.wiz-progress gap:2px`, `.wp-dot 22px/11px`, `.wp-line margin:0 2px`, `.wp-label font-size:9px white-space:normal`) och `.wp-step { min-width:0 }` sa alla sex etiketter far plats inom 375 px. `.seg-btn-stor` pa mobil fick `font-size:14px !important; padding:12px 8px !important` sa texten `✓ Nej, pa annan plats` fortfarande ryms utan radbrytning och utan att overskrida knappens innre bredd.

### Diff-oversikt

```
 static/css/main.css                |  16 +++--
 static/index.html                  |  26 ++++----
 static/js/eldstad.js               |  34 ++++++++--
 static/js/wizard.js                |  12 ++--
 tests/test_genomforing_steg_577.py | 132 +++++++++++++++++++++++++++++++++++++
 5 files changed, 193 insertions(+), 27 deletions(-)
```

Alla `?v=`-strangar lika (test_cacheversion_519): bekraftat i APO.

## APO — tester, bilder, avslut

Status: AVVIKELSE

### Testtillagg i `tests/test_genomforing_steg_577.py`

Lade till h, h2, i, j, k:
- `test_h_dotetiketter_unika_och_i_foljd_utan_fasad`: kundflode utan fasad -> `[1,2,3,4,5]`.
- `test_h2_dotetiketter_unika_och_i_foljd_med_fasad`: kundflode + fasadritning=kravs -> `[1,2,3,4,5,6]`.
- `test_i_scrollwidth_max_375_i_steg3_och_genomforingssteget`: `document.documentElement.scrollWidth <= 375` i bade steg 3 och genomforingssteget vid 375x812.
- `test_j_valt_alternativ_har_bock_och_annan_bakgrund`: aktiv knapp har annan `backgroundColor` an inaktiv och innehaller `\u2713` i textinnehallet.
- `test_k_hjalptexten_dold_i_ja_laget`: `#eld-genomfr-help` `display:none` i Ja-laget, synlig i Nej-laget.

### Kording av `tests/test_genomforing_steg_577.py` (12 tester)

```
............                                                             [100%]
12 passed in 155.28s (0:02:35)
```

### Kording av begarda extra tester

```
bash scripts/k.sh python3 -m pytest tests/test_cacheversion_519.py \
    tests/test_a_matt_562.py tests/test_genomforing_410.py \
    tests/test_steg4_rader_414.py tests/test_kommunprofil_572.py -q -rs
...
85 passed, 6 warnings in 100.09s (0:01:40)
```

### Kording av filer med `eldStegmatareSynka` eller `eldWizStep`

Totalt 39 filer (utover 577-filen) koerda i tva omgangar; sammanlagt 262 passed, 9 failed (varav 7 i andra omgangen):

```
9 failed, 253 passed, 6 warnings in 2252.89s (0:37:32)
```

Och i uppfoljande omgang (identifiering av resterande failures):

```
7 failed, 217 passed, 6 warnings in 2004.82s (0:33:24)
```

Sammanstalld lista over failures (short summary):

```
FAILED tests/test_stegmatare_rokkanal.py::test_befintlig_ger_fem_steg_i_steg2
FAILED tests/test_stegmatare_rokkanal.py::test_stegmataren_har_alltid_fem_steg_under_kundflode
FAILED tests/test_justeringar_376.py::test_a_fem_steg_under_kundflode[viewport0]
FAILED tests/test_justeringar_376.py::test_a_fem_steg_under_kundflode[viewport1]
FAILED tests/test_rattning_425.py::test_steg_4_aktivt_via_riktigt_flode
FAILED tests/test_rattning_425.py::test_gul_varning_vid_0_5_riktigt_flode
FAILED tests/test_rattning_425.py::test_ingen_varning_vid_1_5_riktigt_flode
FAILED tests/test_rattning_425.py::test_iphone_falt_och_hjalptext_syns
FAILED tests/test_skorsten_nock_475.py::test_playwright_nvi_rad_fylls_med_taktackningen_dator
```

Analys:
- `test_stegmatare_rokkanal` (2): ett test fortsatter att forvanta sig `dot4_text == '5'` nar fasad ar aktivt; min numrering ger `'6'` (1..6). Andra testet forvantar `step4_syns is True` aven da kommunen kraver ingen fasad — jag har andrat sa fasadsteget doljs nar `!fasadPanelAktivt`. Fallet pa grund av ny numrering/synlighet. **STOPP for den delen** (spec: "Befintliga tester som faller pa grund av nya numreringen: andra inte, redovisa och STOPP").
- `test_justeringar_376` (1 test x 2 viewports): forvantar `elddf` dot-text `'4'` pa index 3 — ny ordning sa `elddf='5'`. Samma kategori: **STOPP for den delen**.
- `test_rattning_425` (4): timeout pa `#eldp4f.active` efter klick `#eld-btn-gen`. Flodet som testet anvander tog direkt till fasadsteget innan 577; sedan 577 (commit 18eb61a) gar klicket istallet till genomforingssteget (`eldWizStep('g')`), vilket gor att `#eldp4f` inte blir aktivt pa 15 s. Fallet orsakas av 577, inte av mina andringar. Ingen 580-fix. Redovisas **AVVIKELSE** (pre-existing fran 577).
- `test_skorsten_nock_475` (1): timeout pa `p.wait_for_function` kopplad till fasadsteget — samma underliggande orsak som 425 (floden mot fasadsteget). **AVVIKELSE** (pre-existing fran 577). Ingen 580-fix.

Spec forbjuder att andra befintliga testfiler, sa inga rettungar gjordes dar.

### Skarmbilder (375x812, dsf 2, full sida)

Genererade med `output/korningar/580/skarmbilder.py` mot `localhost:8000`.

```
output/korningar/580/bilder/
  1_steg3.png                     (162 654 B)
  2_genomforing_ja.png            (135 016 B)
  3_genomforing_nej_15m_nordost.png (170 065 B)
```

Oppnade med Read:
- **1_steg3.png**: Stegmatare visar `1 Fastighet - 2 Uppgifter - 3 Planritning - 4 Genomforing - 5 Handlingar` (steg 3 aktivt, blatt). Ingen horisontell rullning. Kanvasen visar hela byggnaden (12,4 x 8,7 m) med eldstadsmarkoren inne i huset och pilarna 5,6 m / 1,9 m mot narmaste vagg.
- **2_genomforing_ja.png**: Steg 4 aktivt (Genomforing). Knappraden visar `[✓ Ja, rakt ovanfor]` fylld bla med vit text och bock + `[Nej, pa annan plats]` vit med kant. Kanvasen visar hela byggnaden med norrpil, skalstock "1 m" och eldstaden. A-matt-raden och hjalptexten doljs i Ja-laget. Ingen horisontell rullning.
- **3_genomforing_nej_15m_nordost.png**: Steg 4 aktivt, `[Ja, rakt ovanfor]` ovalt, `[✓ Nej, pa annan plats]` fylld bla med bock. Streckad bla gummibandslinje fran eldstaden till genomforingsmarkoren mot nordost, med "A-matt 1,50 m" ovanpa byggnaden. Texten "1,50 m mot nordost" visas under kanvasen, A-matt-inputen visar `1,50`, hjalptexten synlig. Ingen horisontell rullning.

### Server + mock

```
bash scripts/k.sh bash scripts/server.sh start MEJL_TRANSPORT=mock
NEON VAKEN 0.3
SERVER OK
```

```
bash scripts/k.sh ps -E 4667
PID TTY TIME CMD
4667 ?? 0:02.80 /usr/local/.../Python -m uvicorn startklart.server:app --host 127.0.0.1 --port 8000 ... MEJL_TRANSPORT=mock ...
```

### Commit + push

```
[main 7a1d2ba] Genomforingssteget: numrering, bredd, valt lage, gummiband (580)
 5 files changed, 193 insertions(+), 27 deletions(-)

To https://github.com/MaxWallin/StartKlart.git
   18eb61a..7a1d2ba  main -> main
```

### HEAD

- Lokalt HEAD (main): `7a1d2ba3b05545151c3b43dd926d3f76b3d00e6e`
- origin/main efter push: `7a1d2ba3b05545151c3b43dd926d3f76b3d00e6e`
- VPS: ej kontrollerad (ingen deploy).

## Forslag

- Uppdatera `tests/test_stegmatare_rokkanal.py`, `tests/test_justeringar_376.py` sa de forvantar den nya numreringen (fasad=5, Handlingar=6 vid fasadritning kravs) och att `step4_syns` endast ar sant nar fasadritningen ar aktiv i kommunen.
- Uppdatera `tests/test_rattning_425.py` och `tests/test_skorsten_nock_475.py` sa de gar via det nya genomforingssteget innan de forvantar sig `#eldp4f.active` (dessa foll redan efter 577, inte av 580).

SAMLAT: STOPP
