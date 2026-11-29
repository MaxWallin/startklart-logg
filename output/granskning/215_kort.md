# Kort granskning session 215

## COMMITS
e1a4ae8 data(session215): rokrorsdiameter for ovriga 64 Jotul (manifest + rokror_215.csv)

## FALLNA KOMMANDON
- 2026-10-20T05:07:47Z exit=1 python3 -c $'\nimport psycopg\nfrom startklart.config import DATABASE_URL\nwith psycopg.connect(DATABASE_URL) as conn:\n
- 2026-10-20T05:16:13Z exit=1 ps -eo pid\,cmd
- 2026-10-20T05:44:15Z exit=1 python3 -m pytest tests/test_docs_storlek.py -q
- 2026-10-20T05:44:58Z exit=1 wc -l /private/tmp/claude-501/-Users-max-StartKlart/2164ec29-96e9-4435-b73a-4568e8fd0cf4/tasks/b4dwx5dpn.output
- 2026-10-20T06:02:05Z exit=1 lsof -i :8000
- 2026-10-20T06:02:53Z exit=1 lsof -i :8000

## SVITEN
- 2026-10-20T05:44:58Z  1 skipped (hel svit)
- 2026-10-20T05:59:42Z  1 skipped (hel svit)

## TESTANDRINGAR
- Write tests/test_hamta_rokror_215.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## JV — baslinje
## JW — manifest och hamtning
## JX — provlista
## JY — avslut
AVVIKELSE: hela sviten hade `4 failed`, men samma 4 tester passerade individuellt — samma Playwright-flaky-monster som observerades session 116/209/211/212. Status: AVVIKELSE (instabilt).

## FORSLAG
1. Nasta rokror-session kan koras med `--apply --bekrafta 32` for de 32 FORSLAG-raderna i `rokror_215.csv` (30 rader 150 mm + 2 rader F 602 ECO 125 mm; samma monster som session 210; kraver Max `Godkanns`).
2. Komplettera manifestet med anvisningar for resterande 40 rader via Playwright-sok pa nobb.no — flera serier (F 100 ECO, F 105, F 164-F 167, F 170 Zensoric, F 200 V2, F 405, F 500 ECO, F 520, F 620, I 320 FRL) har egna NOBB-GUID:er men hittas inte via sokmotortraff; Playwright-sidbesok med verify-cookie behovs.
3. Fore nasta rokror-session: bygg en liten pre-flight i `scripts/baslinje.py` som automatiskt kor `pytest tests/test_docs_storlek.py -q` och varnar nar STATUS.md narmar sig 20000-byte-gransen — stoppar session dar man annars inte markert att man passerat.
