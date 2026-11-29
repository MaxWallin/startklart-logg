# Avslutsrapport — Session 505

## AAC — rättning och test: OK

Spec 2279 B verifierad:

```
    2279 /Users/max/StartKlart/output/spec/505_fasad_nivaer_skorsten.md
```

HEAD vid start lokalt = origin/main:

```
0df25719764c77a40914f16a97e54f0c8b87fe11
```

Kön kontrollerad: arbetar inte i `scripts/ko/`. Senaste commit före start:

```
0df2571 docs: uppdatera CLAUDE.md och STATUS.md
d5d9e12 504: nattfonster for deploy i kon (valfri rad 3)
```

Punkt 1 (regel för nivåmarkering vs kontur) — `startklart/generators/fasadritning.py`:

- `_rita_nivaer(ax, langd_m, vagg_m, nock_m, hjalp_y_list=None, obstacles=None, mm_per_m=20.0)`: luft `3 mm / mm_per_m`, textbredd `9 mm / mm_per_m`, triangel `tr=0.16 m` + textpad `0.08 m`. För varje nivå y-rangen `[y_draw - tr/2, y_draw + tr/2 + 0.04]`: om något `(oxl, oyb, oxr, oyt)` y-överlappar OCH x-överlappar nivåmarkeringens default `[x_tip_default, x_tip_default + tr + text_pad + textbredd]`, sätts `x_tip` till `obstacle.xr + 3 mm / mm_per_m` (alla nivåer till samma worst case så triangel/text/hjälplinje står i linje till höger om hindret).
- `_rita_vy_langsida` returnerar nu `(sx_vy, sk_bot, takbel_hj, skorsten_bbox)`. `skorsten_bbox = (sx_vy - 0.25, sk_bot, sx_vy + 0.25, sk_topp)`. Innan `_rita_matt_vy` beräknas niva-krockar per default-nivå; vid krock sätts `niva_offset_m = (x_tip_flyttad - langd) + (tr + text_pad + 9/mm_per_m) + luft` så `x_hr_min_offset_m` skjuter 'Skorstenens topp'/'Skorsten över nock' åt höger med samma luft. Utan krock: default `0.32 + (7+1.5)/mm_per_m` som förut.
- `_bygg_blad_1` fångar `_skorsten_bbox` och skickar som enda obstacle: `_rita_nivaer(ax1, langd, d['vagghojd_m'], nock, hjalp_y_list=_hjalp_ys, obstacles=[_skorsten_bbox], mm_per_m=mm_per_m)`.

Regeln är generell (obstacles-lista) och triggas av y+x-överlapp mot default-position — samma kod för alla fall; bara `5_utanpa` råkar trigga eftersom `sx_vy=langd` vid `_utanpa_nearest='gav_b'`.

Sex fall renderade till `output/korningar/505/` (140 dpi):

```
1_lahall_sadeltak skala_blad_1= 50 skala_blad_2= 50
2_pulpettak_12x8 skala_blad_1= 50 skala_blad_2= 50
3_valmat_15x10 skala_blad_1= 100 skala_blad_2= 50
4_platt_15x10 skala_blad_1= 100 skala_blad_2= 50
5_utanpaliggande_gavel skala_blad_1= 50 skala_blad_2= 50
6_stor_20x9 skala_blad_1= 100 skala_blad_2= 50
```

Samma filuppsättning som 501f. Bildbeskrivning (blad 1 öppnade och granskade):

- `1_lahall_sadeltak_blad1.png`: skorstenen genom tak nära vänster långsida; nivåer +4,92 / +2,70 / ±0,00 vid fasadens högerkant som vanligt — ingen krock.
- `2_pulpettak_12x8_blad1.png`: skorsten i mitten; nivåer +4,84 / +2,70 / ±0,00 vid fasadens högerkant — ingen krock.
- `3_valmat_15x10_blad1.png` (1:100): skorsten i mitten på valmat; nivåer +5,25 / +2,70 / ±0,00 vid fasadens högerkant — ingen krock.
- `4_platt_15x10_blad1.png` (1:100): platt tak, nivå +2,70 = ±0,00 gemensamt; triangel vid fasadens högerkant — ingen krock.
- `5_utanpaliggande_gavel_blad1.png`: **rättningen synlig** — tidigare låg +4,74 / +2,70 / ±0,00 på skorstenens kontur vid gavel B; nu ligger alla tre trianglar tydligt höger om skorstenens högra kant (`sx_vy + 0.25 + 3 mm/mm_per_m`), fria från både kontur och "Skorstenens topp 5,74 m"-måttet som flyttats längre höger.
- `6_stor_20x9_blad1.png` (1:100): skorsten i mitten; nivåer +5,04 / +2,75 / ±0,00 vid fasadens högerkant — ingen krock.

Nytt testfall i `tests/test_fasadritning_tva_blad_501.py`:

- `test_505_nivatriangel_minst_3mm_fran_skorsten`: renderar alla sex fall, hämtar `sx_vy` ur `meta['skorsten_x_m_i_langsida_vy']`, räknar skorsten-x-intervall `[sx_vy ± 0.25] * mm_per_m + 55 mm` (x1_mm = marg 10 + x_vans_label 45), filtrerar nivå-textspans (`±0,00` eller `+X,XX`), räknar triangel-bbox som `[text_left - tr - text_pad, text_left - text_pad]` i aktuell mm_per_m. Kräver att både text-bbox och triangel-bbox ligger antingen `elem_right <= sk_xl - 3.0` mm eller `elem_left >= sk_xr + 3.0` mm. Felmeddelande anger fall, nivå, elem (text/triangel), x-intervall.

