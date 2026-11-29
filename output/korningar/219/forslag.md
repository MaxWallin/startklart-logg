Hooken `_tillatna_tester` tolkar hela raden efter `:` som ETT entry nar det inte finns komma — en parentes efter filnamnet (`tests/x.py (bara ...)`) fastnar daarmed i entry-namnet och `rel in tillatna` matchar inte. Overvag att tolka forsta ordet (whitespace-separerat) per entry.
`tests/test_knapp_efter_utskick.py::test_andrad_kundinfo_aktiverar_knappen` ar flaky i 8+ sessioner i rad — byt `wait_until='networkidle'` till `'load'` + explicit `wait_for_function`, eller flytta till TestClient-driven variant.
Nasta deploy till prod bor samla sessionerna 214/217/218/219: 219 ar enbart UI (ingen DB), 214 ar ren data (redan deployad logik), 217/218 ar skript (ingen produktionspaverkan).
HEAD lokalt: `e9f6061f4e8632784f961cac0ca669636e25f0e1`
origin/main: `e9f6061f4e8632784f961cac0ca669636e25f0e1`
VPS: ej kontrollerad.
