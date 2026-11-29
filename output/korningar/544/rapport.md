# Avslutsrapport session 544

Spec: `output/spec/544_skorstenshojd.md` (4264 B).

## AGM — orsak

Status: OK.

Reproducerade fallet via `rita_fasadritning` lokalt. Indata: sadeltak bredd 8,70 m, vagg 2,70, lutning 27, nock 4,92, py 3,58, befintlig uppmatt 1,0 m, skorstenbredd 0,25 m (ger samma topp 5,65 m, over_nock 0,73 m, over_tak 1,06 m och cc 0,77 m som skarmbilden).

```
screen case uppfyllt= False marg= -0.005 over_nock= 0.73 over_tak= 1.0
```

Tabell for alla stallen som raknar eller visar hojd / beslut (fil:rad — formel — matpunkt — avrundning — jamforelse — varde i fallet):

- `startklart/rules/nvi3000.py:72` krav(fall 1): `mynning = max(tb+1,0, nk+0,4)`, matpunkt = takbel som input, round 3 → `min_mynning_m = 5,655`.
- `startklart/generators/fasadritning.py:141` `_berakna_nvi_info`: `takbel = _takbelaggning_hojd(default sb=0,50)`, uppstroms kant med fotavtryck 0,50 → raw 4,6546, round 2 → `nvi_takbel_m = 4,65`.
- `startklart/generators/fasadritning.py:1604` befintlig+matt: `_topp_m = nvi_takbel_m + befintlig_hojd = 4,65 + 1,0 = 5,65`.
- `startklart/generators/fasadritning.py:1606` `d['skorsten_over_nock_m'] = round(_topp_m - nock_ref, 2) = round(5,65-4,92, 2) = 0,73`.
- `startklart/generators/fasadritning.py:1265` `_rita_vy_langsida`: `takbel = _takbelaggning_hojd(sb=0,25 via _sb)`, uppstroms kant med chimney-bredd 0,25 → 4,59; ritningens text 'Skorsten over taktackning' = 5,65 - 4,59 = **1,06**.
- `startklart/generators/fasadritning.py:1402` `_rita_vy_gavel`: samma → ritas 1,06.
- `startklart/generators/fasadritning.py:1741` meta `_tb = _takbelaggning_hojd(default sb=0,50) = 4,65`; `meta['skorsten_over_takbelaggning_m'] = round(nock+over-_tb, 2) = round(4,92+0,73-4,65, 2) = 1,0`.
- `startklart/generators/fasadritning.py:1821` `_marginal = round((nvi_nock_ref+over) - min_mynning_m, 3) = round(4,92+0,73-5,655, 3) = -0,005`; `meta['uppfyllt'] = (_marginal >= 0)` → **False**.
- `startklart/generators/fasadritning.py:1495` `_bygg_anmarkningar_grupper`: `_uppfyllt_pre = (_marg_pre >= 0)` → False → raden `'Uppfyller inte kravet i NVI 3000.'`.
- `startklart/generators/fasadritning.py:1542` `_bygg_anmarkningar_rader`: samma → False.
- `static/js/eldstad.js:2561` varningstext laser `_eldFasadNvi.uppfyllt` fran meta → **gul varningsruta** 'Skorstenen uppfyller inte branschstandard'.

**Rotorsak**: ren avrundning. `over` avrundas till 2 decimaler (0,73) medan `min_mynning` till 3 decimaler (5,655). Jamforelsen blir -0,005 fast skillnaden ar exakt noll fore avrundning (raw: 4,6546 + 1,0 - 5,6546 = 0).

**Sekundar observation (regeltolkning, ej handlagd)**: ritningen (`_rita_vy_*` sb=0,25) och NVI-kravet (`_berakna_nvi_info` default sb=0,50) anvander olika matpunkter for uppstroms kant. Spec AGN: "Om orsaken ar en regeltolkning (vilken matpunkt NVI 3000 avser) … STOPP efter AGM". Primar orsak ar dock avrundning (rent fel), sa AGN fortsatter. Sekundar matpunkts-fraga redovisas under Forslag.

