# 621 — Natt: merge origin/main in i natt/2026-11-24 + steg 3a plan 290: skordare och kartlaggning av 29 kommuner (las-bara). Ingen deploy.

Max Godkanns plan_290_kommuner.md 2026-11-23. Steg 3 ar markt natt. Denna session andrar INGA kommunprofiler, inga kundtexter, inga flodet, inga befintliga tester. Resultat = verktyg (scripts/skordare_290/) + kartlaggning i output/kartlaggning_621/.

## AWA — Gren
1. git status: maste vara ren och git branch --show-current = main. Annars STOPP for hela sessionen (andra sessioners filer committas aldrig).
2. git fetch origin. git checkout natt/2026-11-24 (finns, cf45c40 fran 620). git merge --no-edit origin/main (origin/main = bc46fb8, bara docs CLAUDE.md/STATUS.md efter c4ae37e). Konflikt: git merge --abort, AVVIKELSE, fortsatt AWB pa grenen utan merge. Sparras merge av hook: STOPP for AWA-delen, fortsatt AWB.
3. Kor tests/test_grundprofil_620.py + tests/test_kommunprofil_571.py. Slutraden i rapporten.

## AWB — Skordare
1. Las startklart/data/kommuner/_grund.json och de 11 profilerna (bara las).
2. Ny scripts/skordare_290/hamta.py (ren ASCII, requests): hamta(url) laser robots.txt per vard (urllib.robotparser), vagrar om disallow, minst 1,0 s mellan anrop till samma vard, timeout 20 s, User-Agent 'StartKlart-kartlaggning/1.0 (+https://startklart.ai)', cache till output/kartlaggning_621/cache/<sha1>.html, TLS-verifiering alltid pa. Hogst 15 hamtningar per kommun. Ny scripts/skordare_290/plattform.py: kanner igen plattform ur lankar/HTML (Sokigo/ByggR, Open ePlatform (oep), Netpublicator, BlockPage/twoday, Abou, Ciceron, Evolution, annat -> 'okand').
3. Kommuner (29): Stockholms lan 0114 0115 0117 0120 0123 0125 0126 0127 0128 0136 0138 0139 0140 0160 0162 0163 0180 0181 0182 0183 0184 0186 0187 0188 0191 0192 + 2380 2580 2321. Kommunens webbplats: prova www.<namn>.se och bekrafta med sidans titel; annars WebSearch. Hitta sidan om eldstad/skorsten (anmalan) och e-tjansten/blanketten.
4. Per kommun output/kartlaggning_621/<kod>.json: kod, namn, webb, eldstad_url, inskicksvag (e-tjanst/blankett/mejl/okand), plattform, bilagor [{rubrik, citat (ordagrant, kort), url}], avvikelser_mot_grund (rubriker som saknas i/tillkommer mot _grund.json), osakert (lista). Inget pahittat: hittas inget -> 'kalla_saknas'. Inga inloggningar, inga formular skickas, inga e-tjanster startas.

## AWC — Prova
1. Kalibrering: for de 11 pilotkommunerna jamfor bilagor och inskicksvag med startklart/data/kommuner/<kod>.json; redovisa traff per kommun (t.ex. 4/5 rubriker) och varje skillnad. Skillnad = fynd, profilen rors INTE.
2. Ny tests/test_skordare_621.py (offline, inget natverk): robots-vagran, 1 s-paus (mockad klocka), plattformsigenkanning pa korta HTML-strangar. Kor den + test_grundprofil_620.py. HELA SVITEN KORS INTE.
3. output/kartlaggning_621/rapport.md: tabell kod / namn / plattform / inskicksvag / antal bilagor / avvikelser / osakert + kalibreringen + sammanfattning per plattform.
4. Klockan 04:30 UTC: avsluta med det som finns (resten AVVIKELSE med lista).

## AWD — Avslut
Commit scripts/skordare_290/ + tests/test_skordare_621.py pa natt/2026-11-24 (inte output/) + push. granska.py --session 621 --bas origin/main FORE git checkout main. git checkout main (ren). Rapport output/korningar/621/rapport.md (namner natt/2026-11-24) med kartlaggningstabellen och Forslag for steg 3b (resterande 261 kommuner, plattformsgrupper). Sist: HEAD natt/2026-11-24, origin/natt/2026-11-24, origin/main, git branch --show-current (main), raden 'SAMLAT: OK' eller 'SAMLAT: STOPP'.
