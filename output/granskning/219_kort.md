# Kort granskning session 219

## COMMITS
e9f6061 feat(session219): dolj stosledtext vid forifyllning + text ur kalla

## FALLNA KOMMANDON
- 2026-10-20T10:19:49Z exit=1 python3 -m pytest tests/ -q
- 2026-10-20T10:52:20Z exit=1 python3 -m pytest tests/test_frontend_sektioner.py::test_cache_busting_js_har_version tests/test_handlingar_spinner_kund
- 2026-10-20T10:53:59Z exit=1 python3 -m pytest tests/test_knapp_efter_utskick.py::test_andrad_kundinfo_aktiverar_knappen -v
- 2026-10-20T11:00:06Z exit=1 python3 -m pytest tests/test_docs_storlek.py -q
- 2026-10-20T11:01:00Z exit=1 lsof -i :8000

## SVITEN
- 2026-10-20T10:19:49Z  1 skipped (hel svit)

## TESTANDRINGAR
- Edit tests/test_rokror_forifyllning_211.py (HEAD)
  - gammal: assert txt == 'R\u00f6kr\u00f6rsdiameter 150 mm (tillverkarens uppgift)', txt
  + ny: assert txt == 'R\u00f6kr\u00f6rsdiameter 150 mm (enligt installationsanvisningen)', txt
- Write tests/test_stosledtext_219.py (ny)
- Edit tests/test_stosledtext_219.py (ny)
  + ny: assert txt == 'R\u00f6kr\u00f6rsdiameter 150 mm (enligt installationsanvisningen)', txt
- Edit tests/test_stosledtext_219.py (ny)
  + ny: assert _hint_dold(p), 'ingen stos-ledtext for 510 Style'

## BORTTAGNA ELLER SKIPPADE
- bash: bash scripts/k.sh sed -i.bak 's|R\\\\u00f6kr\\\\u00f6rsdiameter 150 mm (tillverkarens uppgift)|R\\\\u00f6kr\\\\u00f6rsdi

## STATUS PER BETECKNING
## KO — baslinje
## KP — andring
## KQ — kontroll
## KR — avslut
AVVIKELSE: `test_andrad_kundinfo_aktiverar_knappen` instabil (Playwright-flaky, samma monster som 116/209/211/212/214/216/217/218); passerade pa andra omkorningen.

## FORSLAG
1. Hooken `_tillatna_tester` tolkar hela raden efter `:` som ETT entry nar det inte finns komma — en parentes efter filnamnet (`tests/x.py (bara ...)`) fastnar daarmed i entry-namnet och `rel in tillatna` matchar inte. Overvag att tolka forsta ordet (whitespace-separerat) per entry.
2. `tests/test_knapp_efter_utskick.py::test_andrad_kundinfo_aktiverar_knappen` ar flaky i 8+ sessioner i rad — byt `wait_until='networkidle'` till `'load'` + explicit `wait_for_function`, eller flytta till TestClient-driven variant.
3. Nasta deploy till prod bor samla sessionerna 214/217/218/219: 219 ar enbart UI (ingen DB), 214 ar ren data (redan deployad logik), 217/218 ar skript (ingen produktionspaverkan).
HEAD lokalt: `e9f6061f4e8632784f961cac0ca669636e25f0e1`
origin/main: `e9f6061f4e8632784f961cac0ca669636e25f0e1`
VPS: ej kontrollerad.
