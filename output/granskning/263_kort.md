# Kort granskning session 263

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-10-24T09:42:15Z exit=141 git log --oneline --all -- startklart/routes/eldstad.py
- 2026-10-24T09:44:00Z exit=2 grep -n ortofoto\\\|forhandsvisning\\\|situationsplan\\\|KARTBAKGRUND\\\|map\\\|flygbild\\\|Hamtar static/js/eldstad_kar
- 2026-10-24T09:46:10Z exit=2 grep -n rv-map\\\|#rv-map static/css/main.css static/\*.css
- 2026-10-24T09:50:08Z exit=1 python3 scripts/situationsplaner_263.py
- 2026-10-24T09:50:52Z exit=1 python3 scripts/skarmbilder_263.py efter
- 2026-10-24T09:52:36Z exit=1 python3 scripts/skarmbilder_263.py efter
- 2026-10-24T09:54:21Z exit=1 python3 scripts/skarmbilder_263.py efter rivning
- 2026-10-24T09:55:12Z exit=1 python3 scripts/skarmbilder_263.py efter rivning
- 2026-10-24T09:57:38Z exit=1 python3 scripts/skarmbilder_263.py efter rivning
- 2026-10-24T10:00:01Z exit=1 python3 scripts/skarmbilder_263.py efter rivning
- 2026-10-24T10:01:33Z exit=1 python3 scripts/skarmbilder_263.py efter rivning
- 2026-10-24T10:03:35Z exit=1 python3 scripts/skarmbilder_263.py efter rivning_mobil
- 2026-10-24T10:40:35Z exit=1 python3 -m pytest tests/test_frontend_sektioner.py::test_cache_busting_js_har_version -v
- 2026-10-24T10:40:54Z exit=1 python3 -m pytest tests/test_karta_byggnader_255.py tests/test_rivning_karta_236.py tests/test_rivning_karta_238.py test
- 2026-10-24T10:43:12Z exit=1 python3 -m pytest tests/test_karta_byggnader_255.py::test_map_js_bygger_halo_och_bldgs_lista tests/test_rivning_karttext
- 2026-10-24T10:43:28Z exit=1 python3 -m pytest tests/test_karta_byggnader_255.py tests/test_rivning_karta_236.py tests/test_rivning_karta_238.py test
- 2026-10-24T10:49:13Z exit=1 lsof -i:8000

## SVITEN
- 2026-10-24T10:40:18Z  1 skipped (hel svit)
- 2026-10-24T10:40:31Z  1 skipped (hel svit)

## TESTANDRINGAR
- Write tests/test_gra_karta_263.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## RL — baslinje och historik
## RM — situationsplanen (eldstad och rivning)
## RN — rivningens kartsteg
## RO — tester
## RP — avslut

## FORSLAG
- Lägg till `KARTBAKGRUND=flygbild` som env-override i `.env.example` så dokumentationen visar hur man slår tillbaka. Nytta: enkel återgång. Risk: en ny env att hålla reda på.
- Flytta ut hårdkodade grå/gula färger ur `RV_STIL`/`RV_STIL_GRA` i `map.js` till CSS-variabler i `main.css`. Nytta: en plats för alla färger. Risk: Leaflets `setStyle` behöver JS-objekt — behöver en läsare.
- När grenen slås ihop till main: packa de 9 flygbild-beroende testerna bakom en `pytest.importorskip` eller en `@pytest.mark.flygbild`-mark + conftest-gating via `KARTBAKGRUND`-env, så sviten är ren i båda lägena utan testerändring. Nytta: ren svit. Risk: tester hoppas tyst över om markeringen glöms.
