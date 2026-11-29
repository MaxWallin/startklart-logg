# Avslutsrapport session 501c — Sista layouträttning av fasadritningen

## ZU — rättning och test

Status: OK

Spec `output/spec/501c_fasadritning_sista_finish.md` (2983 B). HEAD vid start lokalt = origin/main = `65509f99c3c592fcc1182c1e70e644c4147e295a` (40 tecken).

Spec punkt 1–3 implementerade i `startklart/generators/fasadritning.py`:

1. **Nyckelplanen 5 mm luft till namnruta och ram** — nya `_nyckel_bbox(polygon, lang_normal, byggnad_bredd_m, skala)` och `_nyckel_skala_fit(...)` beräknar bbox för alla nyckelplanens element (polygon, nordpil, A-pil, rubriktext) vid given skala och väljer största skala (max `_NYCKELPLAN_MM_PER_M=2.5`, min 0,6 mm/m) som ryms i zonen. `_rita_nyckelplan` tar nu `skala`-parameter. `_bygg_blad_1` definierar zonen `nyckel_zone_x_min = anm_x`, `nyckel_zone_x_max = pap_w_mm - marg - 5.0`, `nyckel_zone_y_min = namn_top + 5.0`, `nyckel_zone_y_max = nyckel_zone_y_min + 55`; centrerar polygonen så att bbox-mitten (`(bl+br)/2`, `(bb+bt)/2`) ligger i zonmitten.
2. **Hjälplinjer vid lodrätta mått på båda blad** — `_matt_v(x, y0, y1, text, va_text, hjalp_len_m=0.4)` ritar `k--` 0,18 mm från dim ut mot vyn (`direction = 1.0 if x < 0 else -1.0`) vid båda ändpunkter. `_rita_vy_langsida` + `_rita_vy_gavel` skickar `med_hjalplinjer=True` till `_rita_matt_vy` alltid (var `False` för blad 2 gavel och valmat-långsidan via `(not rita_tb)`). `_rita_matt_vy` fick `ref_x0_m=sk_ref_x` för "Skorstenens topp" så botten­stubben vid y=0 också ritas.
3. **±0,00 fri från skraffering** — `_rita_nivaer` ritar ±0,00-triangeln vid `y_draw=0.30` (istället för y=0 där triangelns underkant låg i skrafferingen) och en kort lodrät dashed leader `k--` 0,18 mm från `y_ref=0` upp till `y_draw - tr/2` = 0,22 m så triangel och text är fria från skraffering med en synlig referens till marklinjen. +takfot/+nock oförändrade.

Sex fall + förhandsvisning renderade till `output/korningar/501c/` (150 dpi):

```
1_lahall_sadeltak skala_blad_1= 50 skala_blad_2= 50
2_pulpettak_12x8 skala_blad_1= 50 skala_blad_2= 50
3_valmat_15x10 skala_blad_1=100 skala_blad_2= 50
4_platt_15x10 skala_blad_1=100 skala_blad_2= 50
5_utanpaliggande_gavel skala_blad_1= 50 skala_blad_2= 50
6_stor_20x9 skala_blad_1=100 skala_blad_2= 50
```

Filer: `{1..6}_*_blad{1,2}.png`, `{1..6}_*.pdf`, `{1..6}_*_forhandsvisning.png`. Bilderna öppnade och granskade:

- **Blad 1 lahall (1_lahall_sadeltak_blad1.png)**: nyckelplanen i nedre höger ligger fri (5 mm luft) från namnrutan och höger ramen; Takfot- och Nock-dimensionerna till vänster har korta hjälplinjestubbar vid båda ändpunkter; Skorstenens topp- och Skorsten över nock-dimensionerna till höger har hjälplinjer vid ändpunkterna; ±0,00 är lyft över marklinjen med synlig vertikal dashed leader.
- **Blad 2 lahall (1_lahall_sadeltak_blad2.png)**: Skorsten över takbeläggning + Skorstenens topp + Skorsten över nock har hjälplinjer vid båda ändpunkter (sk_topp, takbel, nock); Takfot/Nock-stubbar till vänster.
- **Blad 2 utanpåliggande (5_utanpaliggande_gavel_blad2.png)**: Skorstenens topp och Skorsten över nock har hjälplinjer, chimney till höger.
- **Blad 1 stor 20x9 (6_stor_20x9_blad1.png)** i 1:100: nyckelplanen är fri från namnrutan och ramen; ±0,00 lyft.
- **Blad 2 valmat (3_valmat_15x10_blad2.png)**: Skorsten över takbeläggning + Skorstenens topp + Skorsten över nock har hjälplinjer som når chimneyn.

Testfilen `tests/test_fasadritning_tva_blad_501.py` skärpt med nya testfall:

