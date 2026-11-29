# Kort granskning session 481

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-11-10T15:24:55Z exit=1 python3 -m pytest tests/test_steg3_355.py tests/test_skorsten_ren_473.py tests/test_skorsten_nock_475.py tests/test_samt

## SVITEN
- 2026-11-10T15:24:05Z  9 skipped (hel svit)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## WG — förkontroll
OK per spec (475 AVBRUTEN godtas, 79548a3 bekräftad i git log).
## WH — deploy
## WI — kontroll efter deploy
## WJ — dokumenten
## WK — avslut

## FORSLAG
- Två alternativ för att få fram deployen:
1. Spec 482 som startar lokala servern med KUNDFLODE=1 i svit-körningen (ersätter 481). Rättning i svit.sh + spec. Backlog B-481-A.
2. Spec 482 som rättar test_skorsten_ren_473, test_skorsten_nock_475 och test_samtidighet_476 så att de SKIPPAR när `window._KUNDFLODE !== true` vid uppstart (precis som dagens `_SKIP` bara kollar att servern är uppe). Backlog B-481-B. Produktionskoden orörd.
- Rekommendation: alternativ 2. De fyra fall som påverkas av test_skorsten_ren_473 är redan byggda för KUNDFLODE och motiverar inte en global miljöändring i sviten; en skippsymbol håller sviten ren oavsett env.
- Produktion oförändrad: VPS kvar på bd66412 (deploy 454, kod 80311b8); ingen taggning (fore481), inget build, ingen git pull på servern, inget /health-anrop.
- Veckogränsen: ingen ny deploy innan rättning. B-481 (DEPLOY_GODKAND) förbrukad av försöket.
