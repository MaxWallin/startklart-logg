# Avslutsrapport — Session 501f

## ZY — rättning och test: OK

Spec 3619 B verifierad:

```
    3619 /Users/max/StartKlart/output/spec/501f_fasadritning_standardskala_omkorning.md
```

HEAD vid start (501d) = origin/main:

```
87db29226e3a50b5be3bc3b22d93c2a0a48c70ea
```

Git status vid start: de 501e-ändringar som gjordes före API-avbrottet låg kvar i arbetskatalogen (`startklart/generators/fasadritning.py` + `tests/test_fasadritning_tva_blad_501.py`). Granskade mot spec:n:

- Punkt 1 (standardskala): `_PLANSKISS_LADDER=((5.0,200),(4.0,250),(10/3,300),(2.5,400))` + `_planskiss_label_for_skala` mappar varje ladder-värde till exakt etikett (`1:252`/`1:254` ersätts av exakt `1:250`); när ingen ladder-skala ryms väljs den minsta.
- Punkt 2 (B-pil 3 mm från eldstad): `_rita_ab_pilar` shiftar linjen vinkelrätt mot pilens riktning när `|d_perp| < 3+0,8 mm`, tecken bort från ledarens textsida eller från markeringscentrum.
- Punkt 3 (åäö i namnrutan): utredning — koden är redan rätt. `_bet_utan_kommun('Täby', 'LAH\u00c4LL 12:9')` → `'Lahäll 12:9'`; PDF-extraktion ger `'Lahäll 12:9'` och `'Täby kommun'`. 501d-PDF:en som visade `Lahall` kom från äldre indata. Kodfix krävs inte; test bevisar.

Sex fall renderade till `output/korningar/501f/` (140 dpi):

```
1_lahall_sadeltak skala_blad_1= 50 skala_blad_2= 50
2_pulpettak_12x8 skala_blad_1= 50 skala_blad_2= 50
3_valmat_15x10 skala_blad_1= 100 skala_blad_2= 50
4_platt_15x10 skala_blad_1= 100 skala_blad_2= 50
5_utanpaliggande_gavel skala_blad_1= 50 skala_blad_2= 50
6_stor_20x9 skala_blad_1= 100 skala_blad_2= 50
```

Bildbeskrivning (öppnade och granskade):

- `1_lahall_sadeltak_blad1.png`: namnrutan visar `Fastighet: Lahäll 12:9`, `Kommun: Täby kommun` (å/ä/ö korrekt). Nyckelplan nere till höger med polygonkontur och A-pil.
- `1_lahall_sadeltak_blad2.png`: Planskiss **1:200** (standardskala, exakt), B-pil fri från eldstadsmarkering (B-pilen sitter nedtill, eldstad uppe till höger).
- `2_pulpettak_12x8_blad2.png`: Planskiss **1:200**.
- `3_valmat_15x10_blad2.png`: Planskiss **1:250**, B-pil till höger om eldstadsmarkeringen med luft.
- `4_platt_15x10_blad2.png`: Planskiss **1:200**.
- `5_utanpaliggande_gavel_blad2.png`: Planskiss **1:200**. B-pilen på rätt sida av eldstadsmarkering (`Eldstad / skorsten`-texten flippad till vänster ovanför markeringen, B nedanför på samma höjd).
- `6_stor_20x9_blad2.png`: Planskiss **1:250**.

Alla planskiss-texter är exakt `1:200` eller `1:250` — standardskalor.

Nya testfall i `tests/test_fasadritning_tva_blad_501.py` (25 totalt, +3 nya från 501d:s 22):

- `test_501w_planskiss_standardskala_text_och_matt`: text `1:200/250/300/400` + för rektangulära polygoner stämmer den längsta ritade konturlinjen inom 1 % med `langsta_sida_m*1000/skala_int`.
- `test_501x_pilarnas_linjer_har_3mm_till_eldstadsmarkering`: hittar ~1,6×1,6 mm eldstad-re, för varje A/B-bokstav hittar långa mattbredds-linjen nära bokstaven, kräver punkt-linje-avstånd ≥ 3,0+0,8 mm.
- `test_501y_namnruta_aao_oforandrad_bada_blad`: `'LAHÄLL 12:9'`+`'Täby'` → `'Lahäll 12:9'`+`'Täby'` i båda bladens PDF-text.

