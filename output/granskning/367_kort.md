# Kort granskning session 367

## COMMITS
deca4ee fix(session367): raden mats som pilen

## FALLNA KOMMANDON
- 2026-11-03T08:21:01Z exit=1 python3 output/e2e_367/skarmar.py
- 2026-11-03T08:21:54Z exit=1 python3 output/e2e_367/skarmar.py
- 2026-11-03T08:22:47Z exit=1 python3 output/e2e_367/skarmar.py
- 2026-11-03T08:23:37Z exit=1 ls -la /opt/homebrew/bin/claude /Users/max/.cache/ms-playwright/
- 2026-11-03T08:23:38Z exit=1 which chrome google-chrome
- 2026-11-03T08:23:59Z exit=1 python3 output/e2e_367/skarmar.py
- 2026-11-03T08:31:56Z exit=1 python3 output/e2e_367/skarmar.py
- 2026-11-03T08:37:07Z exit=1 python3 output/e2e_367/skarmar.py
- 2026-11-03T08:51:46Z exit=1 lsof -i :8000

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_rad_som_pil_367.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## FY — SAMMA
Status: OK.
## FZ — BILDER
Status: OK.
## GA — granska
Status: OK.

## FORSLAG
1. Lägg till en liten "test av UI = PDF-raden mot verklig Lantmäteri-polygon" i e2e_prod så att regressioner upptäcks mot riktig geometri, inte bara rect-fixtures. Dagens tester bygger på enkla rektanglar; den riktiga Lahäll-polygonen har en notch som gör att "0,665 m fran vast" ger annat resultat. Nytta: fångar att JS-snapet matchar servern i verkligheten. Risk: ytterligare 1-2 Playwright-test, ~60 s körning.
2. `output/e2e_367/skarmar.py` upprepade tolv körningsförsök på grund av att äldre `e2e_316`-helpers (hidden `#eld-block`), `_KUNDFLODE`-skillnader och default `networkidle`-timeout har olika avvikelser mellan sessioner. Lyft en gemensam `scripts/ui_lokal_hjalpare.py` som startar en Playwright-sida mot localhost:8000 med rätt route-mocks (`/api/mejl/status`), `_KUNDFLODE`-togglar och snapfunktioner (`_eldSnapRektTillInre`). Nytta: slippa duplicera felsökningar; risk: ingen om bara extraktion.
3. Textraden `Yttervägg inom 1 m: ...` finns bara i UI (JS), inte i PDF-planritningen. När raden nu är lika i mått skulle det vara trivialt att lägga `Yttervägg inom 1 m: ...` under PDF-ritningen också (direkt över innervaggraden). Nytta: handlingen innehåller samma info som kunden såg; risk: layout kan krocka med `A`/rumsnamnet (måste klaras av testet för överlapp).
