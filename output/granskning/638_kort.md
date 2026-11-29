# Kort granskning session 638

## COMMITS
e973f4e 638 BAN: test for rivningens klassning
5858d39 638 BAM: rivningens klassning till servern (/api/rivning/klassificera)
e471808 638 BAL: facit for _rvRakna + fixture (84 kombinationer)

## FALLNA KOMMANDON
- 2026-11-25T19:44:09Z exit=2 grep -l rivning /Users/max/StartKlart/tests/
- 2026-11-25T19:54:13Z exit=127 python -m pytest tests/test_rivning_klass_638.py -x --tb=short

## SVITEN
- 2026-11-25T20:50:47Z  10 skipped (hel svit)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
- Write tests/test_rivning_klass_638.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BAL - facit
Status: OK
## BAM - klassificera
Status: OK
## BAN - SVIT RESULTAT
Status: AVVIKELSE (forvantat failed=0, fick failed=2)
## BAO - SAMLAT
Status: OK (commits + push gick; avvikelsen i BAN kvarstar).

## FORSLAG
1. Uppdatera `tests/test_rivning_avgift_228.py` och
`tests/test_rivning_bedomning_227.py` sa de letar efter avgift-
och classification-texter i `startklart/rules/rivning_klass.py`
i stallet, nu nar JS inte langre ager dem. Behover egen session
(spec 638 forbjod testandringar utanfor 638-filerna).
2. Overvag om `renderBedomning` fortfarande behover anropa bade
`/api/rivning/klassificera` och `/api/actions/resolve`.
Klassificera ger allt UI:t ritar lokalt; actions/resolve fyller
bara pa den lagrum-rika reason-texten. En route som returnerar
bada hade varit enklare.
3. Fortsatt Skydd del C med `_rvAvstand` (eldstad.js:1346-1410) och
fasadsteget (eldstad.js:410/2686) i kommande sessioner.
