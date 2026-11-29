# Rapport session 505b

Spec: `output/spec/505b_skorsten_utanfor_gavel.md` (2920 B, verifierad).
HEAD vid start lokalt = origin/main = `6a346b2f1c641dfdd9dcb0f7de463564bbd689a6`.

## AAJ (rattning och test) — Status: OK

Nyckelord: utanpaliggande.

### Rattning i `startklart/generators/fasadritning.py` `_rita_vy_langsida`

Diff:

```
     if utanpa:
         if nearest == 'gav_a':
-            sx_vy = 0.0
+            sx_vy = -_SKORSTEN_BREDD_M / 2.0
         elif nearest == 'gav_b':
-            sx_vy = langd
+            sx_vy = langd + _SKORSTEN_BREDD_M / 2.0
         else:
             sx_vy = px
         sk_bot = 0.0
```

Konsekvens: for utanpa + `nearest in {gav_a, gav_b}` hamnar skorstenens inre kant precis vid gavelns utsida (gav_b: x fran langd till langd+0,5; gav_a: fran -0,5 till 0). Skorstens-bbox delar bara en edge med husets vagg (shapely-intersection area = 0). Flipp-logiken `sx_vy = langd - sx_vy` oforandrad. Skorsten genom tak (invandig/befintlig med sk_bot > 0) oforandrad.

### Alla anvandare av `skorsten_x_m_i_langsida_vy` och `skorsten_bbox`

grep-utfall:

```
startklart/routes/eldstad.py:1454            'skorsten_x_m_i_langsida_vy': meta.get('skorsten_x_m_i_langsida_vy'),
startklart/generators/fasadritning.py:1208    skorsten_bbox = (_sk_xl, sk_bot, _sk_xr, sk_topp)
startklart/generators/fasadritning.py:1284    return sx_vy, sk_bot, (takbel if rita_tb else None), skorsten_bbox
startklart/generators/fasadritning.py:1701            'skorsten_x_m_i_langsida_vy': (round(sx_vy_m, 2) ...
startklart/generators/fasadritning.py:1782    sx_vy_m, _, takbel_hj, _skorsten_bbox = _rita_vy_langsida(
startklart/generators/fasadritning.py:1788                  obstacles=[_skorsten_bbox] if _skorsten_bbox else None,
tests/test_fasadritning_vy138.py:101            meta['skorsten_x_m_i_langsida_vy'])
tests/test_fasadritning_vy138.py:116            sk, v_lang, meta['skorsten_x_m_i_langsida_vy'])
scripts/e2e_166.py:166        sx = meta.get('skorsten_x_m_i_langsida_vy')
tests/test_fasadritning_tva_blad_501.py:1255        sx_vy = meta['skorsten_x_m_i_langsida_vy']
```

- `routes/eldstad.py`: exponerar i `/api/eldstad/fasad_forhandsvisning`-svaret, nytt varde speglar den nya positionen.
- `_bygg_blad_1` (line 1782) fangar `_skorsten_bbox` och skickar till `_rita_nivaer(obstacles=...)` — 505:s krockberakning flyttar niv\u00e5trianglarna + hoger-mattkedja utanfor den nya skorstenpositionen.
- `test_fasadritning_vy138.py` `_horn_pa_korrekt_sida` jamfor `sxv > max_x/2` vs `sxv < max_x/2`; 0,25 m shift \u00e4ndrar inte sidan.
- `scripts/e2e_166.py` loggar vardet, ingen regel.
- `test_fasadritning_tva_blad_501.py` test_505 uppdaterad nedan.

### `tests/test_fasadritning_tva_blad_501.py` (tillatna testandringar)

Nya raderna i test_505_nivatriangel_minst_3mm_fran_skorsten (ersatter hardkodat 0,25):

```
        hb = _SKORSTEN_BREDD_M / 2.0
        sk_xl_mm = x1_mm + (sx_vy - _hb) * mm_per_m
        sk_xr_mm = x1_mm + (sx_vy + _hb) * mm_per_m
```

Ny fixture `_utanpa_a_d()` (polygon 12x8, px=0,05, py=4,0 ger `_utanpa_nearest=gav_a`).

Nytt test `test_505b_utanpaliggande_skorsten_utanfor_gavel`: for fall 5 (gav_b) + gav_a-variant: (1) `d['_utanpa_nearest']` matchar forvantat; (2) sx_vy ur meta, verifierar `sk_lo >= langd` eller `sk_hi <= 0` (utanfor gaveln); (3) extraherar kontur-linjer (width 0,5 mm = 1,417 pt) ur PDF:en; vertikala linjer finns vid skorstenens inre kant (gavelns x) och yttre kant (gavel \u00b1 0,5 m), horisontell topplinje mellan dem; (4) shapely-intersection (tolerans 0) mellan `box(0,0,langd,1000)` och `box(sk_lo,0,sk_hi,1000)` har area=0.

### Rendering av sex 505-fall + gavel A-variant (`output/korningar/505b/`, 140 dpi)

`render.py`-utdata (sx_vy och nearest per fall):

```
1_lahall_sadeltak skala_blad_1= 50 skala_blad_2= 50 sx_vy= 0.71 nearest= None
2_pulpettak_12x8 skala_blad_1= 50 skala_blad_2= 50 sx_vy= 6.0 nearest= None
3_valmat_15x10 skala_blad_1= 100 skala_blad_2= 50 sx_vy= 7.5 nearest= None
4_platt_15x10 skala_blad_1= 100 skala_blad_2= 50 sx_vy= 7.5 nearest= None
5_utanpaliggande_gavel skala_blad_1= 50 skala_blad_2= 50 sx_vy= 12.25 nearest= gav_b
6_stor_20x9 skala_blad_1= 100 skala_blad_2= 50 sx_vy= 10.0 nearest= None
7_utanpaliggande_gavel_a skala_blad_1= 50 skala_blad_2= 50 sx_vy= -0.25 nearest= gav_a
```

