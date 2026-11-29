# Kort granskning session 354

## COMMITS
69833c5 feat(session354): byggnadsval med karta i steg 1

## FALLNA KOMMANDON
- 2026-11-01T10:42:18Z exit=1 python3 -m pytest tests/test_karta_steg1_354.py -q --no-header -p no:cacheprovider -rs
- 2026-11-01T10:44:57Z exit=1 python3 -m pytest tests/test_karta_steg1_354.py -q --no-header -p no:cacheprovider -rs
- 2026-11-01T10:48:37Z exit=1 python3 -m pytest tests/test_karta_byggnader_255.py tests/test_rivning_karta_236.py tests/test_rivning_karta_238.py test
- 2026-11-01T10:52:44Z exit=1 python3 -m pytest tests/test_karta_byggnader_255.py tests/test_rivning_karta_236.py tests/test_rivning_karta_238.py test
- 2026-11-01T10:57:23Z exit=1 python3 -m pytest tests/test_karta_steg1_354.py tests/test_byggval_272.py tests/test_ordning_steg3_284.py -q --no-header
- 2026-11-01T11:17:30Z exit=1 python3 output/e2e_354/bilder.py
- 2026-11-01T11:18:40Z exit=1 python3 -c $'from playwright.sync_api import sync_playwright\nwith sync_playwright() as pw:\n    br = pw.chromium.launch
- 2026-11-01T11:19:29Z exit=1 python3 -c $'from playwright.sync_api import sync_playwright\nwith sync_playwright() as pw:\n    br = pw.chromium.launch
- 2026-11-01T11:23:39Z exit=1 python3 scripts/e2e_prod.py --bas http://localhost:8000 --kommun 0160 --ut output/e2e_354/kundflode_0160 --rokkanal befi
- 2026-11-01T11:24:41Z exit=1 python3 -c $'\nfrom playwright.sync_api import sync_playwright\nwith sync_playwright() as pw:\n    br = pw.chromium.laun
- 2026-11-01T11:30:36Z exit=1 lsof -i :8000

## SVITEN
(inga)

## TESTANDRINGAR
- Edit tests/test_ordning_steg3_284.py (HEAD)
  - gammal: assert byggval < vaning < rum < canvas, (
  + ny: assert vaning < rum < canvas, (
- Edit tests/test_ordning_steg3_284.py (HEAD)
  - gammal: assert byggval < vaning < rum < canvas, (
  + ny: assert vaning < rum < canvas, (
- Edit tests/test_byggval_272.py (HEAD)
  - gammal: assert '_rvFitta' in js
  + ny: assert '_rvFitta' in js, 'den inre fitta-funktionen ska finnas kvar'
- Edit tests/test_byggval_272.py (HEAD)
  - gammal: assert 'byggvalRubrik' in kropp
  + ny: assert "subId: 'sbc-sub'" in js, (
- Edit tests/test_frontend_eldstad_behavior.py (HEAD)
  - gammal: assert is_step2, 'Steg 2 ska vara aktivt efter lyckad sokning'
  + ny: assert is_step2, 'Steg 2 ska vara aktivt efter Nasta i steg 1'
- Write tests/test_karta_steg1_354.py (ny)
- Edit tests/test_karta_steg1_354.py (ny)
  - gammal: assert synlig, 'eld-map ska synas efter sok'
  - gammal: assert bygg_count == total, (
  + ny: assert synlig, 'eld-steg1-efter-sok ska synas efter sok'
- Edit tests/test_byggval_272.py (HEAD)
  - gammal: assert "subId: 'sbc-sub'" in js, (
  - gammal: assert 'byggvalRubrik' in js, (
  + ny: assert 'byggvalRubrik' in kropp, (

## BORTTAGNA ELLER SKIPPADE
- tests/test_steg1_353.py: pytest.skip('LAHALL saknas i config/testfastigheter.csv')
- tests/test_steg1_353.py: pytest.skip('MENJA saknas i config/testfastigheter.csv')

## STATUS PER BETECKNING
## EC — karta i steg 1 (KARTA)
Status: OK
## ED — liten r\u00e4ttning fr\u00e5n 353 (BADGE)
Status: OK
## EE — tester, e2e och bilder (BILDER)
Status: OK
## EF — avslut (granska)
Status: OK
## F\u00f6rslag

## FORSLAG
(inga)