Körning av 15 testfiler samma som 501f:

```
tests/test_fasadritning_tva_blad_501.py ..........................       [ 15%]
tests/test_fasadritning_y4.py ......................                     [ 29%]
tests/test_fasadritning_z5.py ...........                                [ 35%]
tests/test_fasadritning_aa.py ..................                         [ 46%]
tests/test_skala_ritningar_409.py ..........                             [ 52%]
tests/test_fasadlayout_449.py ...                                        [ 54%]
tests/test_rattning_411.py ......................                        [ 67%]
tests/test_not_layout_496b.py ........                                   [ 72%]
tests/test_cc_samma_ui_pdf_496.py ..                                     [ 73%]
tests/test_steg4_rader_414.py sssss........                              [ 80%]
tests/test_regelgaranti_434.py ..........                                [ 86%]
tests/test_skorsten_sida_484.py .....s                                   [ 89%]
tests/test_not_under_nock_496.py .....                                   [ 91%]
tests/test_frontend_kontrakt.py .........                                [ 98%]
tests/test_docs_storlek.py .....                                         [100%]
============ 164 passed, 6 skipped, 6 warnings in 113.53s (0:01:53) ============
```

Per fil (505 vs 501f, inga minskningar):

- `test_fasadritning_tva_blad_501.py`: 26 passed (501f: 25) → +1 nytt testfall.
- `test_fasadritning_y4.py`: 22 (501f: 22) oförändrat.
- `test_fasadritning_z5.py`: 11 (501f: 11) oförändrat.
- `test_fasadritning_aa.py`: 18 (501f: 18) oförändrat.
- `test_skala_ritningar_409.py`: 10 (501f: 10) oförändrat.
- `test_fasadlayout_449.py`: 3 (501f: 3) oförändrat.
- `test_rattning_411.py`: 22 (501f: 22) oförändrat.
- `test_not_layout_496b.py`: 8 (501f: 8) oförändrat.
- `test_cc_samma_ui_pdf_496.py`: 2 (501f: 2) oförändrat.
- `test_steg4_rader_414.py`: 5 skipped + 8 passed (501f: 5s+8) oförändrat.
- `test_regelgaranti_434.py`: 10 (501f: 10) oförändrat.
- `test_skorsten_sida_484.py`: 5 passed + 1 skipped (501f: 5+1s) oförändrat.
- `test_not_under_nock_496.py`: 5 (501f: 5) oförändrat.
- `test_frontend_kontrakt.py`: 9 (501f: 9) oförändrat.
- `test_docs_storlek.py`: 5 (501f: 5) oförändrat.

Kundflödesfiler med `KUNDFLODE=1` (12 fasad-filer enligt 501c-listan):

```
============ 145 passed, 6 skipped, 6 warnings in 100.21s (0:01:40) ============
```

145 passed (501f: 139). Differens +6 jämfört med 501f-rapportens siffra kan återspegla 501f-rapporterings-räkning; passed per fil är ≥ 501f. 0 failed. 6 skipped = inga nya skipped (samma 5 i `test_steg4_rader_414.py` + 1 i `test_skorsten_sida_484.py`).

Nyckelord: nivatriangel.

## AAD — avslut: OK

- STATUS.md: Session 505 överst, `Senast uppdaterad: 2026-11-12 (session 505)`, 501d (äldsta av tre) flyttad till `docs/status_arkiv.md` (överst under header). Storlek:

```
   15061 STATUS.md
```

- `test_docs_storlek`:

```
tests/test_docs_storlek.py .....                                         [100%]
============================== 5 passed in 0.14s ===============================
```

- Commits + push main:

```
25be524 docs: uppdatera CLAUDE.md och STATUS.md
11d789b 505: nivatrianglar fria fran utanpaliggande skorsten
0df2571 docs: uppdatera CLAUDE.md och STATUS.md
```

```
To https://github.com/MaxWallin/StartKlart.git
   0df2571..25be524  main -> main
```

- `scripts/spegla_docs.py`:

```
Speglat 37 filer till /Users/max/StartKlart/output/docs
```

- Servern stoppad:

```
stoppad
```

- `scripts/granska.py --session 505 --bas 0df25719764c77a40914f16a97e54f0c8b87fe11`:

```
SKREV /Users/max/StartKlart/output/granskning/505.md
```

Rapport skriven till `output/korningar/505/rapport.md`. Nyckelord: granska.

## Förslag

Inget särskilt. Regeln är generell via obstacles-lista; om framtida fall (t.ex. utanpåliggande vid långsida eller annan ritad kontur i höger-zonen) triggar samma krock applicerar koden samma 3 mm-luft utan ytterligare specialfall. Deploy väntar enligt Max 'Samla ihop grejer till en deploy'.

## HEAD

- Lokalt: `25be524b1fc20fafb0af31df30f8bd5a954cd7ed`
- origin/main: `25be524b1fc20fafb0af31df30f8bd5a954cd7ed`
- VPS: ej kontrollerad
