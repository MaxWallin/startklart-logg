# Kort granskning session 749b

## COMMITS
fac9d6c Ko 749: Fas B efter kartlaggningens komplettering (0184, 0183, 0139) + cacheversion 20261202a

## FALLNA KOMMANDON
- 2026-12-02T19:36:30Z exit=2 grep -rln \?v=20261128a /Users/max/StartKlart/static/ /Users/max/StartKlart/templates/
- 2026-12-02T20:07:02Z exit=1 tail -3 /tmp/svit_749c.log.fasB1
- 2026-12-02T20:09:30Z exit=1 tail -5 /tmp/svit_749c.log.fasB1
- 2026-12-02T20:14:58Z exit=2 grep -l test_fasad_forhandsvisning_463\\\|fasad_forhandsvisning /Users/max/StartKlart/docs/ /Users/max/StartKlart/script
- 2026-12-02T20:15:28Z exit=4 env SVIT_FILER=tests/test_fasad_forhandsvisning_463.py bash scripts/svit.sh 749d

## SVITEN
- 2026-12-02T20:14:18Z  21 skipped (hel svit)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BMV - cacheversion och commit
Status: OK

## FORSLAG
Till Max, i prioritetsordning:
1. **`test_fasad_forhandsvisning_463::test_nytt_varde_triggar_ny_begaran` flakyt**: Failade i sviten, passerade i re-run. Timing-problem: inputet dispatchas men `/api/eldstad/fasad_forhandsvisning`-xhrn fangas ibland med gammalt taklutning (27 i stallet for 35) - sannolikt reglagets `oninput` som throttlas eller xhrn som racar med nya dispatchet. Overvag att antingen (a) lagga testet pa scripts/svit_kundflode.txt-listan eller motsvarande "kand instabil"-forteckning sa svit.sh kor det seriellt, eller (b) harda testet: vanta pa att xhrn startat *efter* inputevent-dispatchet (t.ex. page.wait_for_request med url-pattern och post-data innehaller taklutning_grader=35).
2. **Fas B2 (samtidighet) kor 2 tester som FAS B1 kor 74 tester paralleltt**: Fas B2 anvander xdist=nej pga instabilitet med test_skorsten_nock_475. Om 475 inte langre ar instabil kan Fas B konsolideras.
3. **Cacheversion rutin saknar automatik**: Varje gang static/js eller static/css far commit maste `?v=` i static/index.html bumpas manuellt - tests/test_cacheversion_519.py falller annars. Session 748 missade detta, 749b atgardade. Overvag en pre-commit hook som bumpar `?v=YYYYMMDDa` till dagens datum nar nagon fil i static/js eller static/css ar staged.
