# Session 183 — Rätta rubriken i STATUS.md så att deploy 181 kan köras

Deploy 181 stoppade i EV (rätt enligt regeln): tests/test_docs_storlek.py::test_senast_uppdaterad_session_har_egen_rubrik föll. STATUS.md säger 'Senast uppdaterad: 2026-10-17 (session 182)' men rubriken heter '## ⏳ Session 180/182 (2026-10-17) — ...', och testets regex kräver 'Session 182' följt av något annat än bokstav/siffra. Felet kom från 182-specen (Claude skrev 'session 180/182 överst'). Ingen kod ändras, inga tester ändras.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under FE, FF, exakt de och inga andra.

## FE — rättningen
- git status: ren arbetskatalog, HEAD = origin/main = 208d207. Annars STOPP.
- Byt ENDA rubrikraden '## ⏳ Session 180/182 (2026-10-17) — Bara pilotkommunerna i eldstadsflodet (ej deployad)' till '## ⏳ Session 182 (2026-10-17) — Bara pilotkommunerna i eldstadsflodet, slutför 180 (ej deployad)'. Inget annat i STATUS.md ändras. Visa git diff.
- bash scripts/k.sh python3 -m pytest tests/test_docs_storlek.py -q: alla gröna. Faller något: STOPP, rätta inte vidare.
Nyckelord: test_docs_storlek.

## FF — avslut
- Commit 'docs: rubrik for session 182 i STATUS.md' och push. spegla_docs.py. granska.py --session 183 --bas 208d207 sist, rapporten efter. Skriv ordet granska.
