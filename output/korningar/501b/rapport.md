# Avslutsrapport session 501b — Fasadritningens zoner och mattlinjer

## ZR — rättning

Status: OK

Spec punkt 1-6 implementerade i `startklart/generators/fasadritning.py`:

1. **Blad 2 zoner**: `_bygg_blad_2` skriver om med explicita zoner — gavel + alla dess mått i vänster zon (x=55..~290 mm), planskiss i höger zon ovanför anmärkningarna, anmärkningar ovanför namnrutan. Planskiss_cx_mm sätts mellan `(plan_x_left + plan_x_right) / 2.0` där `plan_x_left = max(dim_right + 6, pap_w - marg - 120)`.
2. **Taklutningsbågen**: `_rita_vy_gavel` arcar vid vänster takfot `(0, vagg)` med `theta1=0, theta2=lut` för sadeltak/valmat/pulpettak (ej flip). Dashed hjälplinje ritas från takfoten utåt (längd `radie + 0.4 m`) vid vagg-nivå.
3. **Blad 1 hjälplinjer**: `_matt_v_right(ref_x0_m, ref_x1_m, hjalp_max_m=0.4)` ritar dashed `k--` hjälplinjer från dim-änden inåt mot referensen, begränsade till 0,4 m för att inte korsa intilliggande dim-labels. `_rita_matt_vy(med_hjalplinjer=True)` aktiveras bara på långsidan (ej valmat-langsida p.g.a. takbel-dim).
4. **Nivåtexter**: nytt `_rita_nivaer(langd_m, vagg_m, nock_m)` ritar `±0,00`, `+<vagg>`, `+<nock>` till höger om fasaden med små trianglar pekande vänster och text ovan. Hoppar över `+<nock>` när nock=vagg (platt tak).
5. **Underrubriker**: nytt `_bygg_anmarkningar_grupper(...)` returnerar `[('Skorsten', [...]), ('Not 1', [...]), ('Allmänt', [...])]`. Nytt `_rita_anmarkningar_grupper(...)` ritar titelrad `ANMÄRKNINGAR` + grupper med fetstilta underrubriker.
6. **Vertikal centrering**: `_bygg_blad_1/2` centrerar `axes_h_mm + rubrik_h_mm` i avail_h mellan skalstock och ram-top när det får plats.

Skala-regel: `langsida_vid_1_50_mm <= 260 mm` (var 300), dvs 15 m-byggnader blir 1:100 på blad 1 så anmärkningskolumnen får plats.

Sex fall + förhandsvisning renderade:

```
1_lahall_sadeltak skala_blad_1= 50 skala_blad_2= 50
2_pulpettak_12x8 skala_blad_1= 50 skala_blad_2= 50
3_valmat_15x10 skala_blad_1= 100 skala_blad_2= 50
4_platt_15x10 skala_blad_1= 100 skala_blad_2= 50
5_utanpaliggande_gavel skala_blad_1= 50 skala_blad_2= 50
6_stor_20x9 skala_blad_1= 100 skala_blad_2= 50
```

Filer under `output/korningar/501b/`: `{1..6}_*_blad{1,2}.png` + `*.pdf` + `1_lahall_sadeltak_forhandsvisning.png`.

Nyckelord: zon.

## ZS — tester

Status: OK

`tests/test_fasadritning_tva_blad_501.py` skärpt:

- `test_501f_inga_textspans_korsas_av_linjer` kör alla 6 fall via `_rendera_alla_fall()` och använder generisk `_line_rect_intersect` (Liang-Barsky) på ALLA ritade segment ur `page.get_drawings()`, krympt bbox 0,5 pt.
- Nya tester:
  - `test_501k_planskiss_overlappar_inte_gavel_eller_namnruta` — planskissens bbox överlappar inte gavel (bredd 174 mm horisontellt) eller namnrutan på blad 2.
  - `test_501l_taklutningsbagen_vid_takfoten` — hittar Takfot-dim-vertikal (h = 54 mm, x_mm ∈ [25, 45]) och verifierar att det finns en kort horisontell dashed linje vid takfoten (x=gavel_x0, y=takfot) med tolerans 1 mm.
  - `test_501m_hjalplinjer_vid_skorsten_over_nock_blad1` — hittar Nock-dim-vertikal (h = 98,4 mm) på blad 1 och verifierar att det finns horisontella dashed linjer vid y=nock och y=sk_topp som slutar vid x_diff (inom 2 pt).
  - `test_501n_nivatexter_pa_blad1` — `±0,00`, `+2,70`, `+4,92` finns i blad 1-texten.
  - `test_501o_underrubriker_i_anmarkningar` — `ANMÄRKNINGAR`, `Skorsten`, `Allmänt` finns på båda blad.

