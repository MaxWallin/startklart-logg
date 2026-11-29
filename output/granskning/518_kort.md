# Kort granskning session 518

## COMMITS
5273a9c docs: uppdatera CLAUDE.md och STATUS.md
7ebb169 518: NVI 3000-namn (skript + tester) — 'NVI 3000 T450' -> 'NVI 3000', 'NVI 3000 T450 Combi' -> 'NVI 3000 Combi'

## FALLNA KOMMANDON
- 2026-11-13T08:23:36Z exit=127 wait %1
- 2026-11-13T08:23:40Z exit=1 python3 -m pytest tests/test_skorstenar_ofiltrerade_500.py tests/test_skorstenslista_ofiltrerad_512.py
- 2026-11-13T08:29:33Z exit=1 python3 scripts/kontrollera_integritet.py
- 2026-11-13T08:35:08Z exit=1 python3 output/e2e_prod_518/kor.py
- 2026-11-13T08:37:52Z exit=1 python3 -m pytest tests/test_docs_storlek.py
- 2026-11-13T08:38:21Z exit=1 git add docs/ref/rokror_dop_tackning.md STATUS.md docs/status_arkiv.md output/e2e_prod_518/ output/korningar/518/

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_nvi_namn_518.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## ACL — baslinje, skript, torrkorning — OK
## ACM — skrivning och kontroll — OK
## ACN — avslut — OK

## FORSLAG
- **Dop_nummer-parserns format**. `scripts/kontrollera_integritet.py` rapporterar fortfarande att `DOPSE-T450-CPR-265403` (NVI 3000 + Combi) och `009-DOP-2018-06-04` (Permeter 25 Bet.1-7) inte matchar parserns regex. Felen ar sedan 490b och inte nya; kan ryckas i en liten session nar nagon annan datarattning anda gors (sprids over 2+7 rader).
- **ScriptsHygien**. `tests/__pycache__` innehaller gamla .pyc efter namnbytet, syns i grep. Rensning via `find tests scripts -name __pycache__ -exec rm -rf {} +` nasta gang kon vaknar.
