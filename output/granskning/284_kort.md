# Kort granskning session 284

## COMMITS
00b7a34 feat(session284): ledtexten under rubriken Rokrorsdiameter + ny ordning i planritningssteget (byggnad, vaningsplan, rum, planritning)

## FALLNA KOMMANDON
- 2026-10-26T08:46:53Z exit=1 python3 scripts/sess284_shot.py fore
- 2026-10-26T09:53:05Z exit=1 lsof -i :8000
- 2026-10-26T09:57:08Z exit=1 python3 -c $'\nimport json\nwith open(\'/Users/max/.claude/projects/-Users-max-StartKlart/6da8a0b7-359c-47fc-92dd-0721fe

## SVITEN
- 2026-10-26T09:17:22Z  2676 passed, 5 skipped, 57 warnings in 2000.18s (0:33:20)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
- Write tests/test_ordning_steg3_284.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## UX — baslinje
## UY — ledtexten under rubriken
## UZ — ny ordning i planritningssteget
## VA — avslut

## FORSLAG
1. Ta bort hjalpskriptet `scripts/sess284_shot.py` nar session 284 ar arkiverad — det ar sessionsspecifikt och hor inte hemma i repot langsiktigt. Alt. flytta till `scripts/arkiv/`.
2. `_oppna_steg3`-logiken i test_ordning_steg3_284.py tvingar sektionerna att synas via `classList.remove('hidden')`. Om det senare blir aktuellt att verifiera verklig dold/synlig-logik (t.ex. att vaning doljs vid antal_van=1 oavsett ordning), lagg till ett separat test for det.
