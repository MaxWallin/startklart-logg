# Kort granskning session 503b

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-11-12T06:04:26Z exit=1 python3 scripts/kontrollera_integritet.py

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## ZB - forkontroll
## ZC - deploy
## ZD - kontroll efter deploy
## ZE - dokumenten
## ZF - avslut

## FORSLAG
1. Specen 503b skrevs innan commit d5d9e12 (session 504 "nattfonster for deploy i kon", pushad 2026-11-12 06:50 CET). Innehallsmassigt ror 504 bara kon-bevakaren och ett nytt testfall; det gar inte in i produktionsbilden (ingen fil under startklart/, static/, data/, scripts/hooks/, migrations/, requirements.txt, docker-compose.yml, Dockerfile eller .dockerignore). Rekommendation till Max: en kort uppdaterad spec 503c som uttryckligen tillater d5d9e12 (eller utokar commit-whitelistan till "499-502 eller 504 eller docs:"); DEPLOY_GODKAND for 503c i chatten. Diff-scopet behover inte utokas eftersom 504 ligger utanfor bild-filsystemet.
2. kontrollera_integritet.py-FEL:en (PERMETER SMOOTH AIR *, NVI 3000 T450 Combi parser-format) ar anmarkta i tidigare sessioner och ligger kvar; blockerar inte deployen men bor rapporteras och ev. rattas i egen spec (omvardera_status.py for de 6 PERMETER SMOOTH AIR, respektive parser-fixup for de 2 NVI).