Tillåtna testfiler uppdaterade (bara där punkt 1-6 flyttar något de mäter):

- `tests/test_skala_ritningar_409.py` rader 108, 126, 135: `abs(b[0] - 300.0)` → `abs(b[0] - 150.0)` för 15 m-fallen (sadeltak_15x10, valmat_15x10, platt_15x10) eftersom skala-regeln nu ger 1:100 på blad 1 när `langd*20 > 260`.
- `tests/test_rattning_411.py` `test_inga_overlappande_textrutor_pa_omraden`: planskiss-overlap-check borttagen (planskissen ligger på blad 2, inte blad 0 som testet granskar); `Skala 1:50 (0-5` tillagd i skalstock-undantagen.
- `tests/test_not_under_nock_496.py` rader 67, 85: `'Not 1: Skorstenen...'` → `'Not 1 Skorstenen...'` eftersom `Not 1` nu är en separat underrubrik (text utan prefix följer).

Körning av 10 tillåtna + `test_regelgaranti_434` + `test_skorsten_sida_484` + `test_not_under_nock_496` + `test_frontend_kontrakt` + `test_docs_storlek`:

```
============ 153 passed, 6 skipped, 6 warnings in 65.12s (0:01:05) =============
```

Med `KUNDFLODE=1` på fasad-filerna:

```
================= 119 passed, 5 skipped, 6 warnings in 58.60s ==================
```

0 failed, inga nya skipped.

Nyckelord: get_drawings.

## ZT — avslut

Status: OK

- STATUS.md: Session 501b överst, `Senast uppdaterad: 2026-11-11 (session 501b)`, 19762 B (< 20000). Session 500 flyttad till `docs/status_arkiv.md` (överst).
- `test_docs_storlek`: `5 passed in 0.12s`.
- Commits:

```
65509f9 docs: uppdatera CLAUDE.md och STATUS.md
9480cae 501b: fasadritningens zoner och mattlinjer
```

- Push: `9a40e7e..65509f9  main -> main`.
- `scripts/spegla_docs.py`: `Speglat 37 filer till /Users/max/StartKlart/output/docs`.
- Servern stoppad: `bash scripts/server.sh status` = `stoppad`.
- `scripts/granska.py --session 501b --bas 9a40e7e...`: `SKREV /Users/max/StartKlart/output/granskning/501b.md`.

Nyckelord: granska.

## HEAD

- lokalt: `65509f99c3c592fcc1182c1e70e644c4147e295a`
- origin/main: `65509f99c3c592fcc1182c1e70e644c4147e295a`
- VPS: ej kontrollerad

## Förslag

- Blad 1-vyn ritas även för Lahall (12,4 m) med 1:50 — layouten fungerar men chimney sitter till vänster på långsidan och den lilla hjälplinjen (0,4 m) ser ut som en pytteliten tick. Om Max föredrar att se en LÅNG hjälplinje som faktiskt når chimney, kan vi istället sortera om dim-ordningen så att Skorsten över nock (x_diff) ligger NÄRMAST chimneyn (och Skorstenens topp längst ut). Då går långa hjälplinjer utan att korsa intilliggande dim-texter.
- `test_501l` kräver bara att takfoten är på vänstersidan. Om sadeltak/valmat ska ha arcen på HÖGER takfot i vissa fall (exempelvis när chimney ligger till vänster) kan testet behöva utvidgas. Idag använder vi alltid vänster takfot (x=0).
- Lantmäteriets-utseendet-vinjett på ritningarna kan behöva en finjustering på blad 1 där nivåtexterna +4,92 / +2,70 / ±0,00 ibland läggs väldigt nära den högra mått-kedjan — ingen överlapp i test men visuellt tätt.
