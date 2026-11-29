# Kort granskning session 461

## COMMITS
5984e18 461: ratta rivningens banner-rubrik nar area saknas + STATUS-dokumentation

## FALLNA KOMMANDON
- 2026-11-09T09:04:31Z exit=1 python3 /Users/max/StartKlart/output/e2e_461/bilder.py
- 2026-11-09T09:05:11Z exit=2 grep -n OUTPUT_DIR /Users/max/StartKlart/startklart/config.py
- 2026-11-09T09:05:16Z exit=1 ls /Users/max/StartKlart/output/rivning_lahall_12_9_d12690ac/
- 2026-11-09T09:08:57Z exit=1 git add STATUS.md docs/status_arkiv.md static/js/rivning.js tests/test_rivning_ui_439.py output/e2e_461/

## SVITEN
(inga)

## TESTANDRINGAR
- Edit tests/test_rivning_ui_439.py (HEAD)
  + ny: assert data['title'] == 'Kontakta kommunen', data

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## TK — baslinje
Status: OK.
## TL — rattning
Status: OK for A och C.
## TM — tester, bilder, avslut
Status: OK.

## FORSLAG
1. `output/e2e_461/bilder.py` har inget fallback for att hitta OUTPUT_DIR — om `STARTKLART_OUTPUT_DIR` satts eller `_SRC` andras bryts skriptet. En hjalpare som hamtar OUTPUT_DIR fran serverns `/api/config` (eller liknande) skulle gora framtida bilder-skript robustare.
2. `rb-reason`-elementet finns kvar i DOM aven nar `sReason=''`, vilket ger en tom div som sprider marginal. Kan forbattras om det visar sig stora visuellt genom att dolja elementet med CSS nar det ar tomt.
