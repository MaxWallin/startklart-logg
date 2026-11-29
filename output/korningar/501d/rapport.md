# Avslutsrapport — Session 501d

## ZW — rättning och test: OK

Spec 3356 B verifierad:

```
    3356 /Users/max/StartKlart/output/spec/501d_fasadritning_ram_och_nivatext.md
```

HEAD vid start:

```
4818d00640166b72f6f6638ef6ea9450996cfea7
```

Rättning i `startklart/generators/fasadritning.py`:

- Point 1 (planskiss inom ramen, 5 mm luft till ram, 3 mm till mattzon): nya hjälpfunktioner `_planskiss_total_bbox_mm` och `_planskiss_fit_skala` (ladder [5.0, 4.0, 3.33, 2.5] mm/m). `_rita_planskiss` tar nu `skala`-parameter och `Planskiss 1:X` använder `int(round(1000/skala))`. `_bygg_blad_2` räknar `plan_x_right = pap_w - marg - 5` och shiftar planskiss-centrum med `-(_tl+_tr)/2` så total-bbox centreras.
- Point 2 (niva ≥ 1,5 mm luft till mattlinje): `_rita_matt_vy` tar nytt `x_hr_min_offset_m`; `_rita_vy_langsida` skickar `0.32 + (7 + 1.5)/mm_per_m` m (0,82 m vid 1:50, 1,17 m vid 1:100).
- Point 3 (hjälplinje korsar ej nivåtriangel): `_rita_nivaer` tar nytt `hjalp_y_list`; nivåer vars y_draw ligger inom `tr/2+0.05` från en hjälp-y skjuts upp till `hjy + tr/2 + 0.20`. `_rita_vy_langsida` returnerar nu även `takbel`-värdet som används för valmat.
- Point 4 (eldstad-ledare flippar bort från B-pil): i `_rita_planskiss` beräknas `_sxrel`/`_syrel` relativt bbox-centrum; när > 0.4 flippas led_dx/led_dy och text_ha/text_va.

Sex fall renderade till `output/korningar/501d/` (140 dpi):

```
1_lahall_sadeltak: blad1 skala 1:50, blad2 skala 1:50
2_pulpettak_12x8: blad1 skala 1:50, blad2 skala 1:50
3_valmat_15x10: blad1 skala 1:100, blad2 skala 1:50
4_platt_15x10: blad1 skala 1:100, blad2 skala 1:50
5_utanpaliggande_gavel: blad1 skala 1:50, blad2 skala 1:50
6_stor_20x9: blad1 skala 1:100, blad2 skala 1:50
```

Bildbeskrivning (öppnade och granskade):

- `1_lahall_sadeltak_blad1.png`: långsida 12,4 m, nivåtrianglarna +4,92, +2,70 och ±0,00 har god luft till `Skorsten över nock 1,00 m`-mattlinjen; nyckelplan nere till höger med polygonkontur och A-pil.
- `1_lahall_sadeltak_blad2.png`: gavel 8,7 m, planskiss 1:200 i övre högra zonen med B-pil inom ramen, 'Eldstad / skorsten' vid skorstenens läge (vänster om skorstenen eftersom skorstenen ligger i övre högra kvadranten).
- `2_pulpettak_12x8_blad1.png`: långsida 12 m, pulpettak-form, nivåer +2,70 (vägg), ±0,00 med luft.
- `2_pulpettak_12x8_blad2.png`: gavel 8 m, pulpettak flippat, planskiss 1:200.
- `3_valmat_15x10_blad1.png`: långsida 15 m i 1:100, valmat-tak; +5,25-nivåtriangeln **lyft upp** så att den horisontella hjälplinjen vid takbeläggning (≈nock) inte korsar triangeln; nivåtexterna +5,25, +2,70, ±0,00 har ≥ 1,5 mm luft till `Skorstenens topp`-mattlinjen.
- `3_valmat_15x10_blad2.png`: gavel 10 m, planskiss 1:250 (auto-skalad); **B-pilen är nu inom ramen** med ~10 mm luft (tidigare utanför).
- `4_platt_15x10_blad1.png`: platt tak i 1:100, inget tak ovanpå väggarna; nivåerna +2,70 och ±0,00 har luft till `Skorsten över nock`-mattlinjen.
- `4_platt_15x10_blad2.png`: platt-gavel i 1:50, planskiss 1:250.
- `5_utanpaliggande_gavel_blad1.png`: långsida 12 m i 1:50, utanpåliggande skorsten vid höger gavel, markerad från mark upp.
- `5_utanpaliggande_gavel_blad2.png`: gavel 8 m, **'Eldstad / skorsten'-texten flippad till vänster** om skorstenen (eftersom sx_rel > 0.4) och **ligger inte längre på B-pilen**.
- `6_stor_20x9_blad1.png`: långsida 20 m i 1:100, centrerad vertikalt, nivåer +5,04, +2,75, ±0,00 med luft.
- `6_stor_20x9_blad2.png`: gavel 9 m, planskiss **1:250** (auto-skalad från 1:200 för att B-pilen ska rymmas), B-pilen inom ramen med luft till mattzonen.
- `_forhandsvisning.png`: båda bladen staplade i en PNG per fall (för steg 4).

