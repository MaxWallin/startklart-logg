# Kort granskning session 621b

## COMMITS
Gren: origin/natt/2026-11-24 (ur rapport.md)
9a16460 Skordare djup: sitemap + main-filtrering + ratt kommunnamn (621b)
a4f6343 Skordare 290 + kartlaggning 29 kommuner (621)
83faaf3 Merge remote-tracking branch 'origin/main' into natt/2026-11-24
cf45c40 620: nationell grundprofil + niva per kommun (steg 1 plan 290)

## FALLNA KOMMANDON
(inga)

## SVITEN
(inga)

## TESTANDRINGAR
- Edit tests/test_skordare_621.py (ny)
  + ny: self.assertEqual(len(r), 3)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AWE — Grund
Status: OK
## AWF — Djup
Status: OK (inom spec: skriptet forslag bara; AVVIKELSE for tackning redovisas under AWG)
## AWG — Prova
Status: AVVIKELSE — forvantat eldstad_url 9/11, fick 2/11. Orsak: gzippade sub-sitemaps hanteras inte; JS-driven navigation; robots_disallow pa startsidor; ingen WebSearch-fallback hann implementeras.
## AWH — Avslut
Status: OK

## FORSLAG
- Lagga till gzip-hantering for sub-sitemaps (de flesta Episerver/SiteVision-kommuner levererar .xml.gz). Enklast: en ny `hamta_gzip()` som anropar requests med `stream=True` och kor gzip.decompress pa rawbytes.
- Lagga till WebSearch-fallback for pilotkommuner med `site:<doman> eldstad anmalan` — WebSearch-anropet behover inte respektera robots pa samma satt.
- 0114 Upplands Vasby gav ConnectionError pa `www.upplands-vasby.se` (DNS). Prova `upplandsvasby.se` (utan bindestreck).
