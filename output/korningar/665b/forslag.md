**Migration 006 fortfarande okord sedan session 600** — `006_doktyp_produktblad.sql` har vantat i 9 deploys. Innan den kors behover den granskas (effekt, aterstallbarhet) och koras separat med `--apply --bekrafta`. Max maste godkanna specifikt.
**ERROR/Traceback 10m-rutans konstanta 1** kan undersokas nar tid finns; har inte orsakats av 665.
(ac)-AVVIKELSEN "branschstandard" ligger kvar som filnamn i SVG-lanken i index.html sedan flera deploys. Ingen effekt pa kunden, men AVVIKELSE varje gang. Overvag att byta namn pa SVG-filen.
(h)/(k)/(l)-AVVIKELSEN aterkommer varje deploy (modeller-API saknar dop_sha256/dop_url, zip saknar arende.json, eld-skorsten-over-nock borttaget sedan 567). Overvag att stryka kontrollerna ur e2e-mallen eller realisera dem.
