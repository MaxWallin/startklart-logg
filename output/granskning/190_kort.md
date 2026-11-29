# Kort granskning session 190

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-10-18T19:00:53Z exit=1 ssh root@89.167.47.25 cd /opt/startklart \&\& docker compose logs --since 10m web \| grep -c -E \"ERROR\|Traceback\"
- 2026-10-18T19:03:35Z exit=1 python3 scripts/e2e_prod.py --bas https://startklart.ai --kommun 0188 --rokkanal befintlig --takform sadeltak --ut outpu
- 2026-10-18T19:11:24Z exit=1 python3 output/e2e_prod_190/matt_ruta_check.py
- 2026-10-18T19:11:30Z exit=1 python3 output/e2e_prod_190/matt_ruta_check.py
- 2026-10-18T19:13:25Z exit=2 python3 scripts/e2e_172.py --bas https://startklart.ai --ut output/e2e_prod_190/mobil
- 2026-10-18T19:15:15Z exit=1 bash -c command -v pdftoppm \&\& pdftoppm -png -r 200 output/e2e_prod_190/_tmp/0160/3_Fasadritning.pdf output/e2e_prod_1

## SVITEN
- 2026-10-18T18:41:04Z  2250 passed, 1 skipped, 54 warnings in 1142.22s (0:19:02)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
(inga)

## FORSLAG
1. `e2e_prod.py` ar strikt pa `wait_for_function 15000ms` for forhandsvisningen och Norrtalje tajmar atminstone en gang av tre — en inbyggd engang-retry eller en hogre grans (25–30 s) skulle gora GJ-redovisningen renare utan att nagon maste kora e2e_prod manuellt tva ganger.
2. Lagg en snabb TestClient-test (`tests/test_matt_ruta_apifalt.py`) som verifierar `GET /api/produkter/eldstad/modeller` returnerar `rokgas_temp_c_kalla` for varje varumarke — fangar framtida regressioner utan en Playwright-browser (plockat upp fran session 189 Forslag 1).
3. `scripts/e2e_172.py` tar inte `--ut` och skriver alltid till `output/e2e_172/` — en `--ut`-flagga eller en konvention att skrivet till `output/e2e_<session>/mobil/` skulle spara det manuella `cp`-steget som sker varje gang e2e_172 kors inom en deploy-session.
