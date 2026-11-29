# Kort granskning session 313

## COMMITS
b19a210 feat(session313): utredning + skisser for planritning med namngivet rum, ytterv 0,3 m

## FALLNA KOMMANDON
- 2026-10-28T21:22:28Z exit=1 ls /Users/max/StartKlart/output/utredning_313/
- 2026-10-28T21:23:54Z exit=1 python3 -c $'\nimport geopandas as gpd\ngpkg_fi = \'/Users/max/StartKlart/data/fi_0117/fastighetsindelning_kn0117.gpkg\'
- 2026-10-28T21:25:32Z exit=1 python3 output/utredning_313/skiss.py
- 2026-10-28T21:27:29Z exit=2 grep -n id=\"eld- /Users/max/StartKlart/static/eldstad.html
- 2026-10-28T21:34:08Z exit=1 git push origin natt/2026-10-28
- 2026-10-28T21:34:13Z exit=1 git push origin natt/2026-10-28
- 2026-10-28T21:36:15Z exit=1 lsof -i :8000

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## YZ — nulage i koden
Status: OK.
## ZA — skisser
Status: OK.
## ZB — forslag och avslut
Status: OK.

## FORSLAG
- Till session 314: en bakgrundsfarg skilld p\u00e5 ytterv\u00e4ggarnas spalt (dubbla linjer med fyllning) kan tydliggora att det \u00e4r en v\u00e4gg \u2014 nytta: handlaggare l\u00e4ser inte spalten som rum / risk: tar visuell plats pa redan sm\u00e5 villor.
- `startklart/generators/planritning_inomhus.py` har 7+ argument i generate-funktionerna; en dict-paramater `rum=dict(coords=..., namn=..., lage=...)` f\u00f6re V2-landning gor framtida UI-\u00e4ndringar enklare \u2014 nytta: enklare signatur / risk: tv\u00e5 st\u00e4llen att h\u00e5lla synkade.
- Spar en PNG-pixelkontroll av rumsnamnet i steg 3-tester (st\u00f6rre regressionsskydd \u00e4n filstorlek) \u2014 nytta: fangar att rumsnamnet forsvinner / risk: fler bilder i repot.
