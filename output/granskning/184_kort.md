# Kort granskning session 184

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-10-18T05:43:34Z exit=1 ssh root@89.167.47.25 cd /opt/startklart \&\& docker compose logs --since 10m web \| grep -c -E \"ERROR\|Traceback\"
- 2026-10-18T05:43:43Z exit=2 python3 scripts/e2e_prod.py --hjalp
- 2026-10-18T05:45:12Z exit=1 python3 scripts/e2e_prod.py --bas https://startklart.ai --kommun 0188 --ut output/e2e_prod_184/0188 --rokkanal befintlig
- 2026-10-18T05:50:46Z exit=1 bash -c which pdftotext\; which pdftoppm\; brew list poppler 2\>\&1 \| head -3\; ls /opt/homebrew/bin/pdftotext /usr/loc
- 2026-10-18T05:55:15Z exit=2 python3 scripts/e2e_172.py --hjalp
- 2026-10-18T06:08:23Z exit=1 lsof -ti:8000

## SVITEN
- 2026-10-18T05:35:07Z  2243 passed, 1 skipped, 54 warnings in 1065.46s (0:17:45)
- 2026-10-18T05:42:47Z  2243 passed, 1 skipped, 54 warnings in 1065.46s (0:17:45)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
(inga)

## FORSLAG
1. Lägg till en liten retry (max 2) i `scripts/e2e_prod.py` när `wait_for_function` för förhandsvisningen timeout:ar på 15 s — Norrtälje föll på första försöket men gick på andra.
2. Tidsmätningen för förvärm i produktion missvisas av 30-minuters TTL i `cache_fastighet`. Lägg till en `?cache=skip`-parameter i `/api/generate/eldstad` (bara i produktion med en liten token) för att kunna mäta ren icke-cachead tid vid deploy-kontroll.
3. `scripts/granska.py` listar `(inga)` under FALLNA KOMMANDON om listan är tom, men i dag räknas tidsstämplar inuti `sista`-raden (t.ex. docker compose warnings) som fall. Lägg en regex-filtrering så bara den första tidsstämpeln per fall-rad räknas.
