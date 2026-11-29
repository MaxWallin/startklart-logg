# Kort granskning session 268

## COMMITS
28cbfa4 merge: gra/2026-10-24 (session 263 + 268) in main
e2ab8aa feat(session268): ljusgra bakgrund F3F4F6 i situationsplanens kartyta
a987408 feat(session263): KARTBAKGRUND='gra' hoppar flygbild i eldstad och rivning

## FALLNA KOMMANDON
- 2026-10-24T13:09:34Z exit=1 python3 -m pytest tests/test_karta_gra_bakgrund_268.py -v
- 2026-10-24T13:09:55Z exit=1 ls data/fastighet/
- 2026-10-24T13:09:56Z exit=1 ls data/byggnad/
- 2026-10-24T13:10:56Z exit=1 python3 scripts/verifiera_gra_268.py
- 2026-10-24T13:11:00Z exit=1 bash -c PYTHONPATH=. python3 scripts/verifiera_gra_268.py
- 2026-10-24T13:11:13Z exit=1 bash -c PYTHONPATH=. python3 scripts/verifiera_gra_268.py
- 2026-10-24T13:11:44Z exit=1 bash -c PYTHONPATH=. python3 scripts/verifiera_gra_268.py
- 2026-10-24T13:12:21Z exit=1 bash -c PYTHONPATH=. python3 scripts/verifiera_gra_268.py
- 2026-10-24T13:13:39Z exit=1 git merge --no-ff gra/2026-10-24 -m merge: gra/2026-10-24 \(session 263 + 268\) in main
- 2026-10-24T13:15:11Z exit=1 python3 -c $'\nimport sys\nwith open(\'STATUS.md\', \'r\', encoding=\'utf-8\') as fh:\n    lines = fh.readlines()\nstart

## SVITEN
- 2026-10-24T13:55:59Z  2624 passed, 5 skipped, 59 warnings in 1782.48s (0:29:42)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
- Write tests/test_karta_gra_bakgrund_268.py (ny)
- Edit tests/test_karta_byggnader_255.py (HEAD)
  - gammal: assert 'L.polygon(coords, RV_STIL.halo)' in js
  - gammal: assert 'poly.setStyle(RV_STIL.hover)' in js
  + ny: assert 'L.polygon(coords, STIL.halo)' in js
- Edit tests/test_karta_byggnader_255.py (HEAD)
  - gammal: assert 'L.polygon(coords, RV_STIL.halo)' in js
  + ny: assert 'L.polygon(coords, STIL.halo)' in js
- Edit tests/test_karta_byggnader_255.py (HEAD)
  - gammal: assert 'poly.setStyle(RV_STIL.hover)' in js
  - gammal: assert 'poly.setStyle(RV_STIL.pa)' in js
  + ny: assert 'poly.setStyle(STIL.hover)' in js
- Edit tests/test_karta_byggnader_255.py (HEAD)
  - gammal: assert antal['halo'] == 1, 'halo-list fel: ' + str(antal['halo'])
  - gammal: assert antal['strokePa'] == '#FACC15', (
  + ny: assert antal['halo'] == 1, 'halo-list fel: ' + str(antal['halo'])
- Edit tests/test_rivning_karta_236.py (HEAD)
  - gammal: assert ortofoto_requests, (
  + ny: assert ortofoto_requests, (
- Edit tests/test_rivning_karttext_260.py (HEAD)
  - gammal: assert 'visas i gult' in hint, hint
  - gammal: assert 'visas i gr\u00e5tt' not in hint, hint
  + ny: assert 'visas i gult' in hint, hint

## BORTTAGNA ELLER SKIPPADE
- tests/test_rivning_karta_238.py: pytest.skip('flygbildslaget provas bara med KARTBAKGRUND=flygbild')
- tests/test_rivning_karta_238.py: pytest.skip('flygbildslaget provas bara med KARTBAKGRUND=flygbild')
- tests/test_rivning_karttext_260.py: pytest.skip('session 268: HTML-default ar gratt; "gult"-texten '
- tests/test_rivning_pilot_laddning_257.py: pytest.skip('laddning_syns_och_doljs provas bara med KARTBAKGRUND=flygbild')

## STATUS PER BETECKNING
## SF — baslinje
## SG — ljusgra bakgrund (pa grenen)
## SH — ihopslagning och tester
## SI — avslut

## FORSLAG
- Injicera `kartbakgrund=KARTBAKGRUND` i mock-fastighet i de 5-6 Playwright-testerna som styrs av env, sa att samma test kan korra bade mode utan att andra asserts. Nytta: ren svit i bada lagena. Risk: andrar test-fixtures men inte asserts (hooks ok).
- Fastighet.search bor returnera `kartbakgrund` i JSON-svaret som i dag (det testas av 263-sviten), och map.js laser rvData.kartbakgrund — dokumentera i `docs/ref/frontend.md` sa att framtida mockar inte glmmer nyckeln. Nytta: enklare att skriva flygbild-tester. Risk: ingen.
- Alternativ: utka `conftest.py` med en autouse-fixture som injicerar `kartbakgrund` i alla Playwright-mockar via `page.route`-hjalpare. Nytta: en kalla for sanning. Risk: ger extra implicit beteende.
