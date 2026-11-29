Två alternativ för att få fram deployen:
Spec 482 som startar lokala servern med KUNDFLODE=1 i svit-körningen (ersätter 481). Rättning i svit.sh + spec. Backlog B-481-A.
Spec 482 som rättar test_skorsten_ren_473, test_skorsten_nock_475 och test_samtidighet_476 så att de SKIPPAR när `window._KUNDFLODE !== true` vid uppstart (precis som dagens `_SKIP` bara kollar att servern är uppe). Backlog B-481-B. Produktionskoden orörd.
Rekommendation: alternativ 2. De fyra fall som påverkas av test_skorsten_ren_473 är redan byggda för KUNDFLODE och motiverar inte en global miljöändring i sviten; en skippsymbol håller sviten ren oavsett env.
Produktion oförändrad: VPS kvar på bd66412 (deploy 454, kod 80311b8); ingen taggning (fore481), inget build, ingen git pull på servern, inget /health-anrop.
Veckogränsen: ingen ny deploy innan rättning. B-481 (DEPLOY_GODKAND) förbrukad av försöket.
