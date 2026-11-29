# Kort granskning session 341

## COMMITS
e80dccc fix(session341): faltordning trakt enhet block

## FALLNA KOMMANDON
- 2026-10-30T21:34:20Z exit=1 lsof -iTCP:8000 -sTCP:LISTEN

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_faltordning_341.py (ny)
- Write tests/test_faltordning_341.py (ny)
- Edit tests/test_faltordning_341.py (ny)
  + ny: assert trakt < enhet < block, prefix
- Edit tests/test_faltordning_341.py (ny)
  + ny: assert r['ex'] < r['bx'], (
- Edit tests/test_faltordning_341.py (ny)
  + ny: assert resp['status'] == 200, resp

## BORTTAGNA ELLER SKIPPADE
- bash: bash scripts/k.sh rm tests/test_faltordning_341.py
- tests/test_faltordning_341.py: pytest.skip('UVEN saknas i config/testfastigheter.csv')
- tests/test_faltordning_341.py: pytest.skip('UVEN saknas i config/testfastigheter.csv')

## STATUS PER BETECKNING
## CP — ändring
AVVIKELSE mot målet `0 skipped`: 4 skipped. 1 är vårt (UVEN saknas i `config/testfastigheter.csv` — tillåtet enligt spec `annars bara DOM-kontrollen`). 3 är pre-existing conditional skips (`KARTBAKGRUND=flygbild`) i filer från session 238/260 — de finns i main före 341 och berör inte fältordningen; får ej ändras enligt spec.
## CQ — avslut
Status: OK.

## FORSLAG
- Pre-existing conditional skips (`KARTBAKGRUND=flygbild` i 238/260) smälter ihop med vårt eget skip i rapporterna och gör målet `0 skipped` svårt att möta. Markera dem med `@pytest.mark.flygbild` + `pytest.ini addopts = -m 'not flygbild'` så vi får `0 skipped` på default-kör. Nytta: tydligare `0 skipped`-signal. Risk: mindre skipped-synlighet för flygbild-fel.
- Lägg UVEN i `config/testfastigheter.csv` (Norrtälje 0188) för att få igenom `test_playwright_sok_uven_med_enhet_3` utan skip. Nytta: hela 341-test grön utan skip. Risk: ingen; motsvarar Max originalvision i spec.
- Lägg till en snabb statisk test i `test_frontend_kontrakt.py` som läser `static/index.html` och säkrar att ordningen `*-trakt`, `*-enhet`, `*-block` gäller för alla fyra prefix. Nytta: hindrar framtida regression även utan Playwright. Risk: duplicerar en del av 341-testet; kan brytas ut i gemensam helper.
