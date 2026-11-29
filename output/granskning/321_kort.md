# Kort granskning session 321

## COMMITS
604b8e9 feat(session321): e2e_prod klick till inre polygon + Contura KAND

## FALLNA KOMMANDON
- 2026-10-29T20:13:27Z exit=1 ls output/e2e_321/
- 2026-10-29T20:13:33Z exit=1 python3 scripts/e2e_prod.py --bas http://127.0.0.1:8000 --kommun 0115 --ut output/e2e_321/0115 --rokkanal befintlig --ta
- 2026-10-29T20:15:39Z exit=1 python3 scripts/e2e_prod.py --bas http://127.0.0.1:8000 --kommun 0117 --ut output/e2e_321/0117 --rokkanal befintlig --ta
- 2026-10-29T20:22:50Z exit=1 python3 scripts/e2e_prod.py --bas http://127.0.0.1:8000 --kommun 0162 --ut output/e2e_321/0162 --rokkanal befintlig --ta
- 2026-10-29T20:23:43Z exit=1 python3 scripts/e2e_prod.py --bas http://127.0.0.1:8000 --kommun 0162 --ut output/e2e_321/0162 --rokkanal befintlig --ta
- 2026-10-29T20:28:11Z exit=1 python3 -m pytest tests/test_integritet_kand_321.py tests/test_kontrollera_integritet.py tests/test_docs_storlek.py -q
- 2026-10-29T20:28:58Z exit=1 python3 -m pytest tests/test_integritet_kand_321.py tests/test_kontrollera_integritet.py tests/test_docs_storlek.py -q
- 2026-10-29T20:35:22Z exit=1 lsof -i :8000

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_integritet_kand_321.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AI — e2e-klick
Status: OK. Nyckelord: BASLINJE.
## AJ — kontrollera_integritet
Status: OK. Nyckelord: kontrollera_integritet.
## AK — avslut
Status: OK. Nyckelord: granska.

## FORSLAG
1. Vid vriden byggnad (0117) hamnar centroiden ibland utanfor inre polygon och snappas till kant. En server-side `shapely.representative_point()` som exponeras via JS skulle ge mer representativa trafpunkter.
2. `satt_pilotcookie` har hard 30 s `page.goto`-timeout; 0162 foll tva ganger pa langsam Chrome-cold-start. En retry eller env-varlig `PW_GOTO_TIMEOUT` i `pw_prod.py` skulle spara manuell retry.
3. KAND-raden i `kontrollera_integritet.py` skrivs via `print(...)` medan FEL/OK gar via `_fel`/`_ok`. Ett `_kand`-hjalpar skulle gora andra kanda rester lika latta att markera konsekvent.
