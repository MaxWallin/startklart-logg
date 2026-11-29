# Kort granskning session 132

## COMMITS
(KLAR saknar head_fore/head_efter)

## FALLNA KOMMANDON
- 2026-10-13T07:03:59Z exit=1 grep -c ANVAND INTE PRODUKTIONS-DB UNDER TESTER logs/k.log

## SVITEN
- 2026-10-13T06:56:00Z  2029 passed, 1 skipped, 38 warnings in 472.11s (0:07:52)

## TESTANDRINGAR
- Write tests/test_fasadritning_z5.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## Z1 — baslinje
## Z2 — taket i langsidan (nocklinje)
## Z3 — skorstenen ur takytan (takyta_hojd)
## Z4 — mattlinjer, text och huvud (decimalkomma)
## Z5 — tester (test_fasadritning_z5)
## Z6 — riktiga byggnader igen (e2e_132 for fem + varianter)
## Z7 — svit, dokument, commits, granskning (origin)

## FORSLAG
- Lagga `scripts/granska_kort.py --session <NNN>` som sista steg i promptens rutin innan rapport, sa att TESTANDRINGAR och FORSLAG blir synliga i rapporten. Nytta: snabbare lasning. Risk: lagerad lasning (behovs for forra sessionens kon-flode).
- Flytta `_bet_utan_kommun` fran `fasadritning.py`, `kundguide.py` och `situationsplan.py` till `startklart/utils/beteckning.py` for att eliminera tre snarlika kopior. Nytta: en kalla for sanning. Risk: brett berort — bor goras bara nar beredningen kraver det.
- Lagga Playwright-screenshot av `output/e2e_132/0160/fasadritning.png` i rapporten (visa att skorsten star i takytan) nasta session. Nytta: visuell bevisning utover meta. Risk: ingen, screenshoten tas pa en lokal PNG.
