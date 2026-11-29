# Session 182 — Slutför 180 (bara pilotkommunerna) med två ändrade tester

Session 180 stoppade enligt regeln eftersom två befintliga tester förutsätter alla kommuner. Koden från 180 ligger ocommittad i arbetskatalogen (startklart/config.py, startklart/routes/eldstad.py, static/js/kommuner.js, static/js/eldstad.js, tests/test_pilotkommuner_180.py). Max har i chatten 2026-10-17 godkänt att exakt dessa två tester ändras till den nya regeln:

Tillatna testandringar:
- tests/test_etjanst.py::test_okand_kommun_inga_falt_id_http_200 — förväntan ändras från 200 till 422 med texten 'StartKlart finns i piloten bara för Danderyd, Norrtälje, Täby, Vallentuna och Österåker.' (testnamnet får ändras så att det beskriver den nya förväntan). Ingen annan del av testet ändras.
- tests/test_e2e_prod_kommun.py::test_alla_fem_koderna_gar_att_valja — väntevillkoret '> 10' ändras till '>= 6' (platshållare + fem pilotkommuner). Testets syfte, att alla fem koderna går att välja, oförändrat.
Inga andra tester får ändras, tas bort eller skippas.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under FB, FC, FD, exakt de och inga andra.

## FB — läget
git status och git diff --stat: visa att 180:s ändringar finns ocommittade och att HEAD = origin/main = 5aa247c. Saknas ändringarna: STOPP. Granska diffen mot output/spec/180_bara_pilotkommuner.md (montörsflödets andra kommunlistor orörda).

## FC — de två testerna och svit
- Ändra de två testerna exakt enligt listan ovan. Lista varje ändrad rad (före/efter) i rapporten.
- Hela sviten med bash scripts/k.sh: 2243 passed, 1 skipped förväntat (2237 + 6 nya), inga fel.
- Kör scripts/e2e_167.py lokalt (KUNDFLODE=1, Täby): Handlingar nås. Skärmbild av kommunvalet öppet: output/e2e_180/kommunval.png; öppna med Read och beskriv.
Nyckelord: Tillatna testandringar.

## FD — avslut
- Commit 1 (kod + tester) 'feat(session180): bara pilotkommunerna i eldstadsflodet' och push, commit 2 'docs: uppdatera CLAUDE.md och STATUS.md' och push. STATUS.md: session 180/182 överst, ej deployad.
- spegla_docs.py. Servern stoppad. granska.py --session 182 --bas 5aa247c sist, rapporten efter. Skriv ordet granska.
