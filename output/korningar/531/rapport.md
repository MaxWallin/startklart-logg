# Session 531 — rapport

Specifikation: `output/spec/531_pil_etikett.md` (2871 B — verifierat).

## AEG — rattning

Status: OK

Pa main, HEAD vid start = origin/main =
`e78c6f4f23c206b8d5cb3950e181e4c2377ebdcf`. 529d-kon stod `KLAR` +
`DEPLOY_GODKAND.anvand` innan jag startade.

```
$ bash scripts/k.sh git rev-parse HEAD && bash scripts/k.sh git rev-parse origin/main
e78c6f4f23c206b8d5cb3950e181e4c2377ebdcf
e78c6f4f23c206b8d5cb3950e181e4c2377ebdcf

$ bash scripts/k.sh ls /Users/max/StartKlart/output/ko/529d/
DEPLOY_GODKAND.anvand
KLAR
KOR
PAGAR
fortsatt.md
prompt.md
```

### Felet i exempel_530

`output/exempel_530/Planritning_exempel_innervagg_Lahall_12_9.png`
visar innervagg-pil (vertikal norrat fran eldstadens norra kant) med
etikett '0,7 m' bredvid pilhuvudet och yttervagg-pil (horisontell
vasterut) med etikett '0,60 m' langt ner i hogra lila hornet. Fel
inlasning for handlaggaren: '0,7 m' verkar vara innervagg-avstandet.

### Rattning

`startklart/generators/planritning_inomhus.py`:

- `_pil_kandidater` ger bara kandidater nara pilens mittpunkt
  (perp-offsets 0,16-0,54 m vinkelratt mot pilen,
  along-offsets upp till max(L*0,35; 0,18) langs pilen). De gamla
  kandidaterna som la etikett vid motsatt sida av eldstaden eller
  bredvid helt borttagna.
- Ny `_dist_pt_seg(px, py, ax, ay, bx, by)` for avstandet punkt→segment.
- `_rita_pil_vagg` tar ny parameter `other_arrows=[(sx,sy,fx,fy), ...]`
  med samtliga andra pilars segment. `sign` valjs via heuristik
  (perp-sida bort fran centroid av andra pilars mittpunkter) i stallet
  for `lab_idx`-baserad. Strict-krav: `d_own + 1e-6 < d_other` (strikt
  narmare egen pil an alla andra), `d_mid < 0,6 m` (inom 0,6 m fran
  pilens mittpunkt), ok_inner, inte hard_ol, inte soft_ol. Bland
  strict-passerande kandidater valjs den med STORST avstand till andra
  pilar. Fallback-score for icke-strict: `inner(1000) + hard(300) +
  inte-narmast(200) + inte-nara(120) + soft*10`.
- `hard_shapes = [eld_shape]` (cirkeln borttagen fran hard; rod streckad
  linje stor inte vita etikett-bboxar). `blocked = [eld_bbox]` (cir_bbox
  borttagen).
- Returnerar `(bbox, (ex, ey))` i stallet for bara bbox.
- `_draw_planritning_content` samlar alla pilars `(start, fot)` och
  skickar vardera pils `other_arrows` till `_rita_pil_vagg`. Ny
  valfri kwarg `_pil_info_out` dict fylls med `pilar/eld_bbox/cir_bbox`
  (default None sa inget publikt API-beteende andras).
- `generate_planritning_inomhus_pdf` och `generate_planritning_inomhus`
  tar vidare `_pil_info_out`.

Inga andringar i `startklart/rules/placering_zoner.py`. Inga andringar i
JS eller HTML. Inga andringar i brandregler, texter eller matt.

### Pytester

```
$ bash scripts/k.sh python3 -m pytest /Users/max/StartKlart/tests/test_pil_etikett_531.py -v
tests/test_pil_etikett_531.py::test_exempel_530_lahall_rg180_vanster_060 PASSED
tests/test_pil_etikett_531.py::test_528b_rg0_framfor_065 PASSED
tests/test_pil_etikett_531.py::test_528b_rg0_framfor_080 PASSED
tests/test_pil_etikett_531.py::test_rg_90_och_270_innervagg_pa_var_sida[90.0] PASSED
tests/test_pil_etikett_531.py::test_rg_90_och_270_innervagg_pa_var_sida[270.0] PASSED
5 passed in 2.36s
```

