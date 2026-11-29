# Kort granskning session 639

## COMMITS
fb740a0 docs: uppdatera CLAUDE.md och STATUS.md
402a4cd Tester 227/228 foljer rivningsreglerna till servern (638b)
e973f4e 638 BAN: test for rivningens klassning
5858d39 638 BAM: rivningens klassning till servern (/api/rivning/klassificera)
e471808 638 BAL: facit for _rvRakna + fixture (84 kombinationer)
0299511 Skordare 637b: ett lankhopp
a73f437 Skordare 637: 11/11 + bilagerubriker

## FALLNA KOMMANDON
- 2026-11-25T18:57:47Z exit=1 git add scripts/skordare_290/sok.py scripts/skordare_290/kor.py scripts/skordare_290/kalibrera.py tests/test_skordare_62
- 2026-11-25T18:58:02Z exit=1 git add scripts/skordare_290/sok.py scripts/skordare_290/kor.py scripts/skordare_290/kalibrera.py tests/test_skordare_62
- 2026-11-25T19:44:09Z exit=2 grep -l rivning /Users/max/StartKlart/tests/
- 2026-11-25T19:54:13Z exit=127 python -m pytest tests/test_rivning_klass_638.py -x --tb=short
- 2026-11-25T21:21:33Z exit=127 python scripts/vack_neon.py
- 2026-11-25T21:21:41Z exit=1 python3 -m pytest tests/test_rivning_avgift_228.py tests/test_rivning_bedomning_227.py tests/test_rivning_klass_638.py
- 2026-11-26T00:03:45Z exit=1 python3 /Users/max/StartKlart/scripts/skordare_290/sok_ostersund.py
- 2026-11-26T00:07:00Z exit=1 python3 /Users/max/StartKlart/scripts/skordare_290/sok_ostersund.py
- 2026-11-26T00:07:23Z exit=1 python3 -m pytest /Users/max/StartKlart/tests/test_skordare_621.py -q
- 2026-11-26T00:43:42Z exit=1 git add scripts/skordare_290/sok.py scripts/skordare_290/kor.py scripts/skordare_290/sok_ostersund.py tests/test_skordar
- 2026-11-26T00:43:46Z exit=1 git add scripts/skordare_290/sok.py scripts/skordare_290/kor.py scripts/skordare_290/sok_ostersund.py tests/test_skordar
- 2026-11-26T00:43:51Z exit=141 git log --diff-filter=A --name-only --pretty=format: 0299511
- 2026-11-26T07:38:32Z exit=1 lsof -ti:8000 -sTCP:LISTEN
- 2026-11-26T08:44:02Z exit=1 python3 -c import urllib.request\,ssl\,json\; r=urllib.request.urlopen\(\'https://startklart.se/health\'\, timeout=10\)\
- 2026-11-26T08:46:48Z exit=1 python3 /Users/max/StartKlart/output/e2e_prod_639/kor_ar_as.py
- 2026-11-26T08:55:11Z exit=1 python3 -m pytest tests/test_docs_storlek.py -q

## SVITEN
- 2026-11-25T20:50:47Z  10 skipped (hel svit)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
(inga)

## FORSLAG
(inga)
