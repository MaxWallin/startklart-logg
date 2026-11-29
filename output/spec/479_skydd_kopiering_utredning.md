# Session 479 — Utredning: skydd mot kopiering (Max 2026-11-10 09:0x: 'Ja gör så' pa punkt 6-8). Kartlaggning och forslag, INGEN kodandring i startklart/ eller static/. Dagtid pa main. Ingen deploy.

Las om den har filen efter varje kontextsammanfattning. Rapportera under WA, WB, WC, exakt de och inga andra.

## Regler
- Som output/spec/477_tokenmanager_las.md ## Regler (las den). Inget mot produktionsservern (inga anrop, ingen ssh). Ingen kod andras; bara output/skydd_479/ och STATUS.md skrivs.
- Hemligheter: skriv ALDRIG ut ett varde. Vid fynd redovisas bara fil:rad och typ (t.ex. 'API-nyckel-liknande strang'). Las aldrig git credential, keychain, .git-credentials, lokal_hemligt/ eller .env-innehall (bara att filen finns och om den ar ignorerad av git).
- Inga nya beroenden installeras.

## WA — kod i webblasaren (punkt 6)
Lista allt som skickas till webblasaren under static/ (filer, storlek i byte). For eldstad.js, rivning.js, map.js m.fl.: vilken affarslogik ligger i klienten som en konkurrent kan kopiera rakt av (berakningar, regler, kommunlogik, texter, bilagelogik, faltlistor per kommun)? Gradera hog/medel/lag. Vad kraver serverns svar redan (regler i data/regler, kommunkrav, PDF)? Forslag: (a) flytta X till servern (lista, uppskattad storlek), (b) minifiering/forsvarning vid deploy (verktyg som redan finns pa Macen eller i Docker-bilden; annars ett utan nytt beroende i produktion), effekt pa tester (test_frontend_kontrakt m.fl. laser kallkoden). Skriv WEBBLASARE.
Nyckelord: WEBBLASARE.

## WB — atkomst och skrapning (punkt 7)
Kartlagg: vilka API-routar ar oppna utan pilotkod (lista route, metod, skydd), finns nagon begransning av antal anrop (rate limit) i appen eller i proxy/docker-compose-konfiguration som finns i repot, loggas IP/anvandare per anrop (utan personuppgifter i rapporten). Forslag: rate limit per pilotkod och IP (bibliotek som redan finns eller egen enkel middleware), larm vid onormalt manga anrop (logg-rad + mejl till Max forst efter beslut), robots.txt/sokmotorer. Uppskatta arbete per forslag. Skriv SKRAPNING.
Nyckelord: SKRAPNING.

## WC — kallkod och hemligheter (punkt 8), avslut
1. Ar GitHub-lagret MaxWallin/StartKlart privat? Kontrollera utan inloggningsuppgifter: curl -s -o /dev/null -w '%{http_code}' https://api.github.com/repos/MaxWallin/StartKlart (404 = privat eller finns ej for anonyma, 200 = PUBLIKT -> skriv det overst i rapporten).
2. Sok i git-historiken (git log -p --all, inte bara HEAD) efter hemlighetsliknande strangar (nyckel=, token, password, secret, Bearer, postgres://, AKIA, -----BEGIN) och efter filer som borde vara ignorerade (.env, lokal_hemligt/, *.pem). Redovisa bara fil, commit (kort hash) och typ — aldrig vardet. Kontrollera .gitignore och .dockerignore.
3. Vilka som har atkomst: lista git remote -v (utan token i URL; maskera allt mellan '//' och '@').
Sammanstall output/skydd_479/resultat.md: tabell Atgard | Skyddar mot | Arbete (h) | Kostnad | Kraver Max (ja/nej) | Rekommendation, hogst 15 rader, sorterad efter nytta/arbete. Commit med STATUS.md i SAMMA commit ('## Session 479 (2026-11-10) — Utredning skydd mot kopiering' overst, 'Senast uppdaterad: 2026-11-10 (session 479)', under 20000 byte). Push main. spegla_docs.py. granska.py --session 479 --bas <HEAD vid start, alla 40 tecken> sist; rapporten aven till output/korningar/479/rapport.md. Skriv ordet granska.
Nyckelord: granska.
