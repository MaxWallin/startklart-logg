# Kort granskning session 593

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-11-22T14:17:28Z exit=2 grep -n -i migrate /Users/max/StartKlart/Dockerfile /Users/max/StartKlart/docker-compose.yml /Users/max/StartKlart/start
- 2026-11-22T14:17:30Z exit=1 cat /tmp/svit_593.log
- 2026-11-22T14:17:38Z exit=1 pgrep -fl pytest
- 2026-11-22T14:17:39Z exit=1 pgrep -fl svit.sh
- 2026-11-22T14:17:49Z exit=1 lsof -iTCP:8000 -sTCP:LISTEN

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AQZ — forkontroll
Status: **STOPP** (fail i test_frontend_kontrakt.py::test_alle_eldstad_params_i_js, inte test_etiketter_overlapp_362; passed=4039 raknas). Nyckelord: passed.
## ARA — deploy
## ARB — kontroll efter deploy
## ARC — dokumenten
## ARD — avslut

## FORSLAG
- 591 tog bort `fd.append('montor_orgnr'/'montor_namn'/'montor_telefon'/'montor_epost')` i `static/js/eldstad.js` utan att ta bort motsvarande `Form(None)`-parametrar i `startklart/routes/eldstad.py:586-589` (och deras internbruk i raderna 862-865, 1432-1435). Kontraktstestet `test_frontend_kontrakt.py::test_alle_eldstad_params_i_js` upptacker detta. Darav 591:s fail i Fas A. Lampligt att oppna en 594-ko dar antingen (a) parametrarna tas bort ur routen om ingen bakatkompatibilitet behovs, eller (b) de behalls men undantas fran kontraktstestet med en motivering i testet.
- Kontraktstestet borde idealt ha slagit redan vid KO 591. Verifiera att 591 kordes mot aktuell huvudlinje innan merge och att ingen `-k` eller `-m` filtrerade bort `test_alle_eldstad_params_i_js`.
- STOPP-regeln fran spec `passed >= 3930; test_etiketter_overlapp_362 far omkoras` saknar explicit regel for andra enstaka fails. Efter 554 har sviten hamnat i STOPP tre ganger pa andra testnamn (jag loggar inte tidigare gangerna hos mig, men regeln bor skrivas som "failed == 0 ELLER (failed==1 och namn == test_etiketter_overlapp_362)" sa att tolkningen blir sjalvklar for framtida sessioner).
