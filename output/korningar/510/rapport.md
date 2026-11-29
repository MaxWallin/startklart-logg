# Avslutsrapport — Session 510

## ABE — rattning och test: OK

Spec 2981 B verifierad:

```
    2981 /Users/max/StartKlart/output/spec/510_blad2_textkrockar.md
```

HEAD vid start lokalt = origin/main:

```
0faf51ded038d49da1e161083b9622a1e7a36dd0
```

### Reproducering av produktionsfallet (sida 2 av `output/e2e_prod_508b/3_Fasadritning_sida2.png`)

`output/korningar/510/render.py` renderar Lahall (`skorsten_over_nock_m=1.0`), sex 501-fall, en gavel-A-variant och **8_lahall_prod_508b** (`skorsten_over_nock_m=None` sa NVI berakar till under nock, identiskt med produktionen 508b).

```
1_lahall_sadeltak skala_blad_1= 50 skala_blad_2= 50
2_pulpettak_12x8 skala_blad_1= 50 skala_blad_2= 50
3_valmat_15x10 skala_blad_1= 100 skala_blad_2= 50
4_platt_15x10 skala_blad_1= 100 skala_blad_2= 50
5_utanpaliggande_gavel skala_blad_1= 50 skala_blad_2= 50
6_stor_20x9 skala_blad_1= 100 skala_blad_2= 50
7_utanpa_gavel_a skala_blad_1= 50 skala_blad_2= 50
8_lahall_prod_508b skala_blad_1= 50 skala_blad_2= 50
```

### Rattning i `startklart/generators/fasadritning.py`

1. `_bygg_blad_1` (langsida): `y_max = max(max(nock + over, nock) + 1.2, 5.5)` (var `nock + over + 1.2`). Nar `sk_topp = nock + over < nock` (fall 2 under nock) ger den tidigare formeln `y_max = sk_topp + 1.2 < nock + 1.2` sa cc-mattkedjan vid `y_level = max(sk_topp, nock) + 1.2 = nock + 1.2` ligger utanfor axes.
2. `_bygg_blad_2` (gavel): samma matar med offset 1.6 i stallet for 1.2 (`y_max = max(max(nock + over, nock) + 1.6, 5.5)`). Rubriken `FASAD MOT <vs> (B)` ligger `y_bot + axes_h + 8 mm` och far nu minst 8 mm figur-luft fran cc-textens ovankant.
3. Nytt helper `_matt_anmarkningar_hojd_mm(grupper, bredd_mm, titel)` summerar `titel 5 mm + 0.5 + sum(sub 4 mm + len(wrapped) * 3.5) + gap 1.8` — exakt samma radhojder som `_rita_anmarkningar_grupper` ritar.
4. `_bygg_blad_2` satter `anm_y_floor = namn_top + 3.0`, `anm_hojd = _matt_anmarkningar_hojd_mm(sk_grupper, plan_w - 4)`, `anm_y_top = max(namn_top + 50.0, anm_y_floor + anm_hojd + 2.0)`. For korta fall (inget Not 1) bevaras den gamla positionen `namn_top + 50`; for Lahall-prod (lang Not 1) vaxer blocket uppat sa hela Allmant syns.

### Lokal rendering + manuell granskning av bilderna

Alla blad 1/blad 2/forhandsvisning oppnade ur `output/korningar/510/`:

- `1_lahall_sadeltak_blad1.png` (sk_topp over nock, over=1.0): fasad mot oster (A), Skorsten over nock 1,00 m, Skorstenens topp 5,92 m, nyckelplan nere till hoger. Inga krockar.
- `1_lahall_sadeltak_blad2.png`: gavel + planskiss 1:200, rubriken `FASAD MOT SÖDER (B)` fri fran mattkedjor; ingen cc-mattlinje (ingen under-nock-situation).
- `2_pulpettak_12x8_blad2.png`: cc-matt `Avstand cc skorsten–hog takfot 4,00 m` ligger under rubriken med marginal; Not 1 saknas (fall 3 utan 'under nock'); Allmant fullt synligt.
- `3_valmat_15x10_blad2.png`: skorsten pa nocken (ingen cc, chimney_vy == nock_vy), rubriken ryms utan klippning.
- `4_platt_15x10_blad2.png`: ingen cc, inget Not 1, Allmant pa tre rader utan klippning.
- `5_utanpaliggande_gavel_blad2.png`: gavel med skorstenen pa B-sidan, ingen cc, inget Not 1 (utanpaliggande).
- `6_stor_20x9_blad2.png`: skorsten over nock, cc 4,50 m matt pa over-nock-sidan, rubriken fri.
- `7_utanpa_gavel_a_blad2.png`: skorsten pa A-sidan, speglat.
- `8_lahall_prod_508b_blad2.png` (produktionsfallet): rubriken `FASAD MOT SÖDER (B)` star hogst upp, cc-mattkedjan `Avstand cc skorsten–nock 3,66 m` far egen rad under. ANMARKNINGAR har Skorsten, Not 1 (`Skorstenen under nock 0,54 m. Tillatet enligt branschstandard (NVI 3000, fall 2): avstand skorsten–nock 3,66 m (minst 2,3 m) och taklutning 27° (over 25°) ger krav minst 1,2 m over taktackningen.`), och Allmant med `taklutning angivna av sokanden.` som sista rad — inget klipps.
- `8_lahall_prod_508b_blad1.png`: langsida ost (A) med Not 1 i hogra kolumnen, nivaer +4,92 / +2,70 / ±0,00 fria fran skorsten, nyckelplan.

