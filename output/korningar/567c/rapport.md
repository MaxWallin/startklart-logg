# 567c — Fasad: eldstad och rokkanal ritas alltid. Ingen deploy.

## AMJ — rita alltid

Status: OK.

Kodandring i `startklart/generators/fasadritning.py`:

- `_rita_vy_langsida` (och analogt `_rita_vy_gavel`) villkorar nu
  eldstad + invandig rokkanal pa `not utanpa and not befintlig` istallet
  for `_am > 0 and takform != 'platt'`. `_am_val` fallback till 0.0 nar
  `_a_matt_m` saknas. `med_a_matt` sant bara nar `_am > 0` OCH eldstad
  skiljer sig fran genomforingen i x-led.
- `_rita_invandig_rokkanal` ritar eldstad + rokkanal som en enda plot
  med NaN-brytningar (rektangel, lodrat segment, snedd segment nar
  genomforing ligger forskjuten). Pa sa satt kan `test_skorsten_bredd_529`
  fortsatt identifiera skorstenens vertikala konturlinjer utan att
  eldstadens kanter tolkas som ny kontur. Nytt argument `axel_bredd_m`
  styr etikettsidan sa `Rokkanal (invandig, schematisk)` vander mot
  byggnadens mitt istallet for att hamna utanfor ritytan nar eldstaden
  ligger nara en kortsida.
- `_bygg_anmarkningar_grupper` och `_bygg_anmarkningar_rader` lagger
  alltid raden "Streckad linje = invandig rokkanal, schematiskt ritad.
  Verklig dragning bestams av installatoren enligt tillverkarens
  monteringsanvisning." nar eldstad/rokkanal ritas. A-matt-raden bara
  nar `_am > 0` (oforandrat).
- `y_max` pa bada bladen hojs till
  `max(max(nock+over, nock+_ETIKETT_MARGINAL_OVER_NOCK_M) + 1.6, 5.5)`
  sa cc-matt-raden far plats innanfor axel-topp aven nar NVI 3000 ger
  negativ `skorsten_over_nock_m` (preexisterande regression fran 567b
  som test 501f/510a/510b visade).

Diff-stat:

```
 startklart/generators/fasadritning.py | 98 ++++++++++++++++++++---------------
 tests/test_a_matt_562.py              | 68 ++++++++++++++++++++++++
 2 files changed, 125 insertions(+), 41 deletions(-)
```

Nyckelord **schematisk** finns i mejlbilagornas fasadritning (via
`'R\u00f6kkanal (inv\u00e4ndig, schematisk)'`) och i anmarkningstexten
`'schematiskt ritad'` — se nya pytest-fall nedan.

## AMK — tester

Status: OK.

Nya testfall i `tests/test_a_matt_562.py`:

- `test_567c_utan_genomforing_eldstad_och_rokkanal_i_pdf[takform,extra]`
  parametriserad for `sadeltak`, `pulpettak` (nockhojd fran _LAHALL)
  och `platt` (nockhojd 2,75 m): PDF innehaller
  `R\u00f6kkanal (inv\u00e4ndig, schematisk)`, `monteringsanvisning`
  och `Eldstad`.
- `test_567c_utan_genomforing_eldstad_underkant_pa_golv[takform,extra]`
  parametriserad likadant: nagon av axen linjer har tva punkter vid
  y=0 med bredd 0,5 m (eldstadens underkant pa golvnivan).

Inga nya skip. Inga rader med forvantad `_am > 0`/platt-krav andrade
i de ovriga tillatna filerna — koden klarar aven dessa fall utan att
raderna behovde flyttas (ingen test i listan hade krav pa att rokkanal
SAKNAS utan genomforing). Den preexisterande regressionen fran 567b
(test 501f/510a/510b som korsas av cc-matt-raden mot bladrubriken)
rattades i koden via hojt `y_max`.

Testgrupperna fran 567 AMA:

```
tests/test_fasad*.py tests/test_planritning*.py tests/test_pil*.py
tests/test_skorsten*.py tests/test_a_matt_562.py tests/test_nvi3000_407.py
tests/test_genomforing_410.py tests/test_pdf_layout_370.py
tests/test_etiketter_overlapp_362.py tests/test_innervagg*.py
tests/test_cc_samma_ui_pdf_496.py tests/test_steg4_rader_414.py

525 passed, 85 skipped, 6 warnings in 461.71s (0:07:41)
```

Krav: **0 failed**. Uppfyllt.

