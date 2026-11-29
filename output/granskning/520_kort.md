# Kort granskning session 520

## COMMITS
f506004 docs: uppdatera CLAUDE.md och STATUS.md

## FALLNA KOMMANDON
- 2026-11-13T09:43:40Z exit=1 python3 output/e2e_prod_520/kor.py
- 2026-11-13T09:53:28Z exit=1 python3 scripts/spegla_docs.py

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## ACR — förkontroll — OK med AVVIKELSE
## ACS — deploy — OK
## ACT — kontroll efter deploy — OK
## ACU — dokumenten — OK
## ACV — avslut — OK

## FORSLAG
1. **Skipped-raderna sedan länge (6 st, 9 fall)** är inte lokala regressioner utan KARTBAKGRUND-styrda eller miljöberoende (`ingen innervagg` i 370, qrcode-paketet i r5). Går att städa i en separat session om Max vill ha noll skipped.
2. **`test_fasad_forhandsvisning_463::test_bild_laddas_inom_5s_och_nockhojd_har_siffra`** föll i fas A (5000 ms timeout för `window.onload` på bilden) men grön på omkörning utan KUNDFLODE. Playwright-test; kan läggas till i listan över kända instabila (tillsammans med 362/355) om det faller igen.
