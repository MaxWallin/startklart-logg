# Kort granskning session 621

## COMMITS
Gren: origin/natt/2026-11-24 (ur rapport.md)
a4f6343 Skordare 290 + kartlaggning 29 kommuner (621)
83faaf3 Merge remote-tracking branch 'origin/main' into natt/2026-11-24
cf45c40 620: nationell grundprofil + niva per kommun (steg 1 plan 290)

## FALLNA KOMMANDON
- 2026-11-24T01:03:49Z exit=127 python -m pytest tests/test_grundprofil_620.py tests/test_kommunprofil_571.py -q

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_skordare_621.py (ny)
- Write tests/test_skordare_621.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AWA - Gren (nyckelord: merge)
Status: OK
## AWB - Skordare (nyckelord: plattform)
Status: OK
## AWC - Prova (nyckelord: kalibrering)
Status: OK
## AWD - Avslut (nyckelord: SAMLAT)
Status: OK

## FORSLAG
- Steg 3b (261 kommuner): gruppera efter plattform. I steg 3a syns det tydligt att homepage-crawl inte racker. Hamta `sitemap.xml` eller `robots.txt`-angivna sitemaps for att hitta djupa eldstad-URL:er. Alternativt: for Sokigo-kommuner sok monster `byggr.<kommun>.se` och `byggabo.<kommun>.se` direkt.
- Vissa kommuner har `robots_disallow` pa startsidan (0136, 0163, 0181, 0182). Testa `/sitemap.xml` eller `User-Agent: *` med langre paus, eller markera dessa som behover WebSearch.
- 0114 Upplands Vasby hade ConnectionError - prova `vasby.se` / dubbelkolla officiellt domannamn innan steg 3b.
- Plattformsigenkanningen bor aven leta efter `oep-cover`, `oversikt/overview` och JavaScript-paket (ser i script-taggar) eftersom OEP ofta embedas via JS.
- Hostning av djupa deep-link-kandidater per kommun i en kuraterad `startklart/data/kommuner/<kod>/eldstad_lankar.json` skulle gora skordaren mer tillforlitlig utan att rora kommunprofilerna.