Körning av testfilen + 9 övriga + `test_regelgaranti_434` + `test_skorsten_sida_484` + `test_not_under_nock_496` + `test_frontend_kontrakt` + `test_docs_storlek`:

```
tests/test_fasadritning_tva_blad_501.py .........................        [ 15%]
tests/test_fasadritning_y4.py ......................                     [ 28%]
tests/test_fasadritning_z5.py ...........                                [ 34%]
tests/test_fasadritning_aa.py ..................                         [ 45%]
tests/test_skala_ritningar_409.py ..........                             [ 51%]
tests/test_fasadlayout_449.py ...                                        [ 52%]
tests/test_rattning_411.py ......................                        [ 65%]
tests/test_not_layout_496b.py ........                                   [ 70%]
tests/test_cc_samma_ui_pdf_496.py ..                                     [ 71%]
tests/test_steg4_rader_414.py sssss........                              [ 79%]
tests/test_regelgaranti_434.py ..........                                [ 85%]
tests/test_skorsten_sida_484.py .....s                                   [ 88%]
tests/test_not_under_nock_496.py .....                                   [ 91%]
tests/test_frontend_kontrakt.py .........                                [ 97%]
tests/test_docs_storlek.py .....                                         [100%]
============ 163 passed, 6 skipped, 6 warnings in 103.17s (0:01:43) ============
```

Kundflödesfiler med `KUNDFLODE=1` (12 fasad-filer enligt 501c-listan):

```
============ 139 passed, 6 skipped, 6 warnings in 98.64s (0:01:38) =============
```

Jämförelse (punkt 4 i spec):

- 501c (18 testfall i `test_fasadritning_tva_blad_501.py`): 156 passed + 6 skipped.
- 501d (22 testfall, +4 nya enligt spec): rapporterade 138 passed + 6 skipped **utan per-fil-breakdown** — oförklarlig minskning på 18; inget i 501d-koden tar bort 18 tester, så 138-raden måste avse en annan testsvit än 501c:s fulla 15-fils-lista (sannolikt en delmängd eller bortfall av `test_fasadritning_y4.py`/`test_regelgaranti_434.py` i den pytest-raden; 501d:s rapport saknar själv förklaring).
- 501f (25 testfall, +3 nya mot 501d): 163 passed + 6 skipped. Differens mot 501c = +7 nya tester (4 från 501d, 3 från 501f) — allt övrigt oförändrat.

0 failed, inga nya skipped. Nyckelord: standardskala.

## ZZ — avslut: OK

- STATUS.md: session 501f överst, `Senast uppdaterad: 2026-11-12 (session 501f)`, 501b (äldsta av tre) flyttad till `docs/status_arkiv.md` (överst, under header). Storlek:

```
   17952 /Users/max/StartKlart/STATUS.md
```

- `test_docs_storlek`:

```
tests/test_docs_storlek.py .....                                         [100%]
============================== 5 passed in 0.12s ===============================
```

- Commits + push main:

```
488af25 docs: uppdatera CLAUDE.md och STATUS.md
ec52569 501f: planskiss i standardskala och B-pil fri fran eldstad
87db292 501d: planskiss inom ramen och fria nivåtexter
```

```
To https://github.com/MaxWallin/StartKlart.git
   87db292..488af25  main -> main
```

- `scripts/spegla_docs.py`:

```
Speglat 37 filer till /Users/max/StartKlart/output/docs
```

- Servern var redan stoppad:

```
stoppad
```

- `scripts/granska.py --session 501f --bas 87db29226e3a50b5be3bc3b22d93c2a0a48c70ea`:

```
SKREV /Users/max/StartKlart/output/granskning/501f.md
```

Nyckelord: granska.

## Förslag

Inget särskilt. Punkt 1-3 implementerade utan att röra ritningens innehåll eller texter utöver planskissens skaltext. Deploy väntar till 503 enligt Max "Deploya allt grönt" efter granskning.

## HEAD

- Lokalt: `488af25acca8b8945b8a2383ca11f1eda3f09172`
- origin/main: `488af25acca8b8945b8a2383ca11f1eda3f09172`
- VPS: ej kontrollerad
