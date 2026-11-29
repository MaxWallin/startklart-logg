# 609 — Regelgarantin: NVI 3000-texten blir kand forekomst; rivningsguiden anvander officiellt kommunnamn. Gren main. Ingen deploy.

Dagsession 2026-11-23. Max Godkanns i chatten 2026-11-23: (1) regelandring - texten 'Ritningen följer branschstandarden NVI 3000 och ' (startklart/routes/eldstad.py:1181 och 1474, fran 602) laggs till i data/regler/_sparrar/kanda_forekomster.json; (2) rivningsguiden (startklart/generators/kundguide_rivning.py _undertext) anvander officiellt_namn ur kommunprofilen ('Österåkers kommun', 'Danderyds kommun', 'Lidingö stad') som eldstadsguiden (595b); 608 (47e10f5) gick tillbaka till kortform - det andras. HEAD main 47e10f5. Ingen deploy, inga mejl, inget mot produktionen, VPS eller Neon.

## ATL — Regelgarantin
Lagg till de tva forekomsterna i data/regler/_sparrar/kanda_forekomster.json pa exakt samma satt (falt, normalisering, sortering) som befintliga poster; ange kalla 'Max beslut 2026-11-18 NVI 3000, regelandring godkand 2026-11-23'. Ingen annan post andras. Kor tests/test_regelgaranti_434.py: gron.

## ATM — Rivningsguidens kommunnamn
_undertext anvander officiellt_namn (samma funktion som eldstadsguiden; ingen egen lista). Uppdatera forvantningarna i tests/test_rivning_sista_sidan_250.py och tests/test_guide_rivning_rattning_246.py till officiellt namn. Rendera undertexten for rivning 0117 (anmalan + lov), 0162, 0186 och citera dem. Ingen rad far innehalla 'kommuns kommun', 'stad kommun' eller dubblerat kommunnamn. Kor test_rivning_sista_sidan_250, test_guide_rivning_rattning_246, test_kundguide_rivning_244, test_guide_rivning_fasadfoton_248, test_officiellt_namn_595b, test_kalltext_451, test_firma_bock_459, test_frontend_kontrakt, test_kommunprofil_571: grona. Hela sviten kors INTE (deploy 610 kor den).

## ATN — Avslut
Commit 'Regelgaranti NVI 3000-text + rivning officiellt namn (609)' + push main. granska.py --session 609 --bas 47e10f5. Rapport output/korningar/609/rapport.md: diff av kanda_forekomster.json, citerade undertexter, testslutrader, forslag sist. Sist: HEAD main, origin/main, git branch --show-current, git status, raden 'SAMLAT: OK' eller 'SAMLAT: STOPP'.
