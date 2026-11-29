# Kort granskning session 640

## COMMITS
Gren: origin/natt/2026-11-26 (ur rapport.md)
3d55141 Skordare 640: h2/h3-sektion och Ostersund

## FALLNA KOMMANDON
- 2026-11-26T00:03:45Z exit=1 python3 /Users/max/StartKlart/scripts/skordare_290/sok_ostersund.py
- 2026-11-26T00:07:00Z exit=1 python3 /Users/max/StartKlart/scripts/skordare_290/sok_ostersund.py
- 2026-11-26T00:07:23Z exit=1 python3 -m pytest /Users/max/StartKlart/tests/test_skordare_621.py -q
- 2026-11-26T00:43:42Z exit=1 git add scripts/skordare_290/sok.py scripts/skordare_290/kor.py scripts/skordare_290/sok_ostersund.py tests/test_skordar
- 2026-11-26T00:43:46Z exit=1 git add scripts/skordare_290/sok.py scripts/skordare_290/kor.py scripts/skordare_290/sok_ostersund.py tests/test_skordar
- 2026-11-26T00:43:51Z exit=141 git log --diff-filter=A --name-only --pretty=format: 0299511

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BAW - grund
Status: OK
## BAX - rubriker och sektion
Status: OK
## BAY - kalibrering och avslut
Status: AVVIKELSE (spec-mal 9/10 utan 0163 natt: 9/10 OK;

## FORSLAG
- Lidingo (0186) kan na 4/5 om sektionen vidgas till att inkludera
efterfoljande h2 "Fasadandring" nar "Fasadandring" uppenbart ar en
fortsattning av eldstad-flodet pa samma sida. Heuristiken ar ad hoc
och lamnas till separat spec.
- Ostersund (2380) har ingen publik eldstadsspecifik sida som uppfyller
kontrollen i BAX punkt 1. Guide-sidan `guide-for-att-anmala-byggatgard.html`
har h3 "Eldstad och kamin" men sektionen har bara 1 HANDLING_ORD. Ett
framtida tillagg kan vara att sanka tröskeln till 1 HANDLING_ORD nar
rubriken innehaller 2 eldstadsord (eldstad+kamin), men det ar en
regelandring som kraver godkannande.
- `scripts/skordare_290/sok_ostersund.py` ar helpscript som kan utokas
till en generell `sok_<kommun>.py` for andra fall dar sitemap+websearch
behovs.
