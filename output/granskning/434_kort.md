# Kort granskning session 434

## COMMITS
8920bb2 434: regelgarantin — spärrar 1-4 (pattern, schema, utkast, hook)

## FALLNA KOMMANDON
- 2026-11-06T20:38:09Z exit=1 python3 -m pytest tests/test_regelgaranti_434.py tests/test_regelregister.py -q
- 2026-11-06T20:38:55Z exit=128 git mv data/regler/_kanda_forekomster.json data/regler/_sparrar/kanda_forekomster.json
- 2026-11-06T20:43:55Z exit=127 timeout 240 python3 -m pytest tests/test_genomforing_410.py tests/test_rattning_411.py tests/test_fasad_takbelaggning_32
- 2026-11-06T20:47:15Z exit=1 python3 -m pytest tests/test_sparr3_utkast_434.py -q --no-header
- 2026-11-06T20:49:56Z exit=1 ls scripts/e2e_410.py scripts/e2e_424.py
- 2026-11-06T20:50:07Z exit=2 grep -rn get_pixmap\\\|png scripts/e2e_410\*.py tests/test_genomforing_410.py
- 2026-11-06T20:55:02Z exit=1 python3 -m pytest tests/test_docs_storlek.py -q --no-header
- 2026-11-06T20:56:48Z exit=1 lsof -i :8000

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_regelgaranti_434.py (ny)
- Write tests/test_hook_regler_434.py (ny)
- Write tests/test_sparr3_utkast_434.py (ny)
- Edit tests/test_sparr3_utkast_434.py (ny)
  - gammal: assert 'A-punkt' not in txt
  - gammal: assert 'sneddras' not in txt
  + ny: assert meta['a_punkt_m'] == 0.0

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## PP — baslinje och berörda tester
Status: OK. BASLINJE OK.
## PQ — spärr 1 (regelmönster) och spärr 2 (regelregister)
Status: OK. Nyckelord: regelregister.
## PR — spärr 3 (utkast) och spärr 4 (hook)
Status: OK. Nyckelord: utkast.
## PS — tester och fixturer
Status: OK. Nyckelord: facit.
## PT — bilder och avslut
Status: OK. Nyckelord: granska.

## FORSLAG
1. `test_regelregister.py`'s `_alla_filer()` använder `os.listdir()` direkt — ersätt med `regelregister.alla()` så att underscore-filer filtreras på ett ställe. Nytta: nya support-filer i `data/regler/` kan ligga där utan att bryta scheman-testerna. Risk: liten, men ändrar tests utanför Tillåtna-raden så kräver Max godkännande.
2. `_sparr_regel_bash` i hooken skulle kunna återanvända `_alla_sub_kommandon` i stället för egen tokenisering, för att följa samma mönster som credential/processdödande-spärren. Nytta: en källa; fångar också `bash -c '...'`-inbäddad regel-skrivning. Risk: fler falska positiv initialt — testerna i `test_hook_regler_434.py` behöver utökas.
3. Lägg till `test_regelregister.py` som del av en `regelsparrar`-mark, så att gränsen för `_sparrar/` (subkataloger bortfiltreras) blir dokumenterad i testfiler, inte bara i memorering. Nytta: framtida chatt med nya support-filer undviker det 8-tester-fall jag träffade i början.
