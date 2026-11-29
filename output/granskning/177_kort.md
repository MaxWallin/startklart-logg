# Kort granskning session 177

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-10-17T14:21:20Z exit=1 ssh root@89.167.47.25 cd /opt/startklart \&\& docker compose logs --since 10m web \| grep -c -E \"ERROR\|Traceback\"
- 2026-10-17T14:21:41Z exit=1 python3 scripts/e2e_prod.py --bas https://startklart.ai --kommun 0160 --rokkanal befintlig --ut output/e2e_prod_177/0160
- 2026-10-17T14:22:16Z exit=1 python3 scripts/e2e_prod.py --bas https://startklart.ai --kommun 0160 --rokkanal befintlig --takform sadeltak --vagghojd
- 2026-10-17T14:31:55Z exit=1 bash -c command -v pdftoppm\; which pdftoppm
- 2026-10-17T14:32:01Z exit=1 python3 -c $'\nfrom pdf2image import convert_from_path\nimgs = convert_from_path(\'/tmp/zip_0160/3_Fasadritning.pdf\', d
- 2026-10-17T14:34:16Z exit=141 git log --oneline main
- 2026-10-17T14:39:33Z exit=1 lsof -i:8000

## SVITEN
- 2026-10-17T14:04:57Z  2220 passed, 1 skipped, 54 warnings in 922.68s (0:15:22)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
(inga)

## FORSLAG
1. Komplettera `scripts/e2e_prod.py` så `--vagghojd/--taklutning/--skorsten-over-nock` fyller standardvärden utan att försöka klicka Justera (idag faller skriptet om de anges men fasadsteget inte öppnade Justera — syns i 14:22:16 ovan).
2. Lägg till `scripts/e2e_prod_<NNN>.py --mobil` eller flagga så mobil-bevisen hamnar direkt under `output/e2e_prod_<NNN>/mobil/` utan manuell `cp` från `output/e2e_172/`.
3. Mät retry/pool-kwargs i produktion över natten — rate på `psycopg.pool - discarding closed connection` + raden `startklart.db - DB-fel pa forsta forsok, provar en gang till` i loggen bevisar att keepalives/max_lifetime slår in.
