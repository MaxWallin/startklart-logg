# Kort granskning session 331

## COMMITS
f6eb5e7 feat(session331): mobilzoom runt eldstaden i steg 3

## FALLNA KOMMANDON
- 2026-10-30T13:21:45Z exit=1 python3 -m pytest tests/test_mobilzoom_331.py tests/test_iphone_steg3_329.py tests/test_rattning_320.py tests/test_place
- 2026-10-30T13:28:19Z exit=1 python3 -m pytest tests/test_frontend_eldstad_behavior.py -q -rs
- 2026-10-30T13:36:29Z exit=1 python3 scripts/e2e_331.py
- 2026-10-30T13:37:32Z exit=1 python3 scripts/e2e_331.py
- 2026-10-30T13:41:56Z exit=1 lsof -i:8000
- 2026-10-30T13:42:02Z exit=1 lsof -i:8000

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_mobilzoom_331.py (ny)
- Edit tests/test_mobilzoom_331.py (ny)
  + ny: assert data['zoom'] is True, data
- Edit tests/test_mobilzoom_331.py (ny)
  + ny: assert data['zoom'] is False, data
- Edit tests/test_mobilzoom_331.py (ny)
  + ny: assert pre['zoom'] is True, pre

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BK — ändring
## BL — avslut

## FORSLAG
1. Flytta pre-existerande fallet i `test_frontend_eldstad_behavior.py` (9 tester som bygger på att fasadsektionen ligger i steg 2) till en skip under `KUNDFLODE=1`, eller kör dem alltid utan env-flaggan; i dag är testfilen känslig för hur lokal server startats och det ger risk för falska positiva fel vid framtida sessioner som startar servern med `KUNDFLODE=1`.
2. Lägg till en Playwright-fixture som delar en `page` mellan testerna i `tests/test_mobilzoom_331.py` (var sin `with sync_playwright()` idag) så suiten går fortare och Chromium-starten återanvänds — samma mönster rekommenderades i session 329 förslaget men gäller fortfarande.
3. Zoomläget använder ett hårdkodat `window.matchMedia('(max-width: 767.98px)')`. En gemensam konstant `MOBILGRANS_PX = 768` eller `startklart/config.js` skulle göra breakpoint synkroniserad med CSS-breakpointen `@media (max-width: 390px)` i `main.css` (där eldbl/zbl-storlekar byts). I dag ligger de olika gränserna på två ställen.
