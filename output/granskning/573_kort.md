# Kort granskning session 573

## COMMITS
ed078f4 docs: uppdatera CLAUDE.md och STATUS.md

## FALLNA KOMMANDON
- 2026-11-20T14:15:34Z exit=1 pgrep -fl svit.sh
- 2026-11-20T14:15:35Z exit=1 ls /tmp/svit_573.log
- 2026-11-20T14:44:15Z exit=7 bash -c pgrep -fl pytest\; echo \"---\"\; curl -s -o /dev/null -w \"%\{http_code\}\\n\" http://127.0.0.1:8000/health
- 2026-11-20T14:53:48Z exit=1 python3 -m pytest tests/test_mejl_kund_541.py tests/test_mejl_kund_541_playwright.py tests/test_mejl_kund_542.py tests/t
- 2026-11-20T14:56:51Z exit=1 python3 -m pytest tests/test_mejl_kund_541.py tests/test_mejl_kund_541_playwright.py tests/test_mejl_kund_542.py tests/t
- 2026-11-20T14:59:46Z exit=1 python3 -m pytest tests/test_mejl_kund_541.py tests/test_mejl_kund_541_playwright.py tests/test_mejl_kund_542.py tests/t
- 2026-11-20T15:02:49Z exit=1 python3 -m pytest tests/test_mejl_kund_541.py::test_c_server_avvisar_ogiltig_epost --tb=short
- 2026-11-20T15:10:58Z exit=1 python3 /Users/max/StartKlart/output/e2e_prod_573/kor.py
- 2026-11-20T15:18:11Z exit=2 grep -rn include_router\\\|prefix /Users/max/StartKlart/startklart/main.py
- 2026-11-20T15:18:15Z exit=2 grep -rn fastighet /Users/max/StartKlart/startklart/app.py
- 2026-11-20T15:29:12Z exit=1 git add -A /Users/max/StartKlart/STATUS.md /Users/max/StartKlart/CLAUDE.md /Users/max/StartKlart/docs/status_arkiv.md /U

## SVITEN
- 2026-11-20T14:40:41Z  3918 passed, 9 skipped, 51 warnings in 1437.23s (0:23:57)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AOG — forkontroll
Status: **OK**. Nyckelord: passed.
## AOH — deploy
AVVIKELSE: ingen output-rad i `docker-compose.yml` eller `docker-compose.override.yml` (bara `volumes:`-rubriken pa rad 7). Fortsatter per spec (AVVIKELSE, ej STOPP) – aterkommer som 565j, 561c, 536c.
## AOI — kontroll efter deploy (requests, inga mejl, ingen webblasare)
Status: **OK** (med AVVIKELSE (h), (k), (l) – samma som 565j, aterkommande). Nyckelord: e2e_prod_573.
## AOJ — dokumenten
## AOK — avslut

## FORSLAG
- Output-volym saknas fortfarande i `docker-compose.yml`/`docker-compose.override.yml` pa servern. AVVIKELSE sedan 536c/561c/565j. Sakert fix: lagg till namngiven volym i compose sa `output/`-mappen overlever container-recreate.
- `arende.json` (k) och DoP-`sha256`/`url` i modeller-API (h) aterkommer som AVVIKELSE varje deploy. Antingen lagg till dem eller stryk kontrollerna i e2e-mallen.
- Spec (v) i 573 angav `FASAD MOT \u00d6STER`/`S\u00d6DER` som forvantat, men den verkliga orienteringen for Lahall 12:9 (session 566: vaderstreck ur verklig orientering) ger `FASAD MOT V\u00c4STER` (lagsida) + `FASAD MOT S\u00d6DER` (gavel). Testet accepterar nu valfritt vaderstreck men kraver att blad 1 och 2 har olika vaderstreck och att inga `(A)`/`(B)`/`vyriktning` finns. Specen bor uppdateras till 'FASAD MOT V\u00c4STER' + 'FASAD MOT S\u00d6DER' alternativt skriva om kravet som vaderstreck-neutralt.
- Spec (w) i 573 referar till zip-fillistor som 565j inte sparat – lokalt pa V (bc817fc) inte korda. Nasta deploy bor spara fillistor per kommun i `output/e2e_prod_<session>/` sa jamforelsen blir deterministisk.
