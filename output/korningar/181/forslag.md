Rapportera till Max att STATUS.md:s rad `Senast uppdaterad: 2026-10-17 (session 182)` + rubrikraden `## Session 180/182 (2026-10-17)` falller `tests/test_docs_storlek.py::test_senast_uppdaterad_session_har_egen_rubrik`. En egen rubrikrad `## Session 182 (2026-10-17)` eller en separat kombinerad rad enligt testets regex kravs. Specen for 181 forbjuder kodandring, sa detta ratas inte har.
Nar deploy-sessionen kors igen efter rattningen i STATUS.md: starta om med samma prompt. Baslinjen fore deploy (serverns HEAD 2218c43) ar oforandrad, inga nya migrationer eller env-variabler, deploykommandona kan koras oforandrade.
Lagg till en `pre-commit`-hook som kor `tests/test_docs_storlek.py` eller atminstone `test_senast_uppdaterad_session_har_egen_rubrik` sa att liknande STATUS.md-fel inte slinker igenom till en deploy-session.
HEAD lokalt:  208d20761673954bb941940e95ccd653da4ad68b
origin/main:  208d20761673954bb941940e95ccd653da4ad68b
VPS:          EJ KORD (STOPP i EV, inga kommandon mot servern korda)
