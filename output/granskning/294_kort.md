# Kort granskning session 294

## COMMITS
9788552 docs: session 294 lasande VPS-kontroll

## FALLNA KOMMANDON
- 2026-10-27T12:37:32Z exit=1 lsof -nP -iTCP:8000 -sTCP:LISTEN

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## WN — forkontroll (BASLINJE)
## WO — lasande kontroll (PHP)
## WP — avslut (granska)

## FORSLAG
- Ingen `-security`-rad i `apt list --upgradable` — Ubuntu 26.04 LTS pa VPS:en verkar sakna `-security`-pocket i sources (allt kommer fran `resolute-updates`). Vart att kolla `/etc/apt/sources.list.d/` i ett senare arende sa att akuta sakerhetsrattningar inte missas. Nytta: tryggare uppdateringar. Risk: liten; bara lasande.
- `reboot-required` har statt satt i minst nagra dagar. Nar deploy sker nasta gang kan `reboot` planeras in samtidigt. Nytta: karnuppdatering appliceras. Risk: ~30 s nertid utanfor ombuds-tider.
- Docker-compose varnar om obsolet `version`-attribut i `/opt/startklart/docker-compose.yml`. Riskfri stadning. Nytta: tystare logg. Risk: ingen funktionell.
