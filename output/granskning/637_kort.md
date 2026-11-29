# Kort granskning session 637

## COMMITS
a73f437 Skordare 637: 11/11 + bilagerubriker

## FALLNA KOMMANDON
- 2026-11-25T18:57:47Z exit=1 git add scripts/skordare_290/sok.py scripts/skordare_290/kor.py scripts/skordare_290/kalibrera.py tests/test_skordare_62
- 2026-11-25T18:58:02Z exit=1 git add scripts/skordare_290/sok.py scripts/skordare_290/kor.py scripts/skordare_290/kalibrera.py tests/test_skordare_62

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BAF - 11 av 11
Status: OK. Traff 11/11 (10 ratt eldstad_url + 1 korrekt `robots`-markering).
## BAG - bilagerubriker
Status: AVVIKELSE. Forvantat >=70 %, fick 52.5 %. Orsak per kommun i tabellen.
## BAH - prova och avslut
Status: OK (ny pytest-svit gron).

## FORSLAG
- Lulea 2580: bilaga_rader lagt pga e-tjanst-sida. En framtida iteration
kan folja len "Har kan du lasa mer om regler for eldstader" fran
sjalvservice.lulea.se till info-sidan pa www.lulea.se och aggregera.
- 2380 Ostersund/0117 Osteraker/0123 Jarfalla/0160 Taby: pilotkommunens
anmalan-sida ar generisk - riktade eldstads-sidor (via sitemap-undermangd
eller WebSearch-kandidat med langre citat) hade hojt traffen.
- 0163 Sollentuna: kompletta webbkundidater pa samhallsbyggnad.sollentuna.se
ar ocksa robots-disallow - hallbarhet ar att profilen for 0163 lamnas
oforandrad och metod='robots' forklarar lukan.
