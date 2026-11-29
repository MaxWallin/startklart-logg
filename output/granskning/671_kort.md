# Kort granskning session 671

## COMMITS
bec139b Ko 671: C2b reservvag bort ur eldstad.js

## FALLNA KOMMANDON
(inga)

## SVITEN
- 2026-11-27T19:25:22Z  4474 passed, 10 skipped, 51 warnings in 1561.62s (0:26:01)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BEF - reservvagen bort
Status: OK
## BEG - tester
Status: OK
## BEH - commit
Status: OK

## FORSLAG
Reservvagen fanns bara for att de tva Playwright-testerna satte `ELD_KOMMUNKRAV` istallet for att mocka `/api/eldstad/fasadval`. Nu nar bade mocken och `_eldFasadval` finns i testerna ar `ELD_KOMMUNKRAV` som global JS-variabel annu i bruk fran steg 2-flodet (`eldUpdateRokkanal` m.fl.). Nasta skydd i C-serien kan overvaga att ocksa flytta ovriga konsumenter av `ELD_KOMMUNKRAV` (fasadupload-section, warn-text i steg 2) att enbart lita pa serverns svar - det skulle lata oss ta bort hela `ELD_KOMMUNKRAV`-paloaden i actions/kommunkrav.