### Nya testfall i `tests/test_fasadritning_tva_blad_501.py` (tillatna testandringar)

- `_lahall_prod_d()` + `_rendera_alla_fall_510()` adderar Lahall-prod (`skorsten_over_nock_m=None`, NVI berakar) till 501-listan utan att rora `_rendera_alla_fall`.
- `test_510a_inga_textrader_overlappar_bada_blad`: shapely-box per textrad krympt 0,5 pt per sida; ingen tva har `intersection.area > 0`. Krympningen utesluter triviell ascender/descender-overlap mellan grannrader i samma `fig.text(..., 'rad1\\nrad2\\n...')`.
- `test_510b_inga_textrader_korsas_av_mattlinjer_bada_blad`: iterate alla segment ur `page.get_drawings()['items']` 'l'; ingen linje korsar textradens krympta bbox (0,5 pt per sida). Krympningen tillater ledaren till `Eldstad / skorsten` att ankra vid textens kant utan false positive.
- `test_510c_anmarkningar_minst_3mm_ovan_namnruta_bada_blad`: hittar `ANMÄRKNINGAR`-titeln, begransar till `anm_bb.x0 - 5 mm .. anm_bb.x2 + 60 mm` (x-kolumn), tar lagsta `bbox.y1` som ligger `>= anm_bb.y0` och `< namn_top`; kraver luften till namn_top `>= 3,0 mm` pa bada blad.
- `test_510d_lang_not1_fall2_under_nock_alla_rader_syns`: kor `_lahall_prod_d()`, laser blad 2 som text, assertar `ANMARKNINGAR`, `Skorsten`, `Not 1`, `Allmänt`, `Skorstenen under nock`, `taklutning angivna av sökanden` finns.

### Pytest (standardserver, inget produktion, inget mejl)

Samma filuppsattning som 505 + `test_rattning_416` + `test_skorsten_sida_484` + `test_not_under_nock_496`:

```
171 passed, 8 skipped, 6 warnings in 133.07s (0:02:13)
```

Samma uppsattning med `KUNDFLODE=1`:

```
171 passed, 8 skipped, 6 warnings in 115.05s (0:01:55)
```

Ensam korning av `test_fasadritning_tva_blad_501.py`: `31 passed`. 0 failed, inga nya skipped. Fore 510 var antalet 27 (509); +4 nya testfall. 8 skipped matchar 505 (5 i `test_steg4_rader_414.py` + 1 i `test_skorsten_sida_484.py` + 2 Playwright-tester i `test_rattning_416.py` som kraver localhost:8000).

Nyckelord: textkrock.

## ABF — avslut: OK

- STATUS.md: Session 510 overst, `Senast uppdaterad: 2026-11-12 (session 510)`, session 509 flyttad till `docs/status_arkiv.md` (overst under header). Storlek:

```
   18524 STATUS.md
```

- `tests/test_docs_storlek.py`: `5 passed in 0.11s`.

- Commits + push main och granska.py: se nedan under ABF-commit.

Nyckelord: granska.

## Forslag

Inget nytt att forbattra utover specens omfattning. Testerna 510a/b ar generella och fangar aven framtida layoutregression i fasadritningen.

## HEAD

- HEAD lokalt vid start: `0faf51ded038d49da1e161083b9622a1e7a36dd0`
- HEAD lokalt vid avslut: se commit nedan (ABF).
- origin/main vid avslut: samma.
- VPS ej kontrollerad (ingen deploy).