Beskrivning av bilderna (blad 1 = langsida, blad 2 = gavel + planskiss):

- **1_lahall_sadeltak_blad1.png**: FASAD MOT \u00d6STER (A), 1:50. Invandig skorsten vid nock, mattkedja hoger, nyckelplan nere hoger. Oforandrad fran 505.
- **2_pulpettak_12x8_blad1.png**: FASAD MOT S\u00d6DER (A), 1:50. Invandig skorsten vid mitten, pulpettak. Oforandrad.
- **3_valmat_15x10_blad1.png**: 1:100, valmat med takbelaggningsmatt + Skorsten over nock. Oforandrad.
- **4_platt_15x10_blad1.png**: 1:100, platt tak. Oforandrad.
- **5_utanpaliggande_gavel_blad1.png**: 1:50. Skorsten nu ritad vid x=12,0..12,5 (utanfor gavel B); husets takfot/nock stracker sig fritt till gavelns utsida utan att ga in i skorstenen; niv\u00e5trianglar +4,74 / +2,70 / \u00b10,00 och hoger-mattkedja (Skorstenens topp / Skorsten over nock) flyttade hoger om den nya skorstenpositionen.
- **6_stor_20x9_blad1.png**: 1:100, sadeltak 20x9. Oforandrad.
- **7_utanpaliggande_gavel_a_blad1.png (NY)**: 1:50. Skorsten vid x=-0,5..0 (utanfor vanster gavel A); husets kontur fri; niv\u00e5trianglar ligger i default-lage hoger om huset (ingen krock p\u00e5 vanster sida).
- **Blad 2 (samtliga)**: oforandrade. Fall 5 och 7 blad 2: gavelvyn visar skorsten vid nocken (orord per spec); planskissen till hoger visar 'Eldstad / skorsten'-markeringen utanfor husets vagg som forut.
- **1_lahall_sadeltak_forhandsvisning.png**: oforandrad (invandig).

### Testkorningar

```
pytest tests/test_fasadritning_tva_blad_501.py -x -q
27 passed, 5 warnings in 46.86s
```

```
pytest tests/test_fasadritning_skorsten_langsida.py tests/test_fasadritning_vy138.py \
       tests/test_skorsten_sida_484.py tests/test_not_under_nock_496.py -q
21 passed, 2 skipped, 5 warnings in 14.85s
```

```
pytest tests/test_regelgaranti_434.py tests/test_frontend_kontrakt.py tests/test_docs_storlek.py -q
24 passed in 2.49s
```

Jamforelse mot 505:
- test_fasadritning_tva_blad_501: 505 hade 26 tester; 505b har 27 (26 + 1 nytt test_505b). Forvantat: 505 + 1 nytt. Faktiskt: 505 + 1 nytt.
- test_fasadritning_skorsten_langsida/vy138/skorsten_sida_484/not_under_nock_496: 21 passed, 2 skipped (samma som 505 — skipped kraver localhost:8000 + playwright).
- test_regelgaranti/frontend/docs: 24 passed (oforandrat).
- 0 failed, inga nya skipped jamfort med 505.

## AAK (avslut) — Status: OK

Nyckelord: granska.

### STATUS.md
`## Session 505b (2026-11-12) — Utanpaliggande skorsten utanfor gaveln` overst, `Senast uppdaterad: 2026-11-12 (session 505b)`. Session 505 flyttad till `docs/status_arkiv.md`.

```
wc -c STATUS.md
14306
pytest tests/test_docs_storlek.py -q
5 passed in 0.11s
```

### Commit + push

```
git commit -m "505b: utanpaliggande skorsten utanfor gaveln, inte pa gavellinjen"
[main 514b0ce] 4 files changed, 106 insertions(+), 13 deletions(-)
git push origin main
   6a346b2..514b0ce  main -> main
```

### spegla_docs.py

```
Speglat 37 filer till /Users/max/StartKlart/output/docs
```

### Servern

```
bash scripts/server.sh status
stoppad
```

### granska.py

`scripts/granska.py --session 505b --bas 6a346b2f1c641dfdd9dcb0f7de463564bbd689a6` kordes, skrev `/Users/max/StartKlart/output/granskning/505b.md`. Utdrag ur granskningen:

- Fallna kommandon: 2 (båda återhämtade — `python` saknas (använde `python3`), `git add -A` nekade `output/` via .gitignore (använde individuella paths)).
- Pytest-rader: 4 koringar, totalt 77 passed, 2 skipped.
- Produktionskommandon: inga.
- Sakerhet: inga.
- Nya och borttagna filer: inga.
- Inga ersattnings-traff, ingen hel svit kord.

## Forslag

Inget nytt forslag utover det som redan finns i STATUS.md "Kommande utveckling" och "Kanda rester". Buggrattningen for utanpaliggande skorsten vid gavel A/B ar isolerad till `_rita_vy_langsida` och kraver ingen folj-rattning i andra moduler.

## HEAD

- lokalt: `514b0ce586c880da569b0f01a213f17ee04e367a`
- origin/main: `514b0ce586c880da569b0f01a213f17ee04e367a`
- VPS: ej kontrollerad
