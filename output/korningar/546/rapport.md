# Avslutsrapport session 546

Spec: `output/spec/546_matpunkt.md` (2649 B). Pa main, ingen deploy. Max 2026-11-15 'a' (Alternativ A ur 544 Forslag).

## AGU — rattning

Status: STOPP.

Orsak: 3 befintliga tester utanfor tillatet set (`tests/test_fasad_nvi3000_408.py`, `tests/test_skorstenshojd_544.py`, `tests/test_matpunkt_546.py`) foll med rattningen. Per spec: "Faller ett annat befintligt test: STOPP och redovisa."

**Rattning (implementerad och sedan reverterad)**:

`startklart/generators/fasadritning.py`:
- `_berakna_nvi_info` (rad 142): `_takbelaggning_hojd(..., skorsten_bredd_m=_skorsten_bredd_resolved_m(d))`.
- Meta `_tb` (rad 1744): samma.
- Befintlig+uppmatt (rad 1607-1609): `_topp_m = float(nvi_takbel_m) + befintlig_hojd` anvande nu `nvi_takbel_m` beraknad med verklig bredd (via `_berakna_nvi_info`), sa toppen = taktackning vid verklig bredd + uppmatt — enligt spec punkt 2.
- `_SKORSTEN_FOTAVTRYCK_TAK_M = 0.50` (rad 25, default i `_takbelaggning_hojd` rad 316) blev dod kod (ingen kallare anvander default langre). Lamnad kvar i reverterat lage, foreslagen till borttagning i 547.

**Smoketest (skarmbildens fall, lokalt via `rita_fasadritning`)**:

```
nvi_fall= 1
skorsten_over_takbelaggning_m= 1.0
skorsten_over_nock_m= 0.67
skorsten_topp_m= 5.59
uppfyllt= True
marginal_m= -0.001
nvi_min_over_taktackning_m= 1.0
befintlig_hojd_over_tak_m= 1.0
```

Lahall mitt (sy=2,50) via lokal `rita_fasadritning` + route `/api/eldstad/fasad_forhandsvisning`:

```
mitt nvi_fall= 1
mitt skorsten_over_takbelaggning_m= 1.3
mitt nvi_min_over_taktackning_m= 1.3
mitt uppfyllt= True
mitt skorsten_over_nock_m= 0.44
route mitt nvi_min=1.3 skorsten_over_tak=1.3
```

Oforandrade kontrollfall:

```
nara_nock skorsten_over_takbelaggning_m= 1.0
takfot skorsten_over_takbelaggning_m= 1.2
```

**Nya `tests/test_matpunkt_546.py` (6 fall, reverterad)**:

```
tests/test_matpunkt_546.py ......                                        [100%]
======================== 6 passed, 5 warnings in 6.21s =========================
```

**Diff i `tests/test_fasad_nvi3000_408.py` (reverterad)**: 4 andringar enligt beslutet (ritningens + routens matpunkt):
- `test_rita_nvi_lahall_mitt` (sy=2,50): `skorsten_over_takbelaggning_m` 1.2 → 1.3.
- `test_rita_med_override_under_krav_varnar` (sy=2,50, over=0.3): `nvi_min_over_taktackning_m` 1.2 → 1.3.
- `test_route_mitt_ger_fall_1_hojd_1_2` (sy=2,50): expected 1.2 → 1.3; funktionsnamn → `test_route_mitt_ger_fall_1_hojd_1_3`.
- `test_route_override_under_krav_gor_inte_fel_men_uppfyllt_false` (sy=2,50, over=0.3): `nvi_min_over_taktackning_m` 1.2 → 1.3.

**Diff i `tests/test_skorstenshojd_544.py` (reverterad)**: 1 andring (skarmbildsfall), ny takbel 4,59 i stallet for 4,65:
- `test_skarmbildens_fall_blir_uppfyllt`: `skorsten_over_nock_m` 0.73 → 0.67; `skorsten_topp_m` 5.65 → 5.59.

**Planerad testsvit (test_skorsten*/test_fasad*/test_nvi*/test_befintlig*/test_not*/test_rattning*/test_genomforing*/test_matpunkt_546, lokal server KUNDFLODE=1)** med rattningen pa:

```
FAILED tests/test_not_under_nock_496.py::test_fall2_lahall_27grad_har_etikett_och_not1
FAILED tests/test_not_under_nock_496.py::test_fall3_lahall_20grad_har_etikett_och_not1
FAILED tests/test_not_under_nock_496.py::test_spans_inom_sidan_och_inga_overlap_fall2
============ 3 failed, 410 passed, 6 warnings in 916.63s (0:15:16) =============
```

