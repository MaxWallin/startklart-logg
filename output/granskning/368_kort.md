# Kort granskning session 368

## COMMITS
a31a54f fix(session368): steg 3 overlay pa dator

## FALLNA KOMMANDON
- 2026-11-03T09:26:19Z exit=1 lsof -i :8000

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_steg3_dator_overlay_368.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## GB — OVERLAY
Status: OK.
## GC — BILDER
Status: OK.
## GD — granska
Status: OK.

## FORSLAG
1. CSS-fixen `.floorplan-wrap { max-width: 560px }` galler aven sol-canvas (samma klass pa `static/index.html:1294`). Sol-canvasens overlay-mappning ar inte identisk, men constraint ger samma 560 px bredd aven dar. En kort kontroll via Playwright att sol-canvas inte har visuell regression pa 1024/1280/1440 vore en billig forsakring (~30 s). Nytta: fangar om framtida solceller-arbete bygger pa att wrap kan vara bredare an 560; risk: ingen (bara en mattning).
2. Testen `test_steg3_dator_overlay_368.py` matar bara med syntetisk 12x9-rektangel. Ett e2e-prod-test som matar canvas = overlay pa riktig Lantmateri-polygon (Lahall 12:9) skulle fanga om deploy mot produktion aterinfor offsetten (t.ex. om en ny CSS-regel skuggar `.floorplan-wrap`). Nytta: fangar regression i produktion; risk: lagga till ~60 s i e2e_prod.
3. Namngivningen `.eld-overlay { width: 100%; height: 100% }` lagger overlayn pa parent-wrap, inte pa canvasen. Overvag att placera overlayn direkt pa canvasen (via `position: absolute` relativt en `<figure>`-wrap som endast innehaller canvas), sa att overlayn med 100% bredd automatiskt foljer canvasen oavsett om CSS andras. Nytta: strukturellt sakrare; risk: HTML-andring maste genom test_frontend_kontrakt.py och kan brota andra selektorer.
