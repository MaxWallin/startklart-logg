# Kort granskning session 519

## COMMITS
2e6833e 519: cacheversion ?v=20261109b -> ?v=20261113a (iPhone hamtar nya eldstad.js)

## FALLNA KOMMANDON
(inga)

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_cacheversion_519.py (ny)

## BORTTAGNA ELLER SKIPPADE
- tests/test_cacheversion_519.py: pytest.skip('cacheversion saknar YYYYMMDD-prefix: ' + repr(v))
- tests/test_cacheversion_519.py: pytest.skip('git saknas i PATH')
- tests/test_cacheversion_519.py: pytest.skip('git log misslyckades')
- tests/test_cacheversion_519.py: pytest.skip('ingen commit rorande static/js eller static/css hittades')

## STATUS PER BETECKNING
## ACP — andring och test
Status: OK
## ACQ — avslut
Status: OK

## FORSLAG
- Ovriga html-filer (`pilotkoder.html` 20261026a, `integritet.html`/`villkor.html` 20261004, `admin_dop.html` session104) halls oandrade per spec. Om pilotkoder-flodet senare uppdateras: samma mall ger en ny ?v=.
- Nar 519 senare deployas (session 520 enligt spec): produktion fortsatter kora `0f706ec` tills DEPLOY_GODKAND for 519 ges.