## AGN — rattning

Status: OK.

Andringar i `startklart/generators/fasadritning.py`:

- Ny konstant `_NVI_AVRUNDNING_MARGINAL_M = 0.005`.
- Rad 1495 (`_bygg_anmarkningar_grupper`): `_marg_pre >= 0` → `_marg_pre >= -_NVI_AVRUNDNING_MARGINAL_M`.
- Rad 1542 (`_bygg_anmarkningar_rader`): samma.
- Rad 1821 (`meta['uppfyllt']`): `_marginal >= 0` → `_marginal >= -_NVI_AVRUNDNING_MARGINAL_M`.

Varken `data/regler/` eller `docs/regler/` rord. Ingen andring i ritningens sb (regeltolkning — se Forslag).

Ny `tests/test_skorstenshojd_544.py` (6 fall):

```
tests/test_skorstenshojd_544.py::test_skarmbildens_fall_blir_uppfyllt PASSED
tests/test_skorstenshojd_544.py::test_skarmbildens_fall_marginal_inom_tolerans PASSED
tests/test_skorstenshojd_544.py::test_0_95_over_taktackning_ar_inte_uppfyllt PASSED
tests/test_skorstenshojd_544.py::test_0_35_over_nock_ar_inte_uppfyllt PASSED
tests/test_skorstenshojd_544.py::test_varning_text_pdf_och_ritning_har_samma_krav PASSED
tests/test_skorstenshojd_544.py::test_befintlig_uppmatt_1_0_stammer_overallt PASSED
======================== 6 passed, 5 warnings in 4.78s =========================
```

Reproduktion efter fixen:

```
screen case uppfyllt= True  marg= -0.005 over_nock= 0.73 over_tak= 1.0
0.95 case  uppfyllt= False marg= -0.055 over_nock= 0.68 over_tak= 0.95
0.35 nock  uppfyllt= False marg= -0.385 over_nock= 0.35 over_tak= 0.62 fall= 1
```

Globbad testkorning (lokal server KUNDFLODE=1): `tests/test_skorsten*.py tests/test_fasad*.py tests/test_nvi*.py tests/test_cacheversion*.py`:

```
================= 114 passed, 6 warnings in 190.64s (0:03:10) ==================
```

0 failed, inga nya skipped.

Breda regressionstester (15 filer: skorsten_bredd_529, nvi3000_407, fasad_nvi3000_408, fasad_takbelaggning_326, fasad_takbel_placering_330, fasadritning_z5, genomforing_410, not_layout_496b, not_under_nock_496, rattning_411, rattning_425, skorstenshojd_svg_453, befintlig_skorsten_424, fasad_steg2, cacheversion_519):

```
============ 159 passed, 16 skipped, 6 warnings in 67.44s (0:01:07) ============
```

Bild: `output/e2e_544/iphone_fasad.png` (Playwright Chrome, viewport 390x844, riktigt flode via `scripts/e2e_544_iphone_fasad.py`).

Skarmbildsbeskrivning: fasadsteget pa iPhone-storlek, stegmatare pa steg 4 (Fasad), rubriker Takform/Vagghojd/Taklutning/Skorstenens bredd/Skorstenens hojd. Sadeltak vald. Vagghojd 2,7 m (justerat). Taklutning 27° (beraknat). Skorstenens bredd 0,25 m (standardmatt). Skorstenens hojd over taket vid skorstenen 1,0 m. Avstand cc skorsten-nock 0,78 m. Forhandsvisning av fasadritning blad 1 + 2 (A3-layout med namnruta, langsida och gavel). Gron markering nederst: 'Skorstenen star dar du placerade eldstaden - Vardagsrum, bottenvaning'. **Ingen gul varningsruta** (tidigare 'Skorstenen uppfyller inte branschstandard'). Diagnostik: `_eldFasadNvi.uppfyllt = true`, `eld-befintlig-varning` dold (`display: none`).

