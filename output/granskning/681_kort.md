# Kort granskning session 681

## COMMITS
353c876 Ko 681: minifiering av static/js i Docker-bygget

## FALLNA KOMMANDON
- 2026-11-28T12:38:22Z exit=1 ls /Users/max/StartKlart/tests/test_minifiering_680.py

## SVITEN
- 2026-11-28T12:33:13Z  10 skipped (hel svit)
- 2026-11-28T12:33:50Z  10 skipped (hel svit)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
- Write tests/test_dockerfile_python_306.py (HEAD)
- Write tests/test_minifiering_680.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BFI - klassning
Status: OK
## BFJ - Dockerfile pa main
Status: OK

## FORSLAG
- Flera KALLKOD-tester (ex. test_kartlagg_kommuner, test_frontend_sektioner, test_regelgaranti_434) laser static/js med regex pa citattecken och variabel-satser som esbuild normaliserar. Dessa tester ar fortfarande gronna pa kallkod i repot nu, men nar nagon byter till ett bygge dar repot checkar in minifierad JS (t.ex. CI-steg) foller samma 78. En rost infor framtida minifierings-anvandningar: fluk-markera testerna som "lasar kallkod" via en pytest.mark.kallkod och hoppa over automatiskt om static/js uppvisar enradig minifiering. Men ingen akut atgard - minifieringen sker bara i Docker-bilden idag.
- test_paket_a_466.py::test_payload_oforandrad gor Playwright-arbete bara for att slutligen oppna eldstad.js och gora en strangsokning. Enklare testform: dra ut strangsokningen till en egen rent file-based test och skippa Playwright-boilerplaten.
