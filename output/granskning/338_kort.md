# Kort granskning session 338

## COMMITS
78abbf6 docs: uppdatera CLAUDE.md och STATUS.md

## FALLNA KOMMANDON
- 2026-10-30T18:39:45Z exit=1 python3 output/e2e_prod_338/ce_requests.py
- 2026-10-30T18:41:07Z exit=1 python3 scripts/chrome_preflight.py
- 2026-10-30T18:51:44Z exit=1 lsof -i :8000

## SVITEN
- 2026-10-30T18:29:28Z  2893 passed, 5 skipped, 51 warnings in 833.12s (0:13:53)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## CC — förkontroll (Nyckelord: passed)
Status: OK
## CD — deploy (Nyckelord: migrations)
Status: OK
## CE — kontroll efter deploy (Nyckelord: e2e_prod_338)
Status: OK (punkt 1-3 OK, punkt 4 AVVIKELSE enligt specen)
## CF — dokumenten (Nyckelord: COMMITS)
Status: OK
## CG — avslut (Nyckelord: granska)
Status: OK

## FORSLAG
- Rätt dubbletten `ls -la` → `Read` i framtida CE-steg: `lsof -i :8000` som bevis-kommando faller alltid med exit 1 när porten är fri. Byt till `! lsof -i :8000 >/dev/null && echo FRI` för tydligare bevis och undvika "fallet kommando" i granskningen.
- Lägg till `--planritning` som filtersträng i `scripts/granska.py` eller en gemensam hjälpare `_planritning_fil(zf)` i både `bd_requests_328.py` och framtida CE-skript — numreringen före `_Planritning` varierar per kommun och gjorde att `2_Planritning` som substring föll för 0117. Nytta: färre falska AssertionError. Risk: ingen; stränger `Planritning` räcker.
- Automatisera CE2/CE3 som ett script `scripts/ce_requests.py` som alla framtida deploy-sessioner kan återanvända, i stället för att varje session bygger ett eget under `output/e2e_prod_<NNN>/`. Minskar kodduplicering med `bd_requests_328.py`.
