# Kort granskning session 502

## COMMITS
9a40e7e docs: uppdatera CLAUDE.md och STATUS.md

## FALLNA KOMMANDON
- 2026-11-11T20:51:12Z exit=1 python3 /Users/max/StartKlart/scripts/data/hamta_nvi_visare_502.py
- 2026-11-11T20:51:35Z exit=1 bash -c ls /Users/max/Library/Caches/ms-playwright/b/browser@c2b4299bdf8532167d59561fc286b4a0/ 2\>/dev/null\; ls /Users/
- 2026-11-11T20:51:49Z exit=1 bash -c cd \"/Users/max/Library/Caches/ms-playwright/b/browser@c17bd916f648cce2bee42a4d2be7fe8b\" \&\& ls
- 2026-11-11T20:52:02Z exit=1 python3 -m playwright install chromium
- 2026-11-11T20:52:12Z exit=1 python3 /Users/max/StartKlart/scripts/data/hamta_nvi_visare_502.py
- 2026-11-11T20:57:57Z exit=141 bash -c for f in /Users/max/StartKlart/output/dop/nvi/visare/\*.ocr.txt\; do echo \"=== \$f ===\"\; head -60 \"\$f\"\; e

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## ZP — hamtning och utlasning
Status: OK
## ZQ — dry-run, avslut
Status: OK

## FORSLAG
1. Be NVI om PDF-filer for de fyra DoP:erna (visaren exponerar ingen direkt
nedladdning; nuvarande kalla ar skarmbild + OCR vilket introducerar
OCR-fel som `L50080` vs `L50100`; L-koden ar visuellt bekraftad men inte
100% sakert fri fran andra OCR-artefakter).
2. Flagga till NVI att NVI 2000 T450 och NVI 2000 T450 Combi delar
DoP-nummer `DOPSE-T450-CPR-265403` — samma som flaggades for NVI 3000
T450/Combi i session 486.
3. Bekrafta hur `Bastu 3000` ska lagras: som egen modell (Max-namn) eller
som alias/variant av NVI 3000 T600 (DoP-rubrik). Innan status hoppar
fran `kandidat` till `verifierad` behovs ocksa innerdiameter.
4. For att 4 pendlande kopior per DoP i `visare/` ska undvikas i framtiden:
lagg till `page.locator('.indd-canvas').focus()` fore ArrowRight, eller
anvand visarens `?page=N`-parameter om API:t stodjer det (ej verifierat).
