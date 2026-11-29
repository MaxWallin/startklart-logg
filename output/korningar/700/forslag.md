Innan Max startar backupen: skapa `startklart-logg`-repot lokalt med
`git init` i `/Users/max/startklart-logg/` och lagg till en
`.gitignore` som matchar rsync-filter ovan. Det ger ett andra lager av
skydd om rsync-filtret glider.
Hemlighetskontrollens sparrlista bor inte vara fil-vag utan hashbaserad
(sha256 av det traffade segmentet), sa att nya spec-filer med samma
monster inte kraver att sparrlistan uppdateras manuellt.
Overvag att exkludera `output/natdiagnos/*netlog.json` (ca 7 MB av
baslinjens 35 MB) separat - de ar engangs-diagnoser som inte behover
speglas natt efter natt.