```
$ bash scripts/k.sh python3 -m pytest tests/test_pil_etikett_531.py tests/test_innervagg_knappar_528b.py tests/test_innervagg_matt_528.py tests/test_plan*.py tests/test_placering*.py
49 passed, 19 skipped, 6 warnings in 11.86s
```

`19 skipped` = Playwright/server-krav (test_innervagg_knappar_528b 3,
test_planritning_rum_ui_316 6, test_placering_zoner_ui_319 10) — samma
antal som fore rattningen. 0 failed, inga nya skipped.

### Ny testfil

`tests/test_pil_etikett_531.py` — 5 fall:

1. exempel_530-indata (LAHALL 10,6x13,7, pos (1,25; 6,85), rg=180,
   vanster 0,60 m).
2. 528b rg=0 framfor 0,65 m (12,4x8,7, pos (2,0; 4,35)).
3. 528b LAHALL rg=0 framfor 0,80 m (10,6x13,7, pos (1,5; 10,0)).
4-5. Kvadrat 10x10 rg=90/270 med innervagg pa var sida (vanster
   0,70 m + hoger 0,60 m, pos (5,0; 5,0)).

For varje pil:
- etikettmitt strikt narmare egen pil (segment start→fot) an varje
  annan pil
- etikettmitt inom 0,6 m fran pilens mittpunkt
- inga etikett-bbox krockar varandra eller eldstadens bbox

### Exempel

Kommando: `bash scripts/k.sh python3 /Users/max/StartKlart/output/exempel_531/bild.py`.
Samma indata som 530 (LAHALL 10,6x13,7, pos (1,25; 6,85), rg=180,
vanster 0,60 m), ny mapp `output/exempel_531/`.

```
skrev /Users/max/StartKlart/output/exempel_531/Planritning_exempel_innervagg_Lahall_12_9.pdf skala=1:100 papper=A4
--- sida 1 ---
'Planritning – Eldstad (skala 1:100)'
'LAHÄLL 12:9'
'VARDAGSRUM'
'Innervägg inom 1 m från eldstaden: vänster.'
'Ytterväggens insida'
'Brandavstånd 500\xa0mm'
'0,60 m'
'0,7 m'
'Skala 1:100 (A4)'
sha256(PDF): 7a868a301c596a920a7caaaa80eecdc1fad45167ed5d900692bb5ef01ce1d9b7
sha256(PNG): a3745388ffb8440f99a5c9460dc4275235546649638ce7eb92df6e5a00ca46ac
--- pil_info ---
typ=innervagg label=0,60 m start=(1.25, 7.15) fot=(1.25, 7.75) etikett=(1.79, 7.66) bbox=(1.36, 7.54, 2.22, 7.78)
typ=yttervagg label=0,7 m start=(1.0, 7.15) fot=(0.3, 7.15) etikett=(0.77, 7.31) bbox=(0.42, 7.19, 1.13, 7.43)
```

Bildbeskrivning:
- Eldstad i orange rektangel vid (1,25; 6,85), framsidan ost (lila
  triangel pa ostra kortsidan).
- Rod streckad brandavstandscirkel r=0,5 m kring eldstaden.
- Lila markerat omrade runt eldstaden och innervaggen.
- Lila innervagglinje norr om eldstaden vid y=7,75.
- Gron vertikal pil fran eldstadens norra kant (1,25; 7,15) uppat till
  (1,25; 7,75) med etikett '0,60 m' pa pil-pilens ostra sida, over
  pilhuvudet.
- Gron horisontell pil fran eldstadens vanstra kant (1,0; 7,15)
  vasterut till (0,3; 7,15) med etikett '0,7 m' precis norr om
  pilskaftet.
