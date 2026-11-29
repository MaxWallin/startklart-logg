# Kort granskning session 700

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-11-29T18:58:49Z exit=1 ls -d /Users/max/startklart-logg /Users/max/StartKlart-logg /Users/max/StartKlart/../startklart-logg
- 2026-11-29T18:58:57Z exit=127 timeout 600 git ls-remote https://github.com/MaxWallin/startklart-logg.git
- 2026-11-29T18:58:57Z exit=127 timeout 600 git ls-remote https://github.com/MaxWallin/startklart-logg.git

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BHI - nulage
Status: OK
## BHJ - forslag
Status: OK

## FORSLAG
- Innan Max startar backupen: skapa `startklart-logg`-repot lokalt med
`git init` i `/Users/max/startklart-logg/` och lagg till en
`.gitignore` som matchar rsync-filter ovan. Det ger ett andra lager av
skydd om rsync-filtret glider.
- Hemlighetskontrollens sparrlista bor inte vara fil-vag utan hashbaserad
(sha256 av det traffade segmentet), sa att nya spec-filer med samma
monster inte kraver att sparrlistan uppdateras manuellt.
- Overvag att exkludera `output/natdiagnos/*netlog.json` (ca 7 MB av
baslinjens 35 MB) separat - de ar engangs-diagnoser som inte behover
speglas natt efter natt.
