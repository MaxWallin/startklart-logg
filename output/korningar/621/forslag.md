Steg 3b (261 kommuner): gruppera efter plattform. I steg 3a syns det tydligt att homepage-crawl inte racker. Hamta `sitemap.xml` eller `robots.txt`-angivna sitemaps for att hitta djupa eldstad-URL:er. Alternativt: for Sokigo-kommuner sok monster `byggr.<kommun>.se` och `byggabo.<kommun>.se` direkt.
Vissa kommuner har `robots_disallow` pa startsidan (0136, 0163, 0181, 0182). Testa `/sitemap.xml` eller `User-Agent: *` med langre paus, eller markera dessa som behover WebSearch.
0114 Upplands Vasby hade ConnectionError - prova `vasby.se` / dubbelkolla officiellt domannamn innan steg 3b.
Plattformsigenkanningen bor aven leta efter `oep-cover`, `oversikt/overview` och JavaScript-paket (ser i script-taggar) eftersom OEP ofta embedas via JS.
Hostning av djupa deep-link-kandidater per kommun i en kuraterad `startklart/data/kommuner/<kod>/eldstad_lankar.json` skulle gora skordaren mer tillforlitlig utan att rora kommunprofilerna.