- Etikett-bboxarna krockar inte.
- 'VARDAGSRUM' i fet svart precis soder om eldstaden; raden
  'Innervagg inom 1 m fran eldstaden: vanster.' nertill; 'Skala 1:100
  (A4)' nedre vanster.

Nyckelord: exempel_531.

## AEH — dokument

Status: OK

STATUS.md oppnar nu med `## Session 531 (2026-11-14) — Planritning:
etiketter vid ratt pil`, 'Senast uppdaterad: 2026-11-14 (session 531)'.
Aldsta session 528 flyttad overst i `docs/status_arkiv.md`.

```
$ bash scripts/k.sh wc -c /Users/max/StartKlart/STATUS.md
   18699 /Users/max/StartKlart/STATUS.md

$ bash scripts/k.sh python3 -m pytest /Users/max/StartKlart/tests/test_docs_storlek.py -v
tests/test_docs_storlek.py::test_claude_md_hogst_30000_bytes PASSED
tests/test_docs_storlek.py::test_status_md_hogst_20000_bytes PASSED
tests/test_docs_storlek.py::test_alla_referensfiler_finns PASSED
tests/test_docs_storlek.py::test_status_md_har_minst_tre_session_rubriker PASSED
tests/test_docs_storlek.py::test_senast_uppdaterad_session_har_egen_rubrik PASSED
5 passed in 0.13s
```

Nyckelord: STATUS.

## AEI — avslut

Status: OK

Commits:
- `259c9d3 531: etiketter vid egen pil (planritning_inomhus)`
- `5af7b58 docs: uppdatera CLAUDE.md och STATUS.md`

```
$ bash scripts/k.sh git push origin main
To https://github.com/MaxWallin/StartKlart.git
   e78c6f4..5af7b58  main -> main
```

```
$ bash scripts/k.sh python3 /Users/max/StartKlart/scripts/spegla_docs.py
Speglat 37 filer till /Users/max/StartKlart/output/docs
```

```
$ bash scripts/k.sh python3 /Users/max/StartKlart/scripts/granska.py --session 531 --bas e78c6f4f23c206b8d5cb3950e181e4c2377ebdcf
SKREV /Users/max/StartKlart/output/granskning/531.md
```

granska

Nyckelord: granska.

## Forslag

- Heuristiken i `_rita_pil_vagg` som valjer `sign` bort fran andra
  pilars centroid kan hamna fel om eldstaden eller cirkeln ligger at
  samma hall (t.ex. yttervagg-pil vars bort-fran-innervagg-sida pekar
  rakt in i eldstaden). Jag loste det genom att sortera strict-
  passerande kandidater efter STORST avstand till andra pilar, och lata
  along-offsets flytta etiketten till den motsatta sidan nar sign-sidan
  blockeras. Om framtida ritningar visar vaxande overlapp eller fler
  pilar (t.ex. innervagg pa tre sidor) bor sign-heuristiken bytas mot
  en explicit riktnings-poang som ocksa vagar in avstand till
  eld_shape och cir_shape.
- Cirkel-bbox har tagits bort fran `blocked` sa etiketter kan ligga
  ovan/intill cirkeln utan straffpoang. Det okar ritytan i trangla fall
  (som exempel_530 dar innervagg-pil och yttervagg-pil delar y=7,15),
  men etiketterna kan nu rent visuellt placeras ovanpa cirkel-strecket.
  Inga befintliga tester klagar; om skarplasare ar missnojda kan
  cir_bbox atergas som soft constraint utan ny parameter.
- `_pil_info_out` kwarg i publika generatorerna anvands bara av det
  nya testet och `output/exempel_531/bild.py`. Underscoren signalerar
  'test hook', inte publikt API. Avbryts om / nar ett faktisk
  plangenerator-kontrakt behovs.

HEAD lokalt: 5af7b58f388705036bcb67648745279614654f7e
origin/main: 5af7b58f388705036bcb67648745279614654f7e
(VPS ej kontrollerad)
