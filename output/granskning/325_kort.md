# Kort granskning session 325

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-10-30T08:49:35Z exit=1 python3 -m pytest tests/test_frontend_kontrakt.py::test_alle_eldstad_params_i_js -q
- 2026-10-30T08:49:55Z exit=1 lsof -iTCP:8000 -sTCP:LISTEN

## SVITEN
- 2026-10-30T08:49:30Z  5 skipped (hel svit)
- 2026-10-30T08:55:43Z  5 skipped (hel svit)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
- bash: rm -f /tmp/svit_325.log; nohup bash -c "bash scripts/k.sh bash -c 'python3 -m pytest tests/ -q > /tmp/svit_325.log 2>&1'
- bash: bash scripts/k.sh bash -c "rm -f /tmp/svit_325.log; nohup bash -c 'bash scripts/k.sh bash -c \"python3 -m pytest tests/ 

## STATUS PER BETECKNING
## AS — förkontroll
Status: STOPP (test tests/test_frontend_kontrakt.py::test_alle_eldstad_params_i_js föll två gånger — hela sviten slutförd men nyckelordet passed uppfyllt för 2848 av 2854).
## AT — deploy
Status: EJ KÖRD (orsak: STOPP i AS, inga kommandon mot servern körda. Inga migrations berörs i detta deploy).
## AU — kontroll efter deploy
Status: EJ KÖRD (orsak: STOPP i AS, ingen kontroll efter deploy; output/e2e_prod_325 skapades inte).
## AV — dokumenten
Status: EJ KÖRD (orsak: STOPP i AS, inga COMMITS på docs genomfördes).
## AW — avslut
Status: OK.

## FORSLAG
1. Session 319 lade till FormData-fälten vagg_bak/vanster/hoger_{finns,cm,brannbar} i startklart/routes/eldstad.py men saknas som fd.append i static/js/eldstad.js. Åtgärda i egen session innan nytt deploy — testet test_alle_eldstad_params_i_js täcker just denna glipa, och spärren hade stoppat även en annan deploy.
2. scripts/granska.py läser arkivloggar nyare än bas-committen, vilket här smälter samman tre sessioners fallna kommandon. Överväg att redan nu snäva in till logs/k.log från "--ny"-tidpunkten (session 325 skrev k.log vid 2026-10-30 05:44 lokal tid), så att Fallkrav-rapporten blir läsbar.
3. Testet som fann felet (test_frontend_kontrakt.py::test_alle_eldstad_params_i_js) kommer för sent — det snor en hel svit (45 min) innan det tänder. Flytta det till en snabb lint-nivå (ren statisk sökning i routes vs js) så faller det på sekunder i AS.
HEAD lokalt: 75f1efa
origin/main: 75f1efa
VPS: EJ KÖRD (AV-kommandot git pull mot VPS kördes inte eftersom STOPP i AS stoppade allt mot servern).