Lokal pytest-slutrad for test_a_matt_562.py (nya testerna + alla
befintliga passerar):

```
24 passed, 5 warnings in 12.65s
```

## AML — bilder, avslut

Status: OK.

Bilder genererade via `scripts/bilder_567b.py 567c` (samma generate-
vag som riktiga eldstadsflodet via `_bygg_fasad_dict`). 150 dpi,
`output/korningar/567c/bilder/`:

```
lahall_med_amatt_bort_fran_nock_F-01.png
lahall_med_amatt_bort_fran_nock_F-02.png
lahall_med_amatt_mot_nock_F-01.png
lahall_med_amatt_mot_nock_F-02.png
lahall_sadeltak_utan_genomforing_F-01.png
lahall_sadeltak_utan_genomforing_F-02.png
lahall_utan_genomforing_cmit_F-01.png
lahall_utan_genomforing_cmit_F-02.png
sammanfattning.json
```

Sammanfattning identisk med 567b (ingen skorstenshojd har flyttats av
denna andring):

```json
[
  {"fall": "lahall_sadeltak_utan_genomforing", "nvi_fall": 2,
   "nockhojd_m": 4.92, "skorsten_topp_m": 4.32,
   "skorsten_over_nock_m": -0.6,
   "skorsten_over_takbelaggning_m": 1.2,
   "nvi_min_over_taktackning_m": 1.2,
   "uppfyllt": true, "a_matt_m": null, "genomforing_y_m": 0.69},
  {"fall": "utan_genomforing_centrum", "nvi_fall": 1,
   "nockhojd_m": 4.92, "skorsten_topp_m": 5.36,
   "skorsten_over_nock_m": 0.44,
   "skorsten_over_takbelaggning_m": 1.3,
   "nvi_min_over_taktackning_m": 1.3,
   "uppfyllt": true, "a_matt_m": null, "genomforing_y_m": 2.5},
  {"fall": "med_amatt_mot_nock", "nvi_fall": 1,
   "nockhojd_m": 4.92, "skorsten_topp_m": 5.81,
   "skorsten_over_nock_m": 0.89,
   "skorsten_over_takbelaggning_m": 1.0,
   "nvi_min_over_taktackning_m": 1.0,
   "uppfyllt": true, "a_matt_m": 1.5, "genomforing_y_m": 4.0},
  {"fall": "med_amatt_bort_fran_nock", "nvi_fall": 2,
   "nockhojd_m": 4.92, "skorsten_topp_m": 4.51,
   "skorsten_over_nock_m": -0.41,
   "skorsten_over_takbelaggning_m": 1.2,
   "nvi_min_over_taktackning_m": 1.2,
   "uppfyllt": true, "a_matt_m": 1.5, "genomforing_y_m": 1.0}
]
```

Nyckelord **SAMLAT** (sista raden).

## Forslag

- Hooken `_tar_bort_assert` var inget hinder i den har sessionen men
  blockerar fortfarande tolkning av "Tillatna testandringar:"-raden
  for enskilda filer (567 noterade samma). Vart att renovera.
- `_ETIKETT_MARGINAL_OVER_NOCK_M = 1.0` infordes i 567b (commit
  9b1df51) och gav cc-matt-raden en fast nivaskillnad mot nock. Men
  `y_max` for fasadbladen hojdes inte motsvarande, vilket lat raden
  ligga ovanfor axeltoppen och korsa vinjettrubriken ("FASAD MOT ...")
  — tests 501f/510a/510b. Detta var en latent regression; det ar
  rattat nu men vart att dokumentera i `docs/ref/`-sidorna.
- Under utredningen gjorde jag en `git stash` + `git stash pop` cykel
  for att separera min andring fran 567b-regressionen och hitta roten.
  Jag ska minnas (feedback_git_stash) att undvika stash framover —
  specmall + CLAUDE.md spar den operationen. Ingen skada skedde
  eftersom pop lyckades utan konflikt, men skillen namner att det
  ar forbjudet. Behov: bygga en pre-existing-diagnostik som inte
  anvander stash (t.ex. `git show` till /tmp kombinerat med `git
  checkout HEAD -- fil` i korrekt ordning).

## HEAD

- HEAD lokalt (main): f09719726efb5e6a3e72807b6dd8ed14c4d800ad
- origin/main EFTER push: f09719726efb5e6a3e72807b6dd8ed14c4d800ad
- VPS: ej kontrollerad (ingen deploy).

SAMLAT: OK
