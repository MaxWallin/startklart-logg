Rotorsak för lokal kundflöde-generering (varför `/api/generate/eldstad` inte POSTas från `eldStep3Next()` i KUNDFLODE=1): lägg en separat utredning (eget skript med `page.on('request')`-logg + `console.log`-hämtning) i egen session innan kundflödet körs skarpt i produktion igen.
Flytta `_visa_eldp1`/`_visa_eldp2`-helpers till en gemensam fixturfil (t.ex. `tests/_eldstad_helpers.py`) så att framtida sessioner (354+) inte duplicerar logiken när nya segments flyttas mellan steg.
CSS-klass `check-row-soon` är bara inline-style i `static/index.html` just nu — bryt ut till `static/css/main.css` när session 354 lägger till fler "Kommer snart"-rader (t.ex. andra inaktiva alternativ i andra flöden).
HEAD lokalt: `a7e6577457b1f4e9db9ad605f8549d0d96cc7375`
origin/main: `a7e6577457b1f4e9db9ad605f8549d0d96cc7375`
VPS: ej kontrollerad.
