# Kort granskning session 180

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-10-17T17:26:42Z exit=1 ps -p 26710 -o %cpu\,%mem\,etime\,cmd
- 2026-10-17T17:30:08Z exit=1 pgrep -P 26710
- 2026-10-17T17:31:00Z exit=1 python3 -m pytest tests/test_etjanst.py -v
- 2026-10-17T17:49:28Z exit=1 wc -l /private/tmp/claude-501/-Users-max-StartKlart/04120deb-212f-48b9-93fd-89a8d683e7e8/tasks/bp8iej8yt.output
- 2026-10-17T17:49:39Z exit=1 python3 -m pytest tests/test_e2e_prod_kommun.py::test_alla_fem_koderna_gar_att_valja -v
- 2026-10-17T17:51:04Z exit=1 lsof -i :8000

## SVITEN
- 2026-10-17T17:30:05Z  2237 passed, 1 skipped, 54 warnings in 1029.68s (0:17:09)
- 2026-10-17T17:49:28Z  1 skipped (hel svit)

## TESTANDRINGAR
- Write tests/test_pilotkommuner_180.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
(inga)

## FORSLAG
1. Avslöja att 0180 i eldstadsflödet är obsolet: om du vill behålla 422-regeln kan testet `test_okand_kommun_inga_falt_id_http_200` ändras till att asserta `422` + exakt text (eller ersättas av `tests/test_pilotkommuner_180.py::test_generate_0180_ger_422`). Behövs ett godkännande innan jag ändrar befintligt test.
2. `test_e2e_prod_kommun.py::test_alla_fem_koderna_gar_att_valja`: sänk väntvillkoret från `>10` till `>=5` (eller `>=6` inklusive placeholder) — oförändrad intention, bara en implementationsdetalj.
3. Alternativt: lägg filtret bara i frontend (behåll servern öppen för alla koder). Då försvinner behovet att ändra `test_etjanst.py` men servern blir "svag" säkerhetsmässigt (en klient som POST:ar direkt mot `/api/generate/eldstad` med 0180 får fortfarande handlingar).
---
HEAD lokalt : `5aa247c449f3d62309550aa64a88db93e02a74e4`
origin/main : `5aa247c449f3d62309550aa64a88db93e02a74e4`
VPS         : `83586f4` (session 177, oförändrad, ingen deploy)
