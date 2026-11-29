# Kort granskning session 584

## COMMITS
f90089d Svitfel efter genomforingssteget, del 2 (584)

## FALLNA KOMMANDON
- 2026-11-21T14:53:19Z exit=1 ls /Users/max/StartKlart/vack_neon.py
- 2026-11-21T14:53:58Z exit=127 python scripts/vack_neon.py
- 2026-11-21T14:54:17Z exit=1 bash /Users/max/StartKlart/scripts/server.sh pid
- 2026-11-21T14:54:27Z exit=1 python3 -m pytest tests/test_mejl_kund_541_playwright.py tests/test_skorsten_nock_475.py -v --no-header
- 2026-11-21T15:33:43Z exit=2 grep -l test_iphone_oinzoomat_mitt_ingen_overlap /Users/max/StartKlart/tests/
- 2026-11-21T15:38:55Z exit=1 git add tests/test_mejl_kund_541_playwright.py output/korningar/584/rapport.md

## SVITEN
- 2026-11-21T15:33:27Z  9 skipped (hel svit)
- 2026-11-21T15:33:35Z  9 skipped (hel svit)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## APV \u2014 orsak och andring
Status: OK
## APW \u2014 tester, hel svit, avslut
Status: AVVIKELSE (1 fail; forvantat 0; test_etiketter_overlapp_362 \u2014 flaky enligt specen).

## FORSLAG
- Flakyhet i test_etiketter_overlapp_362::test_iphone_oinzoomat_mitt_ingen_overlap aterkommer. Egen session for att hitta grundorsaken (viewport/timing/zoomniva) eller markera testet `pytest.mark.flaky(reruns=1)` om Playwright-pluginet stodjer det, alternativt lagga det i en seriell dela som test_samtidighet_476.
- 582 Forslag 1 (`svit.sh` ska alltid stoppa och starta om servern med rena env fore Fas A) kvarstar. 583 tog hand om 17 frontend-fail som orsakades av att svit.sh korde Fas A mot KUNDFLODE=1. Denna svit var tvungen att stoppa servern innan svit-start; detta borde ske inuti svit.sh.
- test_mejl_kund_541_playwright.py::test_iphone_sista_steget_knapp_syns och ovriga tester i filen manipulerar DOM direkt (`#eldp4`.className=active, `#eld-zip-link.classList.remove('hidden')`) istallet for att driva flodet. Efter denna session finns `_driv_till_steg5` som driver riktigt flode \u2014 overvag att migrera de andra testerna till samma hjalpfunktion.
HEAD lokalt (main): f90089d4ef52566b4db2d163161a2a0b5d675576
origin/main (efter push): f90089d4ef52566b4db2d163161a2a0b5d675576
SAMLAT: STOPP
