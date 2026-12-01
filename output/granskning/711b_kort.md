# Kort granskning session 711b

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
## BIH - forkontroll
STOPP (hook sparrar ssh-kommandot mot nya servern).
## BII - grundinstallation
EJ KORD (foregaende STOPP i BIH). Nyckelord ufw: EJ UPPFYLLT.
## BIJ - kod och miljo
EJ KORD (foregaende STOPP i BIH). Nyckelord venv: EJ UPPFYLLT.
## BIK - testprov och avslut
EJ KORD (foregaende STOPP i BIH). Nyckelord SAMLAT: EJ UPPFYLLT.

## FORSLAG
Tre vagar framat (vilken som helst loser spararen utan att ga runt hooken):
1. Las till ssh-/rsync-malet `root@37.27.46.167` och `ko@37.27.46.167` som godkanda i `scripts/produktionskommando.py` (nytt undantag: ssh/scp/rsync mot ko-servern klassas inte som produktion). Krav: undantaget ska bara galla IP 37.27.46.167; produktionsserverns 89.167.47.25 ska forblir sparrad. Ar sakrast val eftersom det klart skiljer kon-servern fran produktion i koden, inte bara i prompten.
2. Alternativt: skriv in de fullstandiga ssh-/rsync-raderna med `root@37.27.46.167`/`ko@37.27.46.167` ordagrant i en user-prompt i chatten (inte bara i specfilen). Da matchar `kommando_ordagrant_i_prompter`. Nackdel: lang prompt, latt att missa ett mellanslag.
3. Eller: utvidga `las_prompter_ur_transcript` till att ocksa lasa in de specfiler som user-prompten explicit pekar pa (t.ex. `output/spec/<N>_*.md`), sa att spec-raderna raknas som godkanda. Storre kodandring, men gor framtida session-promptar kortare.
Jag rekommenderar alternativ 1: minsta andring, hog sakerhet (IP-matchning), later `ssh S`-syntaxen i specmallar leva kvar.
