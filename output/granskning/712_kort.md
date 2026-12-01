# Kort granskning session 712

## COMMITS
(inga)

## FALLNA KOMMANDON
(inga)

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BIL - forkontroll
Status: STOPP (hook sparrade serverkommandot)
## BIM - sviten pa servern
Status: EJ KORD (BIL sparrad, forkontroll ej slutford).
## BIN - felanalys och avslut
Status: EJ KORD (BIM ej kord).

## FORSLAG
- Mjuka upp k.sh-sparren sa att den tillater `pgrep -af uvicorn` nar det ingar i ett ssh-anrop (motsvarar inte en lokal server-start). Alternativt: byt BIL-kommandot i specmallen till en variant som inte triggar sparren, t.ex. `pgrep -af '^uvicorn\\b'` eller flytta pgrep inuti ssh-argument utan att den synliga raden pa Macen innehaller strangen.
- Om ko-sviten ska koras i framtida sessioner behover BIL-kommandot i prompten andras sa att hooken slapper igenom det; alternativt ge sessionen uttryckligt undantag.
---
HEAD main pa Macen: 8648e8f
HEAD pa servern: EJ AVLAST (BIL sparrad)
git status pa Macen: ren
VPS ej kontrollerad.
