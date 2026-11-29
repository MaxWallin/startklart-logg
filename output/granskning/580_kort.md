# Kort granskning session 580

## COMMITS
7a1d2ba Genomforingssteget: numrering, bredd, valt lage, gummiband (580)

## FALLNA KOMMANDON
- 2026-11-21T10:37:17Z exit=1 ps -E -p ''
- 2026-11-21T10:37:24Z exit=1 python3 -m pytest tests/test_genomforing_steg_577.py -q -rs
- 2026-11-21T10:40:25Z exit=1 python3 -m pytest tests/test_genomforing_steg_577.py -q -rs
- 2026-11-21T10:49:05Z exit=1 python3 -m pytest tests/test_ad_fasad_136.py tests/test_ag2_pilotrutan.py tests/test_dolj_vaggruta_324.py tests/test_eti
- 2026-11-21T11:27:36Z exit=1 python3 -m pytest tests/test_stegmatare_rokkanal.py tests/test_ad_fasad_136.py tests/test_ag2_pilotrutan.py tests/test_f
- 2026-11-21T11:32:31Z exit=1 python3 -m pytest tests/test_ad_fasad_136.py tests/test_dolj_vaggruta_324.py tests/test_etiketter_overlapp_362.py tests/
- 2026-11-21T12:06:10Z exit=1 python3 -m pytest tests/test_rattning_425.py::test_steg_4_aktivt_via_riktigt_flode tests/test_rattning_425.py::test_gul_
- 2026-11-21T12:12:22Z exit=1 git add static/css/main.css static/index.html static/js/eldstad.js static/js/wizard.js tests/test_genomforing_steg_577.p

## SVITEN
(inga)

## TESTANDRINGAR
- Edit tests/test_genomforing_steg_577.py (HEAD)
  + ny: assert etik == [1, 2, 3, 4, 5], etik

## BORTTAGNA ELLER SKIPPADE
- tests/test_genomforing_steg_577.py: pytest.skip('fasad_forhandsvisning gav inget a_matt_m: ' + json.dumps(meta)[:200])

## STATUS PER BETECKNING
## APN — andringar
Status: OK
## APO — tester, bilder, avslut
Status: AVVIKELSE

## FORSLAG
- Uppdatera `tests/test_stegmatare_rokkanal.py`, `tests/test_justeringar_376.py` sa de forvantar den nya numreringen (fasad=5, Handlingar=6 vid fasadritning kravs) och att `step4_syns` endast ar sant nar fasadritningen ar aktiv i kommunen.
- Uppdatera `tests/test_rattning_425.py` och `tests/test_skorsten_nock_475.py` sa de gar via det nya genomforingssteget innan de forvantar sig `#eldp4f.active` (dessa foll redan efter 577, inte av 580).
SAMLAT: STOPP
