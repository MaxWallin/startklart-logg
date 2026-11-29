Lagga till gzip-hantering for sub-sitemaps (de flesta Episerver/SiteVision-kommuner levererar .xml.gz). Enklast: en ny `hamta_gzip()` som anropar requests med `stream=True` och kor gzip.decompress pa rawbytes.
Lagga till WebSearch-fallback for pilotkommuner med `site:<doman> eldstad anmalan` — WebSearch-anropet behover inte respektera robots pa samma satt.
0114 Upplands Vasby gav ConnectionError pa `www.upplands-vasby.se` (DNS). Prova `upplandsvasby.se` (utan bindestreck).
