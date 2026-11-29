# Kort granskning session 565b

## COMMITS
dd48fae Planritning: mattexter utanfor, A-matt fritt (565b)

## FALLNA KOMMANDON
- 2026-11-19T08:39:02Z exit=127 python -c import startklart.generators.planritning_inomhus as m\; print\(\'OK\'\)
- 2026-11-19T08:39:28Z exit=1 python3 -m pytest tests/test_pdf_layout_370.py::test_pil_etikett_inom_inner -x --tb=short

## SVITEN
(inga)

## TESTANDRINGAR
- Edit tests/test_pdf_layout_370.py (HEAD)
  - gammal: assert hittade >= 1, (namn, bbs)
  + ny: assert _area < 0.02, (namn, p.get('label'), bb, _area)
- Edit tests/test_planritning_565.py (HEAD)
  + ny: assert ytter, info

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AKN — mattexter utanfor
Status: OK
## AKO — A-matt fritt
Status: OK
## AKP — tester
Status: OK
## AKQ — bilder, avslut
Status: OK

## FORSLAG
- A-matt-etikettens placering kan i vissa fall hamna inom
grona pil-etikettens buffer utanfor byggnaden; nuvarande faktor-loop
(1.0..3.0) losa det i dessa tre fall, men for extremt sma byggnader
kan det behovas mer utrymmes-detektering.
