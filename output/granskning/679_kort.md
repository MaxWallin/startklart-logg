# Kort granskning session 679

## COMMITS
de20950 docs: uppdatera CLAUDE.md och STATUS.md

## FALLNA KOMMANDON
- 2026-11-28T07:42:56Z exit=1 pgrep -lf svit
- 2026-11-28T07:42:59Z exit=1 pgrep -lf pytest
- 2026-11-28T08:36:15Z exit=128 git -C /Users/max/StartKlart rev-parse --short HEAD origin/main

## SVITEN
- 2026-11-28T08:07:15Z  4480 passed, 10 skipped, 51 warnings in 1575.33s (0:26:15)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BFA - forkontroll
Status: OK
## BFB - deploy
Status: OK
## BFC - kontroll efter deploy
Status: OK
## BFD - dokumenten
Status: OK
## BFE - avslut
Status: OK

## FORSLAG
- **Migration 006 fortfarande okord sedan session 600** - `006_doktyp_produktblad.sql` har vantat i 12 deploys. Innan den kors behover den granskas (effekt, aterstallbarhet) och koras separat med `--apply --bekrafta`. Max maste godkanna specifikt.
- **ERROR/Traceback 10m-rutan efter deploy = 0** i session 679 (var konstant 1 sedan 600, dokumenterat i 672 Forslag). Ingen aktiv atgard, men varden kan folj as framover - om den ater stiger till 1 kan den fil som loggar undersokas nar tid finns.
- (ac)/(h)/(k)/(l)-AVVIKELSEN aterkommer varje deploy sedan flera sessioner. Overvag att stryka kontrollerna ur e2e-mallen eller realisera dem.
- 678 bekraftar att klienten inte langre far nagon fasaddata ur `/api/actions/kommunkrav/{kod}` (routen svarar `{}` + `VITLISTA = ()`). I nasta steg kan `fasadritning_niva_per_rokkanal`-formatet skordas bort helt ur `startklart/routes/actions.py` och/eller flyttas till en intern diagnostik-route, eftersom frontenden inte lanlge laser faltet.
