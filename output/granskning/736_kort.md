# Kort granskning session 736

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-12-01T18:33:25Z exit=2 ssh ko@37.27.46.167 ss -ltn \| grep -c \":8000 \" \|\| true\; ls -la /tmp/startklart_svit.pid 2\>\&1

## SVITEN
- 2026-12-01T18:31:05Z  4659 passed, 25 skipped, 6 warnings in 747.86s (0:12:27)
- 2026-12-01T18:33:33Z  21 skipped (hel svit)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BLF - kopiera kod
Status: OK
## BLG - sviten
Status: OK
## BLH - felanalys
Status: OK

## FORSLAG
- Harmonisera skip-skalen: installera `piexif`/`PIL` och `node` pa ko-servern eller konvertera skippen till `@pytest.mark.skipif` med motivering, sa att diffen mellan Mac och ko-server blir 0 (eller noll forutom darwin-specifika). Mindre brus i framtida jamforelser.
- Installera `qrcode` inte pa servern? Alternativt lagga till en forsvarare i testet pa servern sa det skippas aven dar. Liten sak, men gor skip-raderna symmetriska.
- Tester fran `test_ordning_steg3_284.py` foll denna gang utan AVVIKELSE - lampligt att overvaka utan egen atgard forran de rammer igen.
