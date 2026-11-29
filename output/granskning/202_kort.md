# Kort granskning session 202

## COMMITS
6db0010 data(session202): vikter hamtade fran tillverkarna, ej inlasta

## FALLNA KOMMANDON
- 2026-10-19T13:38:45Z exit=1 python3 -c $'\nfrom startklart.db import query\nsql = """\nSELECT varumarke, modell, (specs->>\'vikt_kg\')::numeric AS v
- 2026-10-19T14:03:11Z exit=1 lsof -i :8000

## SVITEN
- 2026-10-19T13:42:18Z  2300 passed, 1 skipped, 54 warnings in 1198.56s (0:19:58)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## IE — baslinje
Status: OK
## IF — hamtning
Status: OK
## IG — granskning av resultatet
Status: OK
## IH — avslut
Status: OK

## FORSLAG
1. Max kan skriva de 13 hamtade vikterna till DB med `python3 scripts/hamta_saknad_vikt.py --csv inbox/vikt/forslag_202.csv --apply --bekrafta 13`. Alla har kalla, alla ligger inom +/-30 % mot samma serie i DB, inga > 400 kg. Fasadregel och konstruktionshandling pakverkas inte eftersom vikterna ar < 400 kg.
2. Fur de 60 kvarvarande (52 Contura + 8 Jotul) kan `scripts/skorda_anvisning.py --ut inbox/dop/contura_anvisning_202b.jsonl --tillverkare contura --varumarke Contura` koras for att samla fler installationsanvisningar; manga delar PDF med andra varianter sa `flera_varden` ar att vanta (och den har sessionen hamtar bara entydiga vikter).
3. EN 15250-kakelugnarna (10 st: Allmoge 520/521/523/524, Carina 522, Duo 103, Herrgard Classic 201, Rustik 101, Safir Classic 205, Sonya 503) kraver atergangssokning hos atererfursaljare — Contura publicerar bara broschyrer/produktblad (ej installationsanvisning som PDF) for Allmoge/Carina/Sonya-serierna.
