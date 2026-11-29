# Kort granskning session 378

## COMMITS
2f0c9fe feat(session378): zoom pa dator

## FALLNA KOMMANDON
- 2026-11-03T17:47:10Z exit=2 python3 scripts/baslinje.py fe68645fea47bbb19c5e65965ef92285864b6686
- 2026-11-03T17:51:21Z exit=1 python3 output/e2e_378/mat_och_bild.py
- 2026-11-03T17:52:10Z exit=1 python3 output/e2e_378/mat_och_bild.py
- 2026-11-03T18:28:02Z exit=1 lsof -ti :8000
- 2026-11-03T18:53:37Z exit=1 lsof -ti :8000

## SVITEN
(inga)

## TESTANDRINGAR
- Edit tests/test_mobilzoom_331.py (HEAD)
  - gammal: assert data['zoom'] is False, data
  - gammal: assert data['btn_dold'] is True, data
  + ny: assert data['zoom'] is True, data
- Edit tests/test_steg3_355.py (HEAD)
  - gammal: assert res is False
  + ny: assert res is True
- Write tests/test_zoom_dator_378.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## HJ — zoom på dator (ZOOM)
Status: OK
## HK — tester och bilder (BILDER)
Status: OK
## HL — avslut (granska)
Status: OK

## FORSLAG
- Tröskeln för "för liten eldstad" (< 40 DOM px) uppfylls knappt (46,6 px) på 1440x900 med nuvarande canvas 560x400 — hjälp framtida översyn genom att införa en konstant `ELD_MIN_DOM_PX = 40` i `eldstad.js` som ett testbart kontrakt. Nytta: regress-skydd. Risk: låg.
- `_eldMobil()` används nu bara för rad 1757 (innerväggsetikett). Dess namn blir missvisande. Byt till `_eldSmalDisplay()` eller inline media-query vid användningsstället. Nytta: läsbarhet. Risk: låg.
- `output/e2e_378/mat_och_bild.py` använder `wait_for_function('typeof startEldstad === "function"')` som fungerar bättre än `networkidle` — föreslå samma mönster i gemensam Playwright-helper (`output/e2e_<NNN>/` har samma uppstart varje session). Nytta: snabbare, färre falska timeouts. Risk: låg.
