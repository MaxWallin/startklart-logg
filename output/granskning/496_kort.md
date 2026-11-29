# Kort granskning session 496

## COMMITS
ab22cc1 samma cc i fasadsteg som i PDF + not for skorsten under nock (session 496)

## FALLNA KOMMANDON
- 2026-11-11T15:26:27Z exit=127 python -c from startklart.routes.eldstad import _klampa_placement_till_inre\; print\(\'ok\'\)
- 2026-11-11T15:27:40Z exit=1 python3 -m pytest tests/test_cc_samma_ui_pdf_496.py -x -v

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_cc_samma_ui_pdf_496.py (ny)
- Write tests/test_not_under_nock_496.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## YP — samma cc i fasadsteget och PDF:en
Status: OK.
## YQ — skorsten under nock: etikett + Not 1
Status: OK.
## YR — avslut
Status: OK.

## FORSLAG
- Testet `test_cc_samma_...nara_vaggen_...` anvander lokala koordinater (10.34, 1.71) som ar funna via Python-scan mot LAHALL 12:9. Om polygonen nagon gang byts maste placeringen las om; ett test som skannar polygonens exteriors inre-bbox efter en sakert klampbar punkt skulle vara mer robust.
- `_klampa_placement_till_inre` lever i `startklart/routes/eldstad.py`. Om fler routes framover ska klampa (t.ex. en ny API) ar en enklare flytt till `startklart/rules/placering_zoner.py` (dar alla koordinattransformationer redan bor) rimlig.
