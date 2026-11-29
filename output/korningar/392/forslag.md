Nasta session: skriva rokror 125 mm for Contura 210 x2 (G2) och 200 mm for i10/i20 (G2) som ar entydiga ur session 391; 11 osakra G1 (110, 130, i1, i2, 510/556 TL Style) kan utredas med manuell komplettering eller mejlsvar fran Contura. Nytta: fler produkter far rokror-varde; risk: 110/130/i1/i2 har alternativt utv/inv-matt, bor diskuteras med Contura forst.
`skriv_rokror_392.py` har SELECT med `WHERE id = ANY(...)` + `NOT (specs ? 'rokror_diameter_mm')` — om samma id-lista koors igen ger den 0 rader (inte 37), vilket brytter antal-37-spararren. Nytta: idempotent; risk: ingen (bekraftbar via rowcount).
`output/korningar/392/aterstall.py` saknar --apply-flagga (bara dry-run). Nytta: ingen risk for oavsiktlig aterstallning; risk: om aterstallning blir nodvandig behovs ett nytt skript eller manuell SQL.
HEAD lokalt: `a714b3f40a422e3a49983e40ec79edd8bdac50cb`
origin/main: `a714b3f40a422e3a49983e40ec79edd8bdac50cb`
VPS: ej kontrollerad
