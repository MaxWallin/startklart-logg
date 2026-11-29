# Kort granskning session 389

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-11-04T12:20:22Z exit=1 lsof -i :8000 -t
- 2026-11-04T12:21:22Z exit=1 lsof -i :8000

## SVITEN
- 2026-11-04T12:08:33Z  3119 passed, 11 skipped, 51 warnings in 1154.60s (0:19:14)
- 2026-11-04T12:16:40Z  3119 passed, 11 skipped, 51 warnings in 1154.60s (0:19:14)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## IU — forkontroll — STOPP (SVIT STOPP: skipped=11 > 10)
## IV — deploy — EJ KORD (STOPP i IU, SVIT STOPP: skipped=11 > 10)
## IW — kontroll efter deploy — EJ KORD (STOPP i IU)
## IX — dokumenten — EJ KORD (STOPP i IU)
## IY — avslut

## FORSLAG
1. Undersok vilka nya tester som gav fler skipped sedan deploy 381 (deploy 381: 9 skipped; nu 11). Hojs grans i spec eller rattas skipped-regeln? Nytta: slippa falsklarmande STOPP. Risk: gomma faktiska skipp.
2. Faktaruta-rokror-387-tester, rivnings-flygbild-tester och pdf_layout_370-tester star for de flesta skippen. Kolla om de kan villkoras pa KARTBAKGRUND=flygbild snarare an skippade direkt. Nytta: tydligare testbild. Risk: tester som vaxlar varde.
3. Overvag en pre-deploy-smoke som blockerar deploy redan vid svit utan att vanta 19 minuter — t.ex. kor den granska baslinje + diff-stat forst, och kor sviten parallellt. Nytta: snabbare STOPP. Risk: parallellitet kan maskera serverkonflikter.
---
HEAD lokalt: 35dbb31
origin/main: 35dbb31
VPS: 5d78f10 (deploy EJ KORD — IX git pull mot server kordes inte)
