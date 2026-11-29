# Kort granskning session 187

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-10-18T08:38:10Z exit=2 bash scripts/baslinje.py --deploy-fran 2215af6
- 2026-10-18T08:57:45Z exit=1 ssh root@89.167.47.25 cd /opt/startklart \&\& docker compose logs --since 10m web \| grep -c -E \"ERROR\|Traceback\"
- 2026-10-18T08:58:20Z exit=1 grep -n tillverkare\\\|modell\\\|produkt_id\\\|api/generate/eldstad scripts/e2e_prod.py
- 2026-10-18T09:00:29Z exit=1 python3 scripts/e2e_prod.py --bas https://startklart.ai --kommun 0160 --ut output/e2e_prod_187/0160 --rokkanal befintlig
- 2026-10-18T09:02:23Z exit=1 python3 scripts/e2e_prod.py --bas https://startklart.ai --kommun 0188 --ut output/e2e_prod_187/0188 --rokkanal befintlig
- 2026-10-18T09:13:52Z exit=1 grep -n stegmatare\\\|stegvisare\\\|steg-rad\\\|stegs static/index.html
- 2026-10-18T09:28:17Z exit=1 grep -n 0160:  logs/k.log

## SVITEN
- 2026-10-18T08:38:43Z  2248 passed, 1 skipped, 54 warnings in 1084.23s (0:18:04)
- 2026-10-18T08:56:57Z  2248 passed, 1 skipped, 54 warnings in 1084.23s (0:18:04)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
(inga)

## FORSLAG
1. Lägg `pdftotext`-fallback i e2e_prod.py eller en wrapper `scripts/pdf_text.py` som använder pypdf när binären saknas — flera flöden antar att pdftotext finns på PATH.
2. `tid_184.py` kan ta flaggan `--kall` som rensar fastighetscachen innan mätningen (via en ny `/api/eldstad/cache_rensa`); i dag är båda mätningarna varma pga 30 min TTL.
3. Höj `wait_for_function 15000` till 25–30 s i `_fyll_fasad_steg4` eller inför en inbyggd ett-försöks-retry — Norrtälje faller på 15 s både i 184 och 187.
