# Kort granskning session 582

## COMMITS
0b24f7c Tester via genomforingssteget, stegmatarens etiketter pa mobil (582)

## FALLNA KOMMANDON
- 2026-11-21T13:12:44Z exit=1 python3 -m pytest tests/test_cacheversion_519.py tests/test_rattning_425.py tests/test_skorsten_nock_475.py tests/test_g

## SVITEN
- 2026-11-21T13:53:54Z  11 skipped (hel svit)
- 2026-11-21T13:54:17Z  11 skipped (hel svit)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
- Edit tests/test_genomforing_steg_577.py (HEAD)
  - gammal: assert etik == [1, 2, 3, 4, 5], etik
  + ny: assert etik == [1, 2, 3, 4, 5, 6], etik
- Edit tests/test_genomforing_steg_577.py (HEAD)
  + ny: assert res['scrollWidth'] <= 375, res

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## APR — andring
Status: OK
## APS — tester, avslut
Status: AVVIKELSE (20 fel i full svit; forvantat 0; se nedan). Riktade filer OK.

## FORSLAG
- Flera av Fas A-fallen (test_c3_* , test_kh_c6_*) handlar om att fasadsektionen eller KH-sektionen inte syns via `eldWizStep(2)`-shortcut. Efter att fasad-flytten i 580/581 flyttats runt kan dessa behova gå samma vag som 475: ga via `eldWizStep('g') -> eldStep3gNext` istallet for att forsoka ta sig till fasadpanelen direkt. Egen session for att nollstalla test_frontend_eldstad_behavior.py.
- test_pilot_synlig_*: texten pa pilot-bannern har andrats sedan testet skrevs — testet jamfor exakt mot gammal text. Uppdatera testets forvantade strang att matcha dagens kopia i index.html.
- test_max_handlingar_tom_localstorage: `#eld-montor-namn` finns men ar inte visible — formodligen fordi kundfloden flyttar montor-faltet. Egen session for att strukturera testet mot nya layouten.
- test_playwright_nvi_rad_fylls_med_taktackningen_dator kan vara flaky under fas B-parallellismen (gw2 vs gw0/1). Overvag att markera 475 som `pytest.mark.serial` eller lagga den i samma special-dela som 476 (`test_samtidighet_476`) som kors utan xdist.
- test_iphone_steg5_via_riktigt_flode / test_dator_steg5_via_riktigt_flode tar time out pa `#eldp4f.active`. Troligen samma orsak som 475-tester: flode via 'g'-steget saknas eller behover anpassas. Lagg i en egen session.
HEAD lokalt (main): 0b24f7c46d4740aef2a6ff3ee0ec1a1d286e9e95
origin/main (efter push): 0b24f7c46d4740aef2a6ff3ee0ec1a1d286e9e95
SAMLAT: STOPP
