# Kort granskning session 667

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-11-27T14:39:14Z exit=127 python -m pytest tests/test_regelgaranti_434.py -x
- 2026-11-27T14:39:17Z exit=1 python3 -m pytest tests/test_regelgaranti_434.py -x
- 2026-11-27T14:41:06Z exit=1 python3 -m pytest tests/test_visa_skorsten_472.py::test_fasadsteget_las_rad_texter_oforandrade_i_js tests/test_not_under
- 2026-11-27T14:43:19Z exit=1 ls /tmp/startklart_svit.pid

## SVITEN
- 2026-11-27T15:03:33Z  10 skipped (hel svit)
- 2026-11-27T15:09:20Z  10 skipped (hel svit)
- 2026-11-27T15:09:31Z  10 skipped (hel svit)
- 2026-11-27T15:11:23Z  10 skipped (hel svit)
- 2026-11-27T15:12:02Z  10 skipped (hel svit)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
- Edit tests/test_visa_skorsten_472.py (HEAD)
  - gammal: assert 'Krav (BFS 2024:7 4 kap. 16 \\u00a7): minst ' in js
  - gammal: assert 'Skorstenens h\\u00f6jd \\u00f6ver taket ber\\u00e4knas enligt ' in js
  + ny: assert t['bfs_krav_befintlig'] and 'Krav (BFS 2024:7 4 kap. 16 \u00a7): minst ' in t['bfs_krav_befin

## BORTTAGNA ELLER SKIPPADE
- bash: bash scripts/k.sh git checkout -- . && bash scripts/k.sh rm /Users/max/StartKlart/startklart/rules/fasad_text.py /Users/

## STATUS PER BETECKNING
## BDO - patch
Status: OK
## BDP - kanda forekomster
Status: STOPP (hook blockerade regelfils-edit)
## BDQ - testrattningar
Status: OK (rattade testerna, bada grona i riktad korning)
## BDR - svit, bild och commit
Status: STOPP (sviten rod pga BDP-blockaden, rollback per spec steg 3)

## FORSLAG
1. Promptmallen for sessioner som rakar regelfilerna bor skriva ut
det hook-forvantade fil-id:t (`_kanda_forekomster`) i stallet for ett
session-id (`667-c2c-fasadtext`). Enda alternativet idag ar att andra
hooken eller formuleringen av godkannandet - och hooken ror vi inte.
2. 667-arbetet star redo att tas upp igen: `output/parkerat_666/667.patch`
+ de fyra nya filerna + testkopiorna (472/618) ligger kvar.
Nasta session behover bara (a) godkannande med radpar
`Regelandring godkand: _kanda_forekomster` och (b) appliceringen.