Pytest-slutraden: `3 failed, 410 passed, 6 warnings in 916.63s`. Playwright-slutrad: ingen Playwright-koring i detta set.

Fel: `tests/test_not_under_nock_496.py` (session 496) laser `skorsten_over_nock_m` -0,54 / -0,24 och PDF-etikett "under nock 0,54 m (se not 1)" / "0,24" for Lahall-polygonen (sy=2,11). Med ny matpunkt blir vardena -0,60 / -0,28 (PDF-etikett "under nock 0,60 m" / "0,28"). Testet ligger utanfor "Tillatna testandringar" (bara `test_fasad_nvi3000_408`, `test_skorstenshojd_544`, `test_matpunkt_546` fick andras). Beslutet (Alternativ A) ger ratt visa resultat i ritning/ANMARKNINGAR/meta enligt spec, men kaskaderar till 496-testet.

**Atgard**: kod + 2 tester reverterade, `tests/test_matpunkt_546.py` raderad. WIP sparad till `output/korningar/546/wip_agu.patch` (90 rader) och `output/korningar/546/wip_test_matpunkt_546.py` (93 rader) sa 547 kan aterupprepa med utokade tillatna testandringar.

Forvantat (per spec): 0 failed, inga nya skipped, commit + push main med STATUS.md '## Session 546'. Faktiskt: 3 failed i `test_not_under_nock_496.py`, ingen kod-commit, STATUS.md uppdaterad och docs-commit pushad.

Nyckelord: verklig bredd.

## AGV — avslut

Status: OK.

```
Speglat 37 filer till /Users/max/StartKlart/output/docs
```

Server stoppad:

```
stoppad
```

`python3 scripts/granska.py --session 546 --bas 2c43388ad8c5a520750587f74740a6dabfd2b2b7`:

```
SKREV /Users/max/StartKlart/output/granskning/546.md
```

`output/granskning/546.md` listar 4 fallna kommandon, alla utredningsglitch:

- 2026-11-15T18:28:23Z exit=1 — `python3 -c ... fasad_forhandsvisning` (401 utan `PILOTSPARR=0`, satt i ny koring).
- 2026-11-15T18:29:34Z exit=2 — `grep -l ... /Users/max/StartKlart/tests/` (grep med directory-arg; bytt till Grep-tool).
- 2026-11-15T18:36:42Z exit=1 — `pytest tests/test_matpunkt_546.py -x` (foll pa fel strang 'taktackning' innan ritningens 'takbelaggning' ratades i testet).
- 2026-11-15T18:37:37Z exit=4 — `pytest ... tests/test_fasadritningar.py` (felstavad filsokvag, korrekt lista i omkorning).

Inga fallna tester pa koden efter atgard — testerna som foll efter matpunkts-rattningen redovisas i AGU.

Nyckelord: granska.

## Forslag

1. **Utoka tillatna testandringar i 547-spec** med `tests/test_not_under_nock_496.py`: forvantade `skorsten_over_nock_m` i `test_fall2_lahall_27grad_har_etikett_och_not1` (-0,54 → -0,60) och `test_fall3_lahall_20grad_har_etikett_och_not1` (-0,24 → -0,28); PDF-etiketterna i samma tester + `test_spans_inom_sidan_och_inga_overlap_fall2` ("under nock 0,54 m (se not 1)" → "0,60", "0,24" → "0,28"). Genomfor Alternativ A och kor om planerade sviten (ska ge `413 passed, 0 failed` i detta set). WIP ligger i `output/korningar/546/`.
2. **Ta bort dod kod** i `startklart/generators/fasadritning.py`: konstanten `_SKORSTEN_FOTAVTRYCK_TAK_M = 0.50` (rad 25) och default-fallet i `_takbelaggning_hojd` (rad 315-316) blir oanvanda efter Alternativ A. Alla fyra kallare (`_berakna_nvi_info`, `_rita_vy_langsida`, `_rita_vy_gavel`, meta `_tb`) anger `skorsten_bredd_m` explicit.
3. **Tydligare specformulering**: "Faller ett annat befintligt test: STOPP och redovisa" kombinerad med narmare uppraknade "Tillatna testandringar" ar latt att trampa fel pa nar en regelandring kaskaderar. 547-spec kan satta forsta steget till "diffa `grep -rn 'skorsten_over_nock_m == '` + `grep -rn 'under nock X,YY m (se not 1)'` for att hitta alla tester som kaskaderar innan tillatet set skrivs".

## HEAD

- HEAD lokalt: `63ad66aafaefbda55eb26f755fcda1d1787edb36`
- origin/main: `63ad66aafaefbda55eb26f755fcda1d1787edb36`
- VPS: ej kontrollerad (ingen deploy).

SAMLAT: STOPP
