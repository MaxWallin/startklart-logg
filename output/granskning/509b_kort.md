# Kort granskning session 509b

## COMMITS
29f333a 509b: blockera /static/vendor/leaflet i karttester sa window.L-mock galler

## FALLNA KOMMANDON
- 2026-11-12T16:08:05Z exit=127 python -m pytest tests/test_byggval_272.py --no-header -q
- 2026-11-12T16:11:45Z exit=1 python3 -m pytest tests/test_etiketter_overlapp_362.py --no-header -q
- 2026-11-12T16:16:19Z exit=1 git -C /Users/max/StartKlart add tests/test_byggval_272.py tests/test_karta_byggnader_255.py STATUS.md docs/status_arkiv

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AAX — ändring och test
## AAY — avslut

## FORSLAG
- 272 och 255 är nu robusta mot vendor-Leaflet. 362 kvarstår instabil även efter denna ändring (1/3 failed i AAX run 2) — samma flakiness som noterades i 509 AAV ("instabil aven fore 506"). Det kan vara värt en egen session att utreda `test_iphone_inzoomat_vast_visar_innervagg`:s intermittens isolerat.
- `tests/test_etiketter_overlapp_362.py` har ingen `window.L`-mock och berörs inte av Leaflet-bytet; dess instabilitet ligger någon annanstans (troligen etikett-/layoutrelaterad timing vid iPhone-viewport). Rotorsak bör sökas i etikettlogiken, inte i vendor-laddningen.