Commit + push: ja. `3b92aa1` (kod) + `605b354` (docs) pa main, pushat till origin.

STATUS.md: Session 544 overst (19941 bytes), session 536c arkiverad till `docs/status_arkiv.md`. `tests/test_docs_storlek.py`:

```
tests/test_docs_storlek.py::test_claude_md_hogst_30000_bytes PASSED
tests/test_docs_storlek.py::test_status_md_hogst_20000_bytes PASSED
tests/test_docs_storlek.py::test_alla_referensfiler_finns PASSED
tests/test_docs_storlek.py::test_status_md_har_minst_tre_session_rubriker PASSED
tests/test_docs_storlek.py::test_senast_uppdaterad_session_har_egen_rubrik PASSED
============================== 5 passed in 0.14s ===============================
```

## AGO — avslut

Status: OK.

- `spegla_docs.py`: `Speglat 37 filer till /Users/max/StartKlart/output/docs`.
- Servern stoppad (`bash scripts/server.sh stop`).
- `granska.py --session 544 --bas 6a8d0c034c0b288c3f7b1d1ba9b8da387631d628`: `SKREV /Users/max/StartKlart/output/granskning/544.md`.

Granska-rapporten listar 4 "fallna kommandon" som alla ar fornyade/forsta tester under utredningen: (1) initial pytest-glob som trafflade fel filnamn `test_cacheversion_443.py` i stallet for `_519.py`, (2) forsta test_docs_storlek-koring innan STATUS.md trimmats under 20000 B, (3) `ls -la` som k.sh blockade i fel ordning, (4) `git add output/docs/` blockad av `.gitignore`. Inga av dessa ar fallna tester pa koden; alla ar proces-glitch som ratades direkt.

Skriv ordet: granska.

## Forslag

Harmonisera matpunkt for `_takbelaggning_hojd` sa att ritning + NVI anvander samma uppstroms kant. Idag:

- Ritningen (`_rita_vy_langsida/_gavel` rad 1265/1402) anvander `skorsten_bredd_m=_sb` (= chimney-bredden, default 0,25 m) → tak vid 4,59 → text 'Skorsten over taktackning 1,06 m'.
- NVI-kravet (`_berakna_nvi_info` rad 141) + meta `_tb` (rad 1741) anvander default (fotavtryck 0,50 m) → tak vid 4,65 → NVI minst 1,0 och meta over_tak 1,0.

**Alternativ A**: byt `_berakna_nvi_info` + meta `_tb` till `skorsten_bredd_m=_skorsten_bredd_resolved_m(d)` (chimney-bredd 0,25). Da matchar NVI ritningen. **Bryter** `tests/test_fasad_nvi3000_408.py::test_rita_nvi_lahall_mitt` eftersom sy=2,5 ger `skorsten_over_takbelaggning_m = 1,3` i stallet for 1,2 (lagre takbel ger brantare krav genom hojd_tb = _avrunda_uppat_01(1,26) = 1,3).

**Alternativ B**: byt `_rita_vy_langsida/_gavel` att inte skicka `skorsten_bredd_m=_sb` → ritningens text matchar NVI (1,00). Visuellt: dashed hjalplinjen for takbeläggning hamnar da 0,10 m ovanfor chimney-botten (den borjar i chimney shaft-vaggen i stallet for pa takytan).

Val av matpunkt (chimney-bredd 0,25 eller fotavtryck 0,50) ar en regeltolkning av NVI 3000 "uppstroms kant". Max avgor vilken sb som ska galla overallt.

## HEAD

- HEAD lokalt: `605b3543d4a84533ea89e7904792aceedd0c0f49`
- origin/main: `605b3543d4a84533ea89e7904792aceedd0c0f49`
- VPS: ej kontrollerad (ingen deploy, spec forbjuder serverkontakt).
