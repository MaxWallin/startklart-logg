# Kort granskning session 644

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-11-26T09:07:01Z exit=2 grep -n LM_CLIENT_ID\\\|RuntimeError /tmp/sk641_aadd9ec/startklart/utils/beteckning.py /tmp/sk641_aadd9ec/startklart/con
- 2026-11-26T09:07:46Z exit=1 python3 /Users/max/StartKlart/output/kartlaggning_641/gen641.py /tmp/sk641_7ed4ec6 /Users/max/StartKlart/output/kartlagg
- 2026-11-26T09:10:29Z exit=128 git -C /Users/max/StartKlart log --oneline 562c..HEAD -- startklart/generators/fasadritning.py
- 2026-11-26T09:14:38Z exit=1 lsof -iTCP:8041 -sTCP:LISTEN
- 2026-11-26T10:48:35Z exit=127 python -m pytest tests/test_fasad_befintlig_eldstad_642.py -x -q
- 2026-11-26T11:20:16Z exit=1 python3 /Users/max/StartKlart/output/korningar/642b/render.py
- 2026-11-26T11:39:24Z exit=1 git branch -d natt/2026-11-26
- 2026-11-26T13:49:06Z exit=1 python3 -m pytest tests/test_docs_storlek.py -q -rs

## SVITEN
- 2026-11-26T11:16:32Z  4370 passed, 10 skipped, 51 warnings in 1548.57s (0:25:48)
- 2026-11-26T11:17:47Z  4370 passed, 10 skipped, 51 warnings in 1548.57s (0:25:48)
- 2026-11-26T12:27:23Z  10 skipped (hel svit)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BAR — forkontroll: STOPP
## BAS — deploy: EJ KORD
## BAT — kontroll efter deploy: EJ KORD
## BAU — dokumenten: EJ KORD
## BAV — avslut

## FORSLAG
- test_steg3_355.py::test_klick_utanfor_inner_men_innanfor_ytter_snappar_till_inner faller: eldPlacement snappar till (6, 4.5) i stallet for (11.4, 4.5). Berors inte av 642b/640. Bor utredas separat; kan vara regression i Steg 3-klickhanteringen eller flaky Playwright. Verktyget `@_SKIP` triggade inte (servern var uppe under Fas A).
- Om testet visar sig vara flaky foreslas antingen stabilisering eller tillagg till STOPP-regelns vitlista i kommande deploy-spec.
- Deployet av 642b (fasadritning med eldstad+streckad rokkanal vid befintlig skorsten) och 640 (skordaren) far vanta till BAR passerar rent.
---
HEAD lokalt : ee7b7d90f87e2b762e0d92c33b7e3eaed96d5b2b
origin/main : ee7b7d90f87e2b762e0d92c33b7e3eaed96d5b2b
VPS         : fb740a0 (laste i forsta BAS-kommandot innan STOPP)
