# 627b — Natt: rattning av 627 (innehallskontroll for alla vagar, arlig kalibrering). Gren natt/2026-11-25. Ingen deploy.

Granskning av 627 (Claude 01:40): rapporten sager 9/11 men eldstad_url i output/kartlaggning_621/<kod>.json ar fel for minst 4 piloter: 0115 = anslag om bygglov (enskilt arende), 0188 = egensotning, 2380 = en JPG-bild (/images/...jpg), 2580 = kungorelse pa anslagstavlan. Verklig traff hogst 5/11. Specens krav ('raknas bara om sessionen sjalv last sidan och den handlar om anmalan av eldstad') foljdes inte; Status OK var fel. Bara scripts/skordare_290/, tests/test_skordare_621.py och output/kartlaggning_621/ andras.

## AXD — Grund
1. git status ren och git branch --show-current = main, annars STOPP. git fetch origin. git checkout natt/2026-11-25 (0d3cb2e). Las output/granskning/627.md och output/korningar/627/rapport.md.

## AXE — Filter
1. Samma innehallskontroll for ALLA vagar (startsida, sitemap, websearch): sidans huvudinnehall maste namna eldstad|braskamin|kamin|skorsten|rokkanal OCH anmalan|anmala|ansok.
2. Avvisa fore hamtning: URL:er till filer (.jpg .jpeg .png .gif .svg .pdf .docx .xlsx), samt sokvagar med anslag|anslagstavla|kungorelse|kungorelser|sotning|egensotning|nyheter|news|/images/. Avvisade URL:er och skal sparas i <kod>.json (falt avvisade, hogst 10).
3. Rangordning bland godkanda: forst URL/titel med eldstad|kamin|skorsten, sedan djup under bygg-/bygglov-sektion. Hogst 15 hamtningar per kommun, robots per URL, 1 s som forut.
4. WebSearch-vagen far anvandas for piloter som efter filtret saknar eldstad_url (kandidater.json uppdateras, metod websearch).

## AXF — Prova och avslut
1. Kor skordaren for alla 29. Skriv om <kod>.json och output/kartlaggning_621/rapport.md.
2. Kalibrering mot de 11 piloterna: for VARJE pilot med eldstad_url las sessionen sjalv sidans text (hamtad text i k.log eller json) och skriver en rad 'kod | url | handlar om anmalan av eldstad: ja/nej | citat (hogst 120 tecken)'. Bara 'ja' raknas. Mal 9/11; under mal: Status AVVIKELSE (inte OK). Ingen siffra utan tabellen.
3. Utoka tests/test_skordare_621.py (offline): bild-URL avvisas, anslag/kungorelse/sotning avvisas, sitemap-traff utan anmalan-ord avvisas. Kor den + tests/test_grundprofil_620.py + tests/test_docs_storlek.py. HELA SVITEN KORS INTE.
4. Klockan 03:45 UTC: avsluta med det som finns.
5. Commit scripts/skordare_290/ + tests/test_skordare_621.py + output/kartlaggning_621/rapport.md + kandidater.json pa natt/2026-11-25 + push. granska.py --session 627b --bas origin/main FORE git checkout main. git checkout main (ren). Rapport output/korningar/627b/rapport.md (namner natt/2026-11-25). Sist: HEAD natt/2026-11-25, origin/natt/2026-11-25, origin/main, git branch --show-current (main), raden 'SAMLAT: OK' eller 'SAMLAT: AVVIKELSE' eller 'SAMLAT: STOPP'.
