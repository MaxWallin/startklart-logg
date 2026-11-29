Lägga till `--seed`/liknande i `scripts/skriv_rokror_384.py` så att `--apply` kan köras mot en lokal replika först (nytta: rowcount != 1 upptäcks före skarp körning; risk: lite overhead).
`atexit`-städning av `psycopg_pool.ConnectionPool` i `startklart.db` så att `PythonFinalizationError` inte dyker upp som "fallet kommando" när skriptet i övrigt lyckades.
Dokumentera i `docs/ref/produktregister_dop.md` att `kalla_falt.rokror_diameter_mm` numera kan vara `'Contura 2026-11-04'` utöver `anvisning`, `dop`, `modellnamn`.
HEAD lokalt: `b284aaea0cb921cfc967cc20bbb8d3089adcfccb`
origin/main: `b284aaea0cb921cfc967cc20bbb8d3089adcfccb`
VPS: ej kontrollerad.
