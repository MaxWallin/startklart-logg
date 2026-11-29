# Kort granskning session 228

## COMMITS
02e2614 feat(session228): rivningsflodet - avgiftstext, rr->ror, skalage->skick
cc6d63c feat(session227): rivningsflodet - pilotruta, heltal, snurra, regressionstest

## FALLNA KOMMANDON
- 2026-10-20T19:53:31Z exit=1 python3 -c $'\nfrom startklart.generators.rivningsplan import generate_rivningsplan\ngenerate_rivningsplan(\n    {\'trak
- 2026-10-20T19:54:01Z exit=2 python3 -m pytest tests/test_rivningsplan_ord_228.py -v
- 2026-10-20T19:54:44Z exit=1 python3 scripts/skarmbilder_228.py
- 2026-10-20T19:55:39Z exit=1 python3 scripts/skarmbilder_228.py
- 2026-10-20T19:56:36Z exit=1 python3 scripts/skarmbilder_228.py
- 2026-10-20T19:57:53Z exit=1 python3 scripts/skarmbilder_228.py
- 2026-10-20T20:06:08Z exit=1 python3 -c import os\; print\(\'bytes=\'\, os.path.getsize\(\'/tmp/svit_228.log\'\)\)
- 2026-10-20T20:48:26Z exit=1 pgrep -f pytest tests
- 2026-10-20T21:56:14Z exit=1 python3 -m pytest tests/test_mejl_ui.py::test_ui_e_forhandsvisa_mockat_200_visar_bekr -v
- 2026-10-20T21:57:03Z exit=1 python3 -m pytest tests/test_rivning_default_223.py::test_forvalt_nej_ger_samma_resultat_som_tidigare_nej -v
- 2026-10-20T22:02:40Z exit=1 python3 -m pytest tests/test_rivning_heltal_snurra_227.py::test_btn_gen_visar_snurra_tills_fetch_klart -v
- 2026-10-20T22:03:34Z exit=1 python3 -m pytest tests/test_rivning_heltal_snurra_227.py::test_btn_gen_visar_snurra_tills_fetch_klart -v
- 2026-10-20T22:04:03Z exit=1 python3 -m pytest tests/test_rivning_heltal_snurra_227.py::test_btn_gen_visar_snurra_tills_fetch_klart -v
- 2026-10-20T22:04:54Z exit=1 python3 -m pytest tests/test_rivning_heltal_snurra_227.py::test_btn_gen_visar_snurra_tills_fetch_klart -v
- 2026-10-20T22:05:12Z exit=1 python3 -m pytest tests/test_rivning_heltal_snurra_227.py::test_btn_gen_visar_snurra_tills_fetch_klart -v
- 2026-10-20T22:06:22Z exit=1 lsof -i:8000
- 2026-10-20T22:07:39Z exit=1 lsof -iTCP:8000 -sTCP:LISTEN

## SVITEN
- 2026-10-20T20:06:08Z  1 skipped (hel svit)
- 2026-10-20T21:31:20Z  1 skipped (hel svit)

## TESTANDRINGAR
- Write tests/test_rivning_avgift_228.py (ny)
- Write tests/test_rivningsplan_ord_228.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## MC — baslinje
## MD — taxa
## ME — rivningsplan
## MF — granska
AVVIKELSE (instabilt): 21 av 22 fallna tester passerar vid individuell omkörning — det är pre-existerande Playwright-flock och ingen regression från 228.

## FORSLAG
1. `test_rivning_heltal_snurra_227::test_btn_gen_visar_snurra_tills_fetch_klart` behöver fixas: byt `await new Promise(r => setTimeout(r, 50))` mot `page.evaluate` som direkt läser `btn-gen-inner.innerHTML` synkront efter `doGenerate()` (ingen setTimeout), eller introducera en route-delay i mocken (`route.fulfill` efter `page.wait_for_timeout(500)` i routen) så Promise.all inte resolver direkt. Testet rapporterar annars falskt fel framåt och förorenar framtida sviter.
2. Session 227 skrev KLAR utan att committa — bevakaren fick AVBRUTEN_FEL-logik men KLAR skrevs ändå. Lägg en check i `scripts/ko/bevakare.py` eller en pre-commit-hook som skriver AVBRUTEN om `git status --short` är icke-tom innan KLAR skrivs.
3. Städa ospårad `scripts/kontroll_rokror_213.py` i repots rot (rapporterad sedan session 214 — nu session 228).
