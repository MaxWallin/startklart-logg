# Kort granskning session 264

## COMMITS
7990ea4 feat(session264): UI-smafixar - punkt 1, 3, 5, 6, 7

## FALLNA KOMMANDON
- 2026-10-24T11:00:54Z exit=1 ls /Users/max/StartKlart/scripts/screenshot\*.py
- 2026-10-24T11:01:27Z exit=1 python3 scripts/screenshots_264.py fore
- 2026-10-24T12:42:47Z exit=1 lsof -i:8000

## SVITEN
- 2026-10-24T11:55:00Z  1 skipped (hel svit)
- 2026-10-24T12:40:14Z  2616 passed, 1 skipped, 59 warnings in 2166.36s (0:36:06)

## TESTANDRINGAR
- Edit tests/test_rokror_forifyllning_211.py (HEAD)
  - gammal: assert txt == 'R\u00f6kr\u00f6rsdiameter 150 mm (enligt installationsanvisningen)', txt
  - gammal: assert red_dold, 'redigering ska vara dold vid forifyllning'
  + ny: assert wrap_dold, 'wrap ska vara dold nar modellen har rokror'

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## RQ — baslinje
Status: OK.
## RR — Sammanfattning och startsidan
Status: OK.
## RS — en rad pa iPhone
## RT — rokrorsdiameter
Status: OK.
## RU — avslut
Status: OK.

## FORSLAG
- Lagg till en Playwright-fixture som startar server pa slumpad port + health-poll (idag startar varje testfil egen playwright-kontext med upprepat `_server_up` + hardkodad localhost:8000). Minskar risken for 404 nar sviten korer parallellt och snabbar upp body-steget.
- Rensa den stora rad-grid-strangen i `rvMaterialInit`: nar `box.innerHTML = html` ar byggd lagger session 264 till `ruta-grid-rad` via classList pa alla barn. Overvag att flytta hela ruta-genereringen till en createElement-loop sa stiltvang (klasser + CSS-variabler) inte spraks mellan HTML-strang och efterbearbetning.
- Lagg till ett rapporttest som verifierar att ingen fil i `static/js/` har `filter: blur` i inline-stilar (undvik att blur sakta kommer tillbaka pa nagon annan "coming soon"-ruta).
