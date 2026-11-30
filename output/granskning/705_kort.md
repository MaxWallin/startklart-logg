# Kort granskning session 705

## COMMITS
01fe634 Ko 705: daglig kopia av StartKlart till iCloud Drive

## FALLNA KOMMANDON
(inga)

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BHU - atkomst
Status: OK
## BHV - spegel
Status: OK
## BHW - commit
Status: OK

## FORSLAG
- Lagga till launchd-agent (plist) sa scripts/backup_icloud.sh kors automatiskt varje natt (t.ex. 03:30). Just nu maste den kallas for hand eller via cron/annan planerare.
- Overvag att ocksa inkludera en kort kontroll i skriptet att iCloud-mounten faktiskt ar tillganglig innan rsync korrs (sa en avmonterad disk inte tyst skriver till en lokal mapp).
