# Kort granskning session 329

## COMMITS
31d6999 fix(session329): flamma och fria A/B/C i steg 3

## FALLNA KOMMANDON
- 2026-10-30T12:01:45Z exit=2 python3 scripts/baslinje.py 992645a87dc7f0b11498b1208ff16c125e0dae1a
- 2026-10-30T12:07:39Z exit=1 python3 -m pytest tests/test_iphone_steg3_329.py tests/test_rattning_320.py tests/test_placering_zoner_ui_319.py tests/t
- 2026-10-30T12:20:45Z exit=1 python3 scripts/e2e_329.py
- 2026-10-30T12:21:38Z exit=1 python3 scripts/e2e_329.py
- 2026-10-30T12:22:37Z exit=1 python3 scripts/e2e_329.py
- 2026-10-30T12:23:14Z exit=1 python3 scripts/e2e_329.py
- 2026-10-30T12:27:36Z exit=1 lsof -nP -iTCP:8000 -sTCP:LISTEN

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_iphone_steg3_329.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BG — ändring
## BH — avslut

## FORSLAG
1. Flytta `_ELD_FLAMMA_SVG` till en delad modul som både `static/js/ui.js` (Eldstad-kortet) och `static/js/eldstad.js` (overlayn) importerar — i dag står de två path-strängarna på två ställen och ett test (`test_eldstad_flamma_274`) binder det ena. En gemensam källa minskar risken att en framtida ikon-ändring glider isär.
2. `test_iphone_steg3_329::test_zbl_ingen_overlapp_och_inom_polygon` byter mellan fyra `_satt_canvas`-anrop i samma Playwright-session; en liten `beforeEach`/fixture per fall skulle isolera felmeddelandena (idag är det svårt att se vilket fall som föll). Low-impact förbättring när filen ändras nästa gång.
3. `scripts/e2e_329.py` använder `wait_until='load'` + hårdkodat selektorsvep efter en lång serie av misslyckade försök med `networkidle`/`domcontentloaded`/`wait_for_function`. En gemensam hjälparfunktion i `scripts/` (`starta_iphone_sida(pw) -> page`) skulle hindra att nästa skript upprepar samma misstag.
