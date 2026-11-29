Session 319 lade till FormData-fälten vagg_bak/vanster/hoger_{finns,cm,brannbar} i startklart/routes/eldstad.py men saknas som fd.append i static/js/eldstad.js. Åtgärda i egen session innan nytt deploy — testet test_alle_eldstad_params_i_js täcker just denna glipa, och spärren hade stoppat även en annan deploy.
scripts/granska.py läser arkivloggar nyare än bas-committen, vilket här smälter samman tre sessioners fallna kommandon. Överväg att redan nu snäva in till logs/k.log från "--ny"-tidpunkten (session 325 skrev k.log vid 2026-10-30 05:44 lokal tid), så att Fallkrav-rapporten blir läsbar.
Testet som fann felet (test_frontend_kontrakt.py::test_alle_eldstad_params_i_js) kommer för sent — det snor en hel svit (45 min) innan det tänder. Flytta det till en snabb lint-nivå (ren statisk sökning i routes vs js) så faller det på sekunder i AS.
HEAD lokalt: 75f1efa
origin/main: 75f1efa
VPS: EJ KÖRD (AV-kommandot git pull mot VPS kördes inte eftersom STOPP i AS stoppade allt mot servern).
