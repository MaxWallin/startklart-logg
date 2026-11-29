# Kort granskning session 546

## COMMITS
63ad66a docs: uppdatera CLAUDE.md och STATUS.md

## FALLNA KOMMANDON
- 2026-11-15T18:28:23Z exit=1 python3 -c $'\nimport json\nfrom fastapi.testclient import TestClient\nfrom startklart.server import app\npoly = [[10000
- 2026-11-15T18:29:34Z exit=2 grep -l skorsten_over_takbelaggning_m\\\|_takbelaggning_hojd\\\|nvi_min_over_taktackning_m\\\|skorsten_topp_m\\\|skorste
- 2026-11-15T18:36:42Z exit=1 env PILOTSPARR=0 python3 -m pytest tests/test_matpunkt_546.py -x --tb=short
- 2026-11-15T18:37:37Z exit=4 env PILOTSPARR=0 python3 -m pytest tests/test_skorsten_bredd_529.py tests/test_skorsten_sida_484.py tests/test_skorsten_

## SVITEN
(inga)

## TESTANDRINGAR
- Edit tests/test_fasad_nvi3000_408.py (HEAD)
  - gammal: assert meta['skorsten_over_takbelaggning_m'] == 1.2
  + ny: assert meta['skorsten_over_takbelaggning_m'] == 1.3
- Edit tests/test_fasad_nvi3000_408.py (HEAD)
  - gammal: assert meta['nvi_min_over_taktackning_m'] == 1.2
  + ny: assert meta['nvi_min_over_taktackning_m'] == 1.3
- Edit tests/test_fasad_nvi3000_408.py (HEAD)
  - gammal: assert m['skorsten_over_takbelaggning_m'] == 1.2
  + ny: assert m['skorsten_over_takbelaggning_m'] == 1.3
- Edit tests/test_fasad_nvi3000_408.py (HEAD)
  - gammal: assert m['nvi_min_over_taktackning_m'] == 1.2
  + ny: assert m['nvi_min_over_taktackning_m'] == 1.3
- Edit tests/test_skorstenshojd_544.py (HEAD)
  - gammal: assert meta['skorsten_over_nock_m'] == 0.73
  - gammal: assert meta['skorsten_topp_m'] == 5.65
  + ny: assert meta['skorsten_over_nock_m'] == 0.67
- Write tests/test_matpunkt_546.py (ny)
- Edit tests/test_matpunkt_546.py (ny)
  - gammal: assert 'Skorsten \u00f6ver takt\u00e4ckning 1,00 m' in text
  + ny: assert 'Skorsten \u00f6ver takbel\u00e4ggning 1,00 m' in text

## BORTTAGNA ELLER SKIPPADE
- bash: bash scripts/k.sh git -C /Users/max/StartKlart checkout -- startklart/generators/fasadritning.py tests/test_fasad_nvi300

## STATUS PER BETECKNING
## AGU — rattning
Status: STOPP.
## AGV — avslut
Status: OK.

## FORSLAG
1. **Utoka tillatna testandringar i 547-spec** med `tests/test_not_under_nock_496.py`: forvantade `skorsten_over_nock_m` i `test_fall2_lahall_27grad_har_etikett_och_not1` (-0,54 → -0,60) och `test_fall3_lahall_20grad_har_etikett_och_not1` (-0,24 → -0,28); PDF-etiketterna i samma tester + `test_spans_inom_sidan_och_inga_overlap_fall2` ("under nock 0,54 m (se not 1)" → "0,60", "0,24" → "0,28"). Genomfor Alternativ A och kor om planerade sviten (ska ge `413 passed, 0 failed` i detta set). WIP ligger i `output/korningar/546/`.
2. **Ta bort dod kod** i `startklart/generators/fasadritning.py`: konstanten `_SKORSTEN_FOTAVTRYCK_TAK_M = 0.50` (rad 25) och default-fallet i `_takbelaggning_hojd` (rad 315-316) blir oanvanda efter Alternativ A. Alla fyra kallare (`_berakna_nvi_info`, `_rita_vy_langsida`, `_rita_vy_gavel`, meta `_tb`) anger `skorsten_bredd_m` explicit.
3. **Tydligare specformulering**: "Faller ett annat befintligt test: STOPP och redovisa" kombinerad med narmare uppraknade "Tillatna testandringar" ar latt att trampa fel pa nar en regelandring kaskaderar. 547-spec kan satta forsta steget till "diffa `grep -rn 'skorsten_over_nock_m == '` + `grep -rn 'under nock X,YY m (se not 1)'` for att hitta alla tester som kaskaderar innan tillatet set skrivs".
