# Kort granskning session 492

## COMMITS
a72dbe1 docs: klicktest i produktion (session 492)

## FALLNA KOMMANDON
(inga)

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## YE — forkontroll
Status: OK. Nyckelord: BASLINJE.
## YF — klick i produktion
Status: AVVIKELSE. Nyckelord: e2e_prod_492.
## YG — avslut
Status: OK. Nyckelord: granska.

## FORSLAG
- Playwright MCP origins behover `https://unpkg.com` (Leaflet JS/CSS) och sannolikt `https://*.tile.openstreetmap.org` for att klicktest-flodet i webbgranssnittet ska kunna valja byggnad pa kartan. Krav Maxs OK + rad i `config/playwright_origins_bas.txt` enligt playwright-skillen. Alternativt: lagg Leaflet i startklart-paketet sa att webbgranssnittet inte beror pa unpkg.com — det skulle ocksa losa en framtida tredjeparts-nedtid.
- Nar origins ar atgardad: kor om session 492 klicktestet enligt specen for att verifiera skorstensregistret i kundflodet och fasadsteget `Fasad mot oster` genom klick.
