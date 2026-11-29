# 627 — Natt: skordare steg 3b (gzip-sitemaps, robots per URL, WebSearch-vag, 0114-doman, OEP). Gren natt/2026-11-25. Ingen deploy.

Bakgrund: 621b gav eldstad_url 2/11 i kalibreringen (mal 9). Orsaker enligt output/korningar/621b/rapport.md: gzippade sub-sitemaps, JS-navigering, robots_disallow pa startsidor (0136, 0163, 0181, 0182), ingen WebSearch-vag, 0114 fel doman. Bara verktyget scripts/skordare_290/ och dess testfil andras. Inga kommunprofiler, kundtexter, flodet eller befintliga tester rors.

## AWZ — Grund
1. git status ren och git branch --show-current = main, annars STOPP. git fetch origin. git checkout -b natt/2026-11-25 origin/main. git push -u origin natt/2026-11-25. Inget committas pa main.
2. Las scripts/skordare_290/*.py, tests/test_skordare_621.py, output/korningar/621b/rapport.md och output/kartlaggning_621/rapport.md.

## AXA — Vagar
1. gzip: sitemaps som slutar pa .gz eller har gzip-magic (1f 8b) dekomprimeras (gzip.decompress) fore extrahera_loc. Sitemap-index foljs en niva till (hogst 5 sub-sitemaps per kommun, prioritera namn med page/sida/content).
2. robots per URL: robots_disallow pa startsidan stoppar inte sitemap eller undersidor - fraga robotparser for varje enskild URL. Status webb_ej_natt satts bara om ALLA provade URL:er ar forbjudna.
3. 0114: doman www.upplandsvasby.se (utan bindestreck). Kontrollera titel.
4. WebSearch-vag (sist, om a-b inte gav eldstad_url): sessionen kor sjalv WebSearch 'site:<doman> eldstad anmalan' for de kommuner som saknar eldstad_url och matar in basta URL i skordaren som kandidat (ny parameter, t.ex. --kandidat <kod>=<url>, eller fil output/kartlaggning_621/kandidater.json). Kandidaten hamtas som vanligt (robots, 1 s) och godtas bara om sidans huvudinnehall namner eldstad/braskamin/kamin och anmalan. Metod registreras som 'websearch'.
5. plattform.py: OEP-monster i script-taggar och lankar (oep, open-eplatform, etjanst) om de saknas.
6. Hogst 15 hamtningar per kommun som forut, minst 1 s mellan anrop, bara GET mot publika sidor.

## AXB — Prova
1. Kor skordaren for alla 29 kommuner. Skriv om output/kartlaggning_621/<kod>.json och rapport.md (metod per kommun: startsida/sitemap/websearch/okand).
2. Kalibrering mot de 11 profilerna (samma tabell som 621b). Matbart mal: eldstad_url for minst 9/11. Under mal: Status AVVIKELSE, skal per kommun. eldstad_url raknas bara om sessionen sjalv last sidan och den handlar om anmalan av eldstad.
3. Utoka tests/test_skordare_621.py (offline): gzip-sitemap, sitemap-index en niva, robots per URL, kandidat-URL godtas/avvisas pa innehall. Kor den + tests/test_grundprofil_620.py + tests/test_docs_storlek.py. HELA SVITEN KORS INTE.
4. Klockan 03:45 UTC: avsluta med det som finns.

## AXC — Avslut
Commit scripts/skordare_290/ + tests/test_skordare_621.py (+ ev. kandidater.json under output/) pa natt/2026-11-25 + push. granska.py --session 627 --bas origin/main FORE git checkout main. git checkout main (ren). Rapport output/korningar/627/rapport.md (namner natt/2026-11-25) med kalibreringstabellen, metod per kommun och fem exempelcitat med URL. Sist: HEAD natt/2026-11-25, origin/natt/2026-11-25, origin/main, git branch --show-current (main), raden 'SAMLAT: OK' eller 'SAMLAT: AVVIKELSE' eller 'SAMLAT: STOPP'.
