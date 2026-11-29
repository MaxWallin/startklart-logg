Rotorsaken till produktionens 400 `taklutning_grader: 0-60 grader` ar inte entydigt identifierad i lokal reproduktion (spec beskrev `forvalt 0 skickas` men servern tillater `0.0 <= value <= 60.0`). Klientklampningen i TO forhindrar att felaktiga varden skickas, men nasta produktionskontroll bor bekrafta att 400 forsvunnit och att placeholder-bilden inte dyker upp.
Om Max vill ha hogre sakerhet att 400 inte uppstar: lagg till en tyst retry pa klienten med standardvarden vid 400, eller skarp serverns felmeddelande med mottagna varden fore clamp sa produktionsloggen pekar ut vilken parameter som brast.
Pre-existerande failures (test_c3_0xxx + test_a7_0115_hacksta): egen fix-session efter piloten, inte med i 463 enligt specen.
Deploy: ingen i denna session enligt spec.
