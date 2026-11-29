# Kort granskning session 560

## COMMITS
71fa5ba docs: uppdatera CLAUDE.md och STATUS.md
f4b527d En utdatamapp + DB_POOL_TIMEOUT 30 s (560)

## FALLNA KOMMANDON
- 2026-11-18T12:54:47Z exit=1 ls /Users/max/StartKlart/output/kund_lankar
- 2026-11-18T12:54:51Z exit=1 ls /Users/max/StartKlart/startklart/output/kund_lankar
- 2026-11-18T12:54:51Z exit=1 ls /Users/max/StartKlart/startklart/output/mock_mejl
- 2026-11-18T12:58:49Z exit=1 python3 -m pytest tests/test_mejl_vakt_555.py tests/test_mejl_kund_541.py tests/test_mejl_kund_542.py tests/test_mejl_d1
- 2026-11-18T12:59:05Z exit=1 python3 -m pytest tests/test_mejl_kund_541.py::test_d_bilagor_matchar_zip_filer -x
- 2026-11-18T12:59:30Z exit=1 python3 -m pytest tests/test_mejl_kund_541.py::test_d_bilagor_matchar_zip_filer -x
- 2026-11-18T13:00:27Z exit=1 python3 -m pytest /Users/max/StartKlart/tests/test_output_dir_560.py /Users/max/StartKlart/tests/test_db_pool_timeout_56
- 2026-11-18T13:03:36Z exit=1 git add -- .env.example startklart/db.py startklart/mejl/utskick.py tests/test_amne_548.py tests/test_mejl_kund_542.py t

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_output_dir_560.py (ny)
- Write tests/test_db_pool_timeout_560.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AIY — kartlaggning
Status: OK.
## AIZ — en mapp
Status: OK.
## AJA — DB_POOL_TIMEOUT
Status: OK.
## AJB — tester och avslut
Status: OK (med AVVIKELSE: 23 pre-existing fel i mejl-endpointens vakt-503,

## FORSLAG
1. **Pre-existing vakt-503 i mejltesterna.** 23 tester i `tests/test_mejl*.py`
och `tests/test_nedladdningslank_194.py` faller med 503 fran vakt-503
nar pytest-miljon saknar `MEJL_TRANSPORT`. Spec forbjod KUNDFLODE=1 i
pytest-miljon, men testerna behover `MEJL_TRANSPORT=mock` for att inte
trigga vakt-503. Forslag: monkey-patcha `MEJL_TRANSPORT='mock'` i varje
mejl-testfils fixture, eller satt `MEJL_TRANSPORT=mock` i
`tests/conftest.py:setdefault` (sa att vakten blir en permissiv
testvag utan att behova `KUNDFLODE=1`).
2. **Vid deploy av 560 pa VPS maste:**
- Env `DB_POOL_TIMEOUT=30` laggas i `/opt/startklart-secrets/mejl.env`
(eller motsvarande env-fil som docker-compose laser). Utan env
anvands samma default 30, men explicit varde dokumenterar
anstandigheten.
- Volym for `startklart/output/` (eller den `STARTKLART_OUTPUT_DIR`
som satts i env). Utan bestandig volym spricker `kund_lankar/`
vid container-recreate, precis som i dag med repo-rotens `output/`
(Kanda rester STATUS 29).
- Om `MEJL_TRANSPORT=mock` ska kora i produktion (det ska det inte)
hamnar `.eml`-filerna nu under `/app/startklart/output/mock_mejl/`
i stallet for `/app/output/mock_mejl/`. VPS kor `MEJL_TRANSPORT=rest`
sa detta paverkar inte produktion.
3. **Lokal "fel" mapp:** 53 `.eml`-filer i `output/mock_mejl/` ligger kvar
(flyttas inte enligt spec). De kan gallras manuellt eller via
`scripts/gallra_lokalt.py --output-dir output/ --dagar 7`.
