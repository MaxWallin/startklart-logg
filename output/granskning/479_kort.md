# Kort granskning session 479

## COMMITS
240dd21 docs: utredning skydd mot kopiering (session 479)

## FALLNA KOMMANDON
- 2026-11-10T08:00:00Z exit=1 ls /Users/max/StartKlart/ -la
- 2026-11-10T08:00:06Z exit=2 grep -rn nginx\\\|proxy\\\|limit_req\\\|rate /Users/max/StartKlart/Dockerfile /Users/max/StartKlart/docker-compose\*.yml
- 2026-11-10T08:01:47Z exit=1 ls /Users/max/StartKlart/output/skydd_479
- 2026-11-10T08:01:55Z exit=2 grep -nE verifierad\|_verifierad\|status.\*verif /Users/max/StartKlart/startklart/routes/produkter.py /Users/max/StartKl

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## WA — kod i webbliasen (nyckelord: WEBBLASARE)
Status: OK
## WB — atkomst och skrapning (nyckelord: SKRAPNING)
Status: OK
## WC — kallkod och hemligheter, avslut (nyckelord: granska)
Status: OK

## FORSLAG
- Kortsiktigt (fore pilot): lagg till `robots.txt`, straeck CORS, rate-limit per cookie pa `/api/generate/*`, rate-limit per IP pa `/api/fastighet/search`, strukturerad access-logg. Totalt ca 6,5 h. Max tar beslut om granserna.
- Langsiktigt (efter pilot): minifiering/forsvagning av `static/js/eldstad.js` via `esbuild`-byggsteg i Dockerfile, SMTP-larm vid onormal trafik, rotera pilotkoder efter N anvandningar. `esbuild`-flytten kraver att `tests/test_frontend_kontrakt.py` laser osan kalla, inte minifierad.
- Inget att gora kring kallkodslackage (GitHub privat, ingen hemlighet i historiken). Fortsatt att inte commita `.env`/`lokal_hemligt/`.
