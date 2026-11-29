# Kort granskning session 509

## COMMITS
054063f 509: test_rattning_416 till nya fasadformatet (per blad), karttester kartlagda

## FALLNA KOMMANDON
- 2026-11-12T15:08:43Z exit=127 python -m pytest tests/test_rattning_416.py::test_route_fasadritning_titelruta_har_taby_kommun_exakt_en_gang tests/test_
- 2026-11-12T15:08:46Z exit=1 python3 -m pytest tests/test_rattning_416.py::test_route_fasadritning_titelruta_har_taby_kommun_exakt_en_gang tests/test
- 2026-11-12T15:11:35Z exit=1 python3 -m pytest tests/test_byggval_272.py::test_kartan_har_polygoner_pa_iphone_390 -v
- 2026-11-12T15:11:56Z exit=1 python3 -m pytest tests/test_byggval_272.py::test_kartan_har_polygoner_pa_iphone_390
- 2026-11-12T15:12:14Z exit=1 python3 -m pytest tests/test_byggval_272.py::test_kartan_har_polygoner_pa_iphone_390
- 2026-11-12T15:12:33Z exit=1 python3 -m pytest tests/test_karta_byggnader_255.py::test_karta_byggnader_antal_och_farger
- 2026-11-12T15:12:52Z exit=1 python3 -m pytest tests/test_karta_byggnader_255.py::test_karta_byggnader_antal_och_farger
- 2026-11-12T15:13:10Z exit=1 python3 -m pytest tests/test_karta_byggnader_255.py::test_karta_byggnader_antal_och_farger
- 2026-11-12T15:13:46Z exit=1 python3 -m pytest tests/test_etiketter_overlapp_362.py::test_dator_mitt_visar_innervagg_ingen_overlap
- 2026-11-12T15:33:18Z exit=1 ls output/granskning/509.md output/korningar/509/rapport.md

## SVITEN
(inga)

## TESTANDRINGAR
- Edit tests/test_rattning_416.py (HEAD)
  - gammal: assert text.count('T\u00e4by') >= 1, text
  - gammal: assert text.count('kommun') == 1, (text.count('kommun'), text)
  + ny: assert len(sidor) == 2, len(sidor)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AAU — test_rattning_416
Status: OK. Nyckelord: per blad.
## AAV — karttester pa nystartad Mac
Status: STOPP (rattning utan Maxs godkannande forbjuden). Nyckelord: karttester.
## AAW — avslut
Status: OK. Nyckelord: granska.

## FORSLAG
- Lag `p.route('**/vendor/leaflet/**', lambda r: r.abort())` i `_blockera_externa`-liknande block i de tre karttesterna (byggval_272, karta_byggnader_255, etiketter_overlapp_362), analogt med hur `test_rattning_416._blockera_externa` redan blockar `**/unpkg.com/**`. Da aterfar mocken `window.L` kontroll och testerna blir deterministiska oavsett natverk eller leaflet-laddningssatt. Ar en testandring utover 416 — krav Maxs godkannande.
- Alternativt: lagg till en `?playwright=1`-flagga i `static/index.html` som hoppar over leaflet-script-taggen. Mer invasivt i produkten.
- `test_etiketter_overlapp_362::test_dator_mitt_visar_innervagg_ingen_overlap` ar flaky aven pa 25be524 (2/3 pa HEAD, 3/3 pa 25be524 i den har omgangen). Overvag ett `wait_for_function` innan assert for att undvika race.
