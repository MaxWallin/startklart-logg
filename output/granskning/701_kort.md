# Kort granskning session 701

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
## BHK - env
Status: OK
## BHL - (a)-(bg)
Status: OK

## FORSLAG
- Env-expansionsbuggen i 699-prompten (backslash saknades fore `$`) ar grundorsaken till att 699 BHK sag tomma varden. Forsta prompten med `docker compose exec -T web sh -c "..."` ska alltid anvanda `\$VAR` (sa variablerna expanderas i containern, inte pa vardmaskinen). Kommenterad fakta kan laggas i `skills/deploy` som checklist.
- `docker compose logs` visar fortfarande varningen `the attribute 'version' is obsolete`. Ingen funktionell paverkan; kan tas bort vid nasta andring av `docker-compose.yml`.
- Migration `006_doktyp_produktblad.sql` ligger kvar okord i produktion. Bor planeras in med DEPLOY_GODKAND nar omfattningen matchar.
- PILOTSPARR= (tomt) i containern - ar det medvetet, eller ar det en env-miss? Bada 684 och 701 visar samma, men varde `1` star som forvantat i spec-utkastet. Bor klargoras innan nasta DEPLOY.
