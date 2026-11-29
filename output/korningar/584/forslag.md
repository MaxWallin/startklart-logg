Flakyhet i test_etiketter_overlapp_362::test_iphone_oinzoomat_mitt_ingen_overlap aterkommer. Egen session for att hitta grundorsaken (viewport/timing/zoomniva) eller markera testet `pytest.mark.flaky(reruns=1)` om Playwright-pluginet stodjer det, alternativt lagga det i en seriell dela som test_samtidighet_476.
582 Forslag 1 (`svit.sh` ska alltid stoppa och starta om servern med rena env fore Fas A) kvarstar. 583 tog hand om 17 frontend-fail som orsakades av att svit.sh korde Fas A mot KUNDFLODE=1. Denna svit var tvungen att stoppa servern innan svit-start; detta borde ske inuti svit.sh.
test_mejl_kund_541_playwright.py::test_iphone_sista_steget_knapp_syns och ovriga tester i filen manipulerar DOM direkt (`#eldp4`.className=active, `#eld-zip-link.classList.remove('hidden')`) istallet for att driva flodet. Efter denna session finns `_driv_till_steg5` som driver riktigt flode \u2014 overvag att migrera de andra testerna till samma hjalpfunktion.
HEAD lokalt (main): f90089d4ef52566b4db2d163161a2a0b5d675576
origin/main (efter push): f90089d4ef52566b4db2d163161a2a0b5d675576
SAMLAT: STOPP
