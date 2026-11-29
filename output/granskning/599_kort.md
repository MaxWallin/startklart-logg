# Kort granskning session 599

## COMMITS
7ed4ec6 Test 475 stabil / NVI-rad (599)

## FALLNA KOMMANDON
- 2026-11-22T16:07:30Z exit=1 lsof -ti:8000 -sTCP:LISTEN
- 2026-11-22T16:22:37Z exit=1 bash -c cd /tmp/stk_before_589 \&\& bash scripts/server.sh start KUNDFLODE=1
- 2026-11-22T16:22:41Z exit=1 bash -c cd /tmp/stk_before_589 \&\& python3 scripts/vack_neon.py
- 2026-11-22T16:22:48Z exit=1 bash -c cd /tmp/stk_before_589 \&\& bash scripts/server.sh start KUNDFLODE=1
- 2026-11-22T16:24:30Z exit=1 lsof -ti:8000 -sTCP:LISTEN
- 2026-11-22T16:32:25Z exit=1 lsof -ti:8000 -sTCP:LISTEN

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## ARW - Orsak
Status: OK
## ARX - Ratta
Status: OK
## ARY - Avslut
Status: OK

## FORSLAG
- Den pre-existerande JS-rasen (eldTakformSelect -> debounce + omedelbar eldFasadForhandsvisa i eldFasadStegOppnas) ar harmlos for anvandaren (sista hamtningen vinner alltid), men skapar tva anrop i rad till `/api/eldstad/fasad_forhandsvisning` varje gang steg 4f oppnas utan vald takform. Forslag: lat `eldFasadStegOppnas` cancellera debouncen (`clearTimeout(_eldFvTimer)`) innan den anropar sitt egna `eldFasadForhandsvisa()`, eller satt sadeltak utan att trigga debounce. Minskar serverbelastning och tar bort grunden till detta och liknande testrace.
- `test_playwright_dolt_falt_haller_sig_inom_reglagets_intervall_iphone` har kvar sitt fasta `wait_for_timeout` via `_kor_till_fasadsteget`. Testet bevisar reglagets intervall, inte radtexten, sa det ar inte samma race - men samma monster skulle kunna slappa in en race nar den saknade reglagevarden. Vard att kolla innan nasta svit-storning.
