# Kort granskning session 727

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-12-01T07:47:31Z exit=1 ls /Users/max/StartKlart/output/e2e_prod_727/
- 2026-12-01T07:58:33Z exit=1 diff /Users/max/StartKlart/output/e2e_prod_701/fillistor.json /Users/max/StartKlart/output/e2e_prod_727/fillistor.json

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BKE - (a)-(bg)
Status: OK

## FORSLAG
- Specen for 727 forbjuder ssh men begar anda (bg) via ssh i mallen 701 BHL. (bg) har darfor EJ KORD. Overvag att antingen ge 727-specen en explicit ssh-rad (som 701) eller droppa (bg) ur rapportraden - just nu gar det inte att verifiera larm/ERROR-fonstret efter 726b fran denna session.
- Skillnaderna mot 701-fillistor (0162 `dop_skorsten`, 0186 Produktinformation-ombalansering) ar exakt det 720-commiten `422daa2` dokumenterar; inga andra zip-forandringar syns i produktion. Ingen regression visar sig.
- `cacheversion=20261128a` ar oforandrad sedan 701 - inga nya js-forandringar nadde produktion mellan 701 och 727.
- Migration `006_doktyp_produktblad.sql` ligger fortfarande okord i produktion (`CLAUDE.md` Produktion). Bor planeras in med DEPLOY_GODKAND nar omfattningen matchar.
