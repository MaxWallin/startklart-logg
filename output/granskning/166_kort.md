# Kort granskning session 166

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-10-16T21:23:24Z exit=1 python3 scripts/e2e_166.py --bara-cq
- 2026-10-16T21:53:37Z exit=1 git add STATUS.md docs/status_arkiv.md output/docs/STATUS.md output/docs/CLAUDE.md
- 2026-10-16T21:54:05Z exit=1 lsof -i :8000
- 2026-10-16T21:59:28Z exit=1 grep -E \^20..-10-16T.\*exit=1 /Users/max/StartKlart/output/granskning/166.md

## SVITEN
- 2026-10-16T21:39:45Z  2208 passed, 1 skipped, 54 warnings in 877.10s (0:14:37)
- 2026-10-16T21:50:00Z  2208 passed, 1 skipped, 54 warnings in 877.10s (0:14:37)

## TESTANDRINGAR
- Write tests/test_fasadritning_skorsten_langsida.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
(inga)

## FORSLAG
- `_hitta_placering` iterar `fasad_forhandsvisning` upp till 49 ganger per takform. Direkt anrop till `skorsten_lage` fran skriptet skulle spara nagra sekunder per bild. Nytta: snabbare bevisgenerering. Risk: liten.
- Zoom-utsnittet antar A4-landskap och default-margin (15 mm). Fungerar for LAHALL 12:9 men bryter om framtida fastigheter kraver A3. Ritmotorn kunde exponera `x1_mm`, `x2_mm`, `y_bot_mm`, `axes_h_mm` i meta sa att berakningen inte spekulerar. Nytta: robustare bevis. Risk: liten.
- `scripts/e2e_165.py:99` har kvar hardkodad ASCII `utanpaliggande` fallback-text, som felaktigt loggades i session 165:s kh_fall.txt (webbsidan visade \u00e5). Overvag att hamta banner-text direkt fran DOM. Nytta: fardre falska granskningsavvikelser. Risk: liten.