- `test_501p_nyckelplan_5mm_luft_till_namnruta_och_ram` kör alla 6 fall, finder nyckelplan-bbox (alla drawing-items + text-spans i övre högra kolumnen ovan namnruta), kräver luft till namnrutan >= 5 mm - 0,5 mm tol och luft till ramen >= 5 mm - 0,5 mm tol.
- `test_501q_hjalplinjer_vid_alla_lodratta_mattlinjers_andar` kör alla 6 fall × 2 blad, filtrerar bort planskiss/nyckelplan-zonen (via identifierande text `Planskiss 1:200` / `Nyckelplan`), kräver att varje lodrät mattlinjes båda ändpunkter har en horisontell dashed matt-linje som slutar inom 1 mm.
- `test_501r_niva_zero_ej_i_markskraffering` kräver att ±0,00-textens underkant ligger strikt ovan baseline (den längsta horisontella kontur-linjen) med > 0,5 pt marginal.

Körning av testfilen + de nio tillåtna + `test_regelgaranti_434` + `test_skorsten_sida_484` + `test_not_under_nock_496` + `test_frontend_kontrakt` + `test_docs_storlek`:

```
tests/test_fasadritning_tva_blad_501.py ..................               [ 11%]
tests/test_fasadritning_y4.py ......................                     [ 26%]
tests/test_fasadritning_z5.py ...........                                [ 33%]
tests/test_fasadritning_aa.py ..................                         [ 45%]
tests/test_skala_ritningar_409.py ..........                             [ 51%]
tests/test_fasadlayout_449.py ...                                        [ 53%]
tests/test_rattning_411.py ......................                        [ 68%]
tests/test_not_layout_496b.py ........                                   [ 73%]
tests/test_cc_samma_ui_pdf_496.py ..                                     [ 74%]
tests/test_steg4_rader_414.py sssss........                              [ 83%]
tests/test_regelgaranti_434.py ..........                                [ 89%]
tests/test_skorsten_sida_484.py .....s                                   [ 93%]
tests/test_not_under_nock_496.py .....                                   [ 96%]
tests/test_frontend_kontrakt.py .........                                [100%]
tests/test_docs_storlek.py .....                                         [100%]
============ 156 passed, 6 skipped, 6 warnings in 75.35s (0:01:15) =============
```

Fasad-filerna med `KUNDFLODE=1`:

```
tests/test_fasadritning_tva_blad_501.py ..................
tests/test_fasadritning_y4.py ......................
tests/test_fasadritning_z5.py ...........
tests/test_fasadritning_aa.py ..................
tests/test_skala_ritningar_409.py ..........
tests/test_fasadlayout_449.py ...
tests/test_rattning_411.py ......................
tests/test_not_layout_496b.py ........
tests/test_cc_samma_ui_pdf_496.py ..
tests/test_steg4_rader_414.py sssss........
tests/test_skorsten_sida_484.py .....s
tests/test_not_under_nock_496.py .....
============ 132 passed, 6 skipped, 6 warnings in 73.42s (0:01:13) =============
```

0 failed, inga nya skipped. Nyckelord: hjalplinje.

## ZV — avslut

Status: OK

- STATUS.md: session 501c överst, `Senast uppdaterad: 2026-11-12 (session 501c)`, 17692 bytes (< 20000). Session 501 (äldsta av tre) flyttad till `docs/status_arkiv.md` (överst, under header).
- `test_docs_storlek`:

```
tests/test_docs_storlek.py .....                                         [100%]
============================== 5 passed in 0.14s ===============================
```

- Commits + push main (origin/main och HEAD lokalt matchar efter push):

```
4818d00 docs: uppdatera CLAUDE.md och STATUS.md
50f56c3 501c: nyckelplan, hjälplinjer och nivåer
65509f9 docs: uppdatera CLAUDE.md och STATUS.md
```

```
To https://github.com/MaxWallin/StartKlart.git
   65509f9..4818d00  main -> main
```

- `scripts/spegla_docs.py`:

```
Speglat 37 filer till /Users/max/StartKlart/output/docs
```

- Servern stoppad (var redan stoppad vid session):

```
stoppad
```

- `scripts/granska.py --session 501c --bas 65509f99c3c592fcc1182c1e70e644c4147e295a`:

```
SKREV /Users/max/StartKlart/output/granskning/501c.md
```

Nyckelord: granska.

## Förslag

Inget särskilt. Spec punkt 1–3 implementerade utan att röra ritningens innehåll eller texter. Deploy väntar till 503 enligt Max "Deploya allt grönt" efter granskning.

## HEAD

- HEAD lokalt: `4818d00640166b72f6f6638ef6ea9450996cfea7`
- origin/main: `4818d00640166b72f6f6638ef6ea9450996cfea7`
- VPS: ej kontrollerad
