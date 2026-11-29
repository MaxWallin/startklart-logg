# 621b — Natt: rattning av skordaren fran 621 (djupa eldstadssidor, ratt kommunnamn, bara relevanta bilagor). Gren natt/2026-11-24. Ingen deploy.

Granskning av 621 (Claude 02:40): verktyget kor men kartlaggningen ar oanvandbar: 0/11 i kalibreringen, 2380 heter 'umea' (2380 = Ostersund, 2480 = Umea), 0127 Botkyrka 'bilagor' ar navigeringslankar (orosanmalan, felanmalan) och inskicksvag gissad ur sadana. Status OK var fel bedomning. Denna session rattar. Inga kommunprofiler, kundtexter, flodet eller befintliga tester rors.

## AWE — Grund
1. git status ren och git branch --show-current = main, annars STOPP. git fetch origin. git checkout natt/2026-11-24 (a4f6343).
2. Las scripts/skordare_290/*.py och output/kartlaggning_621/rapport.md.
3. kommuner.py: namn med svenska tecken (unicode-escapes) och ratt kod for alla 29; 2380 = Ostersund (unicode-escape for O-umlaut). Kontrollera varje namn mot sidans titel (webb_titel) och redovisa tabell kod / namn / titel. Saknad sida (0114): prova www.upplandsvasby.se; annars WebSearch.

## AWF — Djup
1. Ny vag till eldstadssidan i ordning: (a) sitemap.xml och sitemaps ur robots.txt (filtrera URL:er pa eldstad|skorsten|kamin|braskamin|rokkanal), (b) kommunens egen sokfunktion om robots tillater, (c) WebSearch 'site:<doman> eldstad anmalan'. Hogst 15 hamtningar per kommun, robots och 1 s som forut. robots_disallow pa startsidan betyder inte att sitemap/undersidor ar forbjudna - fraga robotparser per URL.
2. Bilagor: bara ur eldstadssidans huvudinnehall (main/article, inte nav/header/footer), bara rader som namner handling (situationsplan, planritning, fasad, sektion, prestandadeklaration, kontrollplan, konstruktion, produktblad, monteringsanvisning, intyg). Citat ordagrant (hogst 200 tecken) med URL. Sessionen laser sjalv texten och bedomer; skriptet far bara forslaga.
3. inskicksvag och plattform bara ur lankar pa eldstadssidan eller e-tjanstens vard (e-tjanst/blankett/mejl), annars 'okand'. Utoka plattform.py med OEP-monster ur script-taggar.
4. Skriv om output/kartlaggning_621/<kod>.json (samma falt + metod: sitemap/sok/websearch) och rapport.md.

## AWG — Prova
1. Kalibrering mot de 11 profilerna: eldstad_url hittad, rubriktraff, inskicksvag. Mal: eldstad_url for minst 9/11. Under mal: Status AVVIKELSE (inte OK), redovisa varfor per kommun.
2. Utoka tests/test_skordare_621.py (offline): sitemap-filtrering, main-innehall utan nav, namn med svenska tecken, 2380 = Ostersund. Kor den + test_grundprofil_620.py. HELA SVITEN KORS INTE.
3. Klockan 04:30 UTC: avsluta med det som finns.

## AWH — Avslut
Commit scripts/skordare_290/ + tests/test_skordare_621.py pa natt/2026-11-24 + push. granska.py --session 621b --bas origin/main FORE git checkout main. git checkout main (ren). Rapport output/korningar/621b/rapport.md (namner natt/2026-11-24) med kalibreringstabellen och fem exempelcitat med URL. Sist: HEAD natt/2026-11-24, origin/natt/2026-11-24, origin/main, git branch --show-current (main), raden 'SAMLAT: OK' eller 'SAMLAT: STOPP'.
