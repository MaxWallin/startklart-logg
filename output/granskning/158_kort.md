# Kort granskning session 158

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-10-16T05:24:06Z exit=1 ssh root@89.167.47.25 cd /opt/startklart \&\& docker compose logs --since 10m web \| grep -c -E \"ERROR\|Traceback\"
- 2026-10-16T05:25:02Z exit=1 python3 scripts/e2e_prod.py --bas https://startklart.ai --kommun 0160 --ut output/e2e_prod_158/0160 --rokkanal befintlig
- 2026-10-16T05:27:54Z exit=1 python3 scripts/e2e_prod.py --bas https://startklart.ai --kommun 0160 --ut output/e2e_prod_158/0160 --rokkanal befintlig
- 2026-10-16T05:32:19Z exit=1 python3 scripts/e2e_prod.py --bas https://startklart.ai --kommun 0188 --ut output/e2e_prod_158/0188 --rokkanal befintlig
- 2026-10-16T05:35:24Z exit=1 python3 scripts/e2e_prod.py --bas https://startklart.ai --kommun 0115 --ut output/e2e_prod_158/0115 --rokkanal befintlig
- 2026-10-16T05:43:47Z exit=1 python3 scripts/e2e_prod.py --bas https://startklart.ai --kommun 0117 --ut output/e2e_prod_158/0117 --rokkanal befintlig
- 2026-10-16T05:46:16Z exit=1 python3 scripts/e2e_prod.py --bas https://startklart.ai --kommun 0162 --ut output/e2e_prod_158/0162 --rokkanal befintlig
- 2026-10-16T05:49:02Z exit=1 bash -c rm -rf output/e2e_prod_158/0160_test \&\& python3 scripts/e2e_prod.py --bas https://startklart.ai --kommun 0160 

## SVITEN
- 2026-10-16T05:10:11Z  2179 passed, 1 skipped, 54 warnings in 780.56s (0:13:00)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
(inga)

## FORSLAG
1. Höj dokumentgenererings-timeout i `scripts/e2e_prod.py` fran 120 000 ms till 300 000 ms, eller lagg till env-overridning. Produktion behover langre vantan an localhost; alla fem kommuner timade pa `.doc-item` i session 158. (nytta: AZ-kontrollen gar genom, risk: lag — bara en konstant.)
2. `scripts/granska.py --bas` for en deploy-session hamtar nu alla fallna kommandon fran arkivloggar sedan produktionens bas-commit (158 fick 96 st mot 8 fran dagens kornig). Lagg till en flagga `--bara-dagens-logg` eller lat granska begransa till `logs/k.log` nar `--bas` pekar pa en commit mer an N dagar bakat. (nytta: hooken fallkrav blir hanterbar, risk: lag.)
3. STATUS.md ## Kanda rester-raden om "Alla fem kommuner kraver fasadritning aven vid befintlig rokkanal" + `scripts/pilotklart.py:62` innebar att e2e-tester mot `--rokkanal befintlig` ska visa fasadsteget. Produktionens `/api/actions/kommunkrav/0160` returnerar `fasad_rokkanal_typer: ['invandig','utanpaliggande']` (utan `befintlig`), vilket motsager raden. Vart `startklart/data/byggr/0160.json` saknar `fasad_rokkanal_typer`-noden — vardena kommer fran andra kodvagar. Verifiera om `pilotklart.py:62`-synken ar aktuell innan nasta anmalan via befintlig rokkanal. (nytta: fangar en osynlig regression, risk: medel om befintlig-flodet behover fasadritning.)
