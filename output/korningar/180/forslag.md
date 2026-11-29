Avslöja att 0180 i eldstadsflödet är obsolet: om du vill behålla 422-regeln kan testet `test_okand_kommun_inga_falt_id_http_200` ändras till att asserta `422` + exakt text (eller ersättas av `tests/test_pilotkommuner_180.py::test_generate_0180_ger_422`). Behövs ett godkännande innan jag ändrar befintligt test.
`test_e2e_prod_kommun.py::test_alla_fem_koderna_gar_att_valja`: sänk väntvillkoret från `>10` till `>=5` (eller `>=6` inklusive placeholder) — oförändrad intention, bara en implementationsdetalj.
Alternativt: lägg filtret bara i frontend (behåll servern öppen för alla koder). Då försvinner behovet att ändra `test_etjanst.py` men servern blir "svag" säkerhetsmässigt (en klient som POST:ar direkt mot `/api/generate/eldstad` med 0180 får fortfarande handlingar).
--
HEAD lokalt : `5aa247c449f3d62309550aa64a88db93e02a74e4`
origin/main : `5aa247c449f3d62309550aa64a88db93e02a74e4`
VPS         : `83586f4` (session 177, oförändrad, ingen deploy)
