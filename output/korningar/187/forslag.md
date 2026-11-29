Lägg `pdftotext`-fallback i e2e_prod.py eller en wrapper `scripts/pdf_text.py` som använder pypdf när binären saknas — flera flöden antar att pdftotext finns på PATH.
`tid_184.py` kan ta flaggan `--kall` som rensar fastighetscachen innan mätningen (via en ny `/api/eldstad/cache_rensa`); i dag är båda mätningarna varma pga 30 min TTL.
Höj `wait_for_function 15000` till 25–30 s i `_fyll_fasad_steg4` eller inför en inbyggd ett-försöks-retry — Norrtälje faller på 15 s både i 184 och 187.
