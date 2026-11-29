# Kort granskning session 145

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-10-14T19:36:14Z exit=1 ls scripts/e2e_100_webb.py scripts/e2e_101_webb.py scripts/e2e_102_admin_kallrad.py scripts/e2e_104_prod_fem.py scripts/

## SVITEN
- 2026-10-14T19:39:11Z  2120 passed, 1 skipped, 38 warnings in 679.07s (0:11:19)

## TESTANDRINGAR
- Edit tests/test_frontend_eldstad_behavior.py (ny)
  - gammal: assert page.evaluate("() => document.getElementById('eld-rokror-diam').value") == '130'
  + ny: assert page.evaluate("() => document.getElementById('eld-rokror-diam').value") == '100'

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AK1 — baslinje  Status: OK
## AK2 — åtgärd  Status: OK
## AK3 — fastighetstyp som bildkort  Status: OK
## AK4 — antal våningar under Fastighet  Status: OK
## AK5 — rökrörsdiameter  Status: OK
## AK6 — rum som knappar  Status: OK
## AK7 — våningsplan vid planritningen  Status: OK
## AK8 — riktig körning, svit, dokument, avslut  Status: OK

## FORSLAG
- `scripts/e2e_140.py` använder fortfarande `page.select_option('#eld-byggnadstyp', 'enbostadshus')` (rad 186) som nu bryter mot det dolda input-elementet. Nytta: hindrar att äldre e2e-skript faller tyst om de körs igen. Risk: liten; skripten är sessionsbundna och körs sällan.
- Lägg till ett statiskt HTML-test som kräver att `#eld-rokror-seg` innehåller exakt knapparna 100/150/200/annat så framtida ändringar inte råkar återföra 130-knappen (parallellt med rådande regel i rapporten). Nytta: tydlig regression-spärr. Risk: liten.
- Uppdatera `docs/ref/frontend.md` segment-paragrafen med de nya UI-mönstren (`eld-bygg-grid`, `eld-rum-seg`, `eld-vaning-seg`) så att nästa frontend-ändring kan läsa om valet mellan `segInit` och den egna `eldXValj`-handlern. Nytta: färre felpekningar. Risk: ingen.