Nya testfall i `tests/test_fasadritning_tva_blad_501.py` (22 tester totalt, +4 nya + 1 uppdaterad):

- `test_501s_alla_element_inom_ramen`: bbox för alla ritade element + textspans på båda blad i alla 6 fall ligger inom ram 10 mm ± 0,5 mm.
- `test_501t_planskiss_total_5mm_ram_3mm_mattzon`: planskissens total-bbox ≥ 5 mm från ramen och ≥ 3 mm från närmsta lodrätt mattlinje till vänster.
- `test_501u_niva_min_1_5mm_luft_till_mattlinje_och_ingen_hjalp_kors`: niva-text luft ≥ 1,5 mm till mattlinje + horisontell hjälplinje korsar ej niva-triangel.
- `test_501v_planskiss_pilar_overlappar_inte_eldstadsmarkering`: A/B-bokstäver bbox överlappar inte 'Eldstad / skorsten'-text.
- Uppdaterad: `_plan_nyckel_zon_pt` och `_planskiss_bbox` matchar `Planskiss 1:` i stället för `Planskiss 1:200` (skalan varierar nu).

Körning av 501-sviten + 9 övriga + `test_regelgaranti_434` + `test_skorsten_sida_484` + `test_not_under_nock_496` + `test_frontend_kontrakt` + `test_docs_storlek`:

```
================= 138 passed, 6 skipped, 6 warnings in 53.90s ==================
```

Kundflödesfiler med `KUNDFLODE=1`:

```
============ 126 passed, 5 skipped, 6 warnings in 79.45s (0:01:19) =============
```

0 failed, inga nya skipped. Nyckelord: ramen.

## ZX — avslut: OK

STATUS.md uppdaterad: 501d överst, 501c/501b kvar, 502 flyttad till `docs/status_arkiv.md`. 'Senast uppdaterad: 2026-11-12 (session 501d)'. Storlek:

```
   19075 /Users/max/StartKlart/STATUS.md
    8607 /Users/max/StartKlart/CLAUDE.md
```

`test_docs_storlek`:

```
collected 5 items
tests/test_docs_storlek.py .....                                         [100%]
============================== 5 passed in 0.11s ===============================
```

Commit + push:

```
[main 87db292] 501d: planskiss inom ramen och fria nivåtexter
 4 files changed, 430 insertions(+), 33 deletions(-)
To https://github.com/MaxWallin/StartKlart.git
   4818d00..87db292  main -> main
```

`spegla_docs.py`:

```
Speglat 37 filer till /Users/max/StartKlart/output/docs
```

Servern stoppad:

```
stoppad
```

`granska.py --session 501d --bas 4818d00640166b72f6f6638ef6ea9450996cfea7`:

```
SKREV /Users/max/StartKlart/output/granskning/501d.md
```

Nyckelord: granska.

## Förslag

- Planskissens skal-ladder slutar vid 1:400. För > 30 m-byggnader kan det behövas 1:500. Kan lägga till i ladder vid behov.
- Niva-text-bredden antas vara ~7 mm paper (konservativt). Om framtida textspec kräver större (t.ex. tresiffriga meter) kan buffer höjas.
- Bokstavs-bbox-testet (`test_501v`) tar texter där `txt in ('A','B')`. Om fasaden hamnar att få en anmärkningstext som börjar med 'A' som eget span (osannolikt med nuvarande formatering) kan testet behöva skärpas.

## HEAD

- Lokalt: `87db292c50adf94ee92840e5cf056e5ea653de14`
- origin/main: `87db292c50adf94ee92840e5cf056e5ea653de14`
- VPS: ej kontrollerad (ingen deploy i 501d)
