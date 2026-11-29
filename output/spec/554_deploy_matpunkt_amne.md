# Session 554 — Deploy av 548 (skorstenshojd: matpunkt = verklig bredd + kundmejlets amne med fastighet). Max 'Godkanns' 2026-11-16 06:40 (B-546b+547b och B-amne). Dagtid. Omkorning av 549/550/552 (STOPP lokalt: Neon-DNS, PoolTimeout, mejltester i fas B utan mock; 551 vacker Neon, 553 ger fas B MEJL_TRANSPORT=mock). Max OK i chatten for 554.

Las om den har filen efter varje kontextsammanfattning. Rapportera under AHX, AHY, AHZ, AIA, AIB, exakt de och inga andra.

## Regler
Som output/spec/508b_deploy_499_509b.md ## Regler (las hela 508b-specen) med 554 i stallet for 508b, utan undantag: INGA mejl. ALDRIG 'cd' i Bash. Ingen Chrome, ingen Playwright mot produktionen. Neon-data for yttermatt skrevs redan i 529d (inga migrationer).

## Bakgrund
Produktion efter 545 = HEAD enligt output/korningar/545/rapport.md (raden VPS). Sedan dess pa main: 546 (bara docs, kodcommit saknas), 547 (STOPP, bara docs), 548, 551 (scripts: vack_neon), 553 (scripts: fas B mock) och 'docs:'-commits. Cacheversion ?v=20261115a. Fore bygget taggas bilden (startklart-web:fore554).

## AHX — forkontroll
Som 508b AAZ med: output/ko/545 har KLAR (eller AVBRUTEN med rapportens Status: OK i alla delar) och output/ko/548 har KLAR eller AVBRUTEN och output/korningar/548/rapport.md sista raden ar 'SAMLAT: OK'; annars STOPP. VPS-HEAD ur 545-rapporten (V) noteras. git log --oneline V..HEAD: varje commit tillhor 548, 551 eller 553 eller ar 'docs:' (546/547 har bara docs); annat: STOPP. git diff --stat V..HEAD -- migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore data/regler/ scripts/hooks/: tomt; annat: STOPP. Hela sviten med bash scripts/svit.sh 554. Kontrollera i svitloggen att fas B-servern har MEJL_TRANSPORT=mock (ps -E som i 553); annars STOPP fore pytest. Lokala serverloggen: 0 riktiga mejl.
STOPP-REGLER FOR SVITEN (alla galler): (1) errors > 0: STOPP. (2) skipped > 10: STOPP. (3) passed (SVIT RESULTAT, summa fas A + B) < 3890: STOPP. (4) failed > 0: kor VARJE fallen testfil om en gang med lokal server i samma lage som sviten; faller nagon igen: STOPP — inget mot servern, bara AIB. Undantag: tests/test_etiketter_overlapp_362.py, tests/test_steg3_355.py och tests/test_fasad_forhandsvisning_463.py far ga grona pa andra omkorningen (max 2) — redovisa. Natverk: faller nagot med 'Network is unreachable'/'No route to host'/'failed to resolve host'/'nodename nor servname'/'PoolTimeout' mot Neon, kor testfilen om en gang; gront = AVVIKELSE, inte STOPP. Stoppar sviten helt av samma orsak (fas B startar inte, eller errors > 0 bara av DB-pool-timeout): kontrollera med nslookup av Neon-vardnamnet, vanta tills det svarar (hogst 30 min) och kor bash scripts/svit.sh 554 EN gang till; galler da bara andra korningens resultat. Samma igen: STOPP.
Dessa maste ga grona (KUNDFLODE=1-server dar filen kraver det, kor separat efter sviten med bash scripts/server.sh start KUNDFLODE=1 och redovisa): test_cacheversion_519, test_skorsten_bredd_529, test_innervagg_knappar_528b, test_pil_etikett_531, test_sidnamn_532, test_trakt_exempel_533, test_planritning_namnruta_537, test_namnruta_kommun_538, test_kh_kundflode_522, de 8 filerna fran 539 tests/test_pdf_layout_370.py (540), tests/test_mejl_kund_541.py, tests/test_mejl_kund_541_playwright.py och tests/test_mejl_kund_542.py (KUNDFLODE=1, MEJL_TRANSPORT=mock), tests/test_skorstenshojd_544.py, tests/test_matpunkt_546.py, tests/test_not_under_nock_496.py, tests/test_fasad_nvi3000_408.py, tests/test_amne_548.py (KUNDFLODE=1, MEJL_TRANSPORT=mock).
Visa FAS A/B1/B2/B RESULTAT, SVIT RESULTAT, -rs-raderna och passed jamfort med 3890.
Nyckelord: passed.

## AHY — deploy
Som 508b ABA med serverns HEAD = V (ur 545-rapporten; annat: STOPP, bara AIB) och tag fore554 (kommandona i prompten, i ordning). ls i containern som 508b ABA.
MEJLKONTROLL FORE BYGGET (kommandona i prompten): MEJL_TRANSPORT pa servern far inte vara 'mock' ('mock': STOPP, inget mer mot servern, bara AIB). CF_EMAIL_TOKEN: bara 'finns'/'saknas' skrivs ut, aldrig vardet. KUNDFLODE ska vara 1. Visa vilka rader i docker-compose-filerna som namner output (bestandig volym for output/kund_lankar och korningsmapparna); saknas volym = AVVIKELSE, inte STOPP. Efter bygget: KUNDFLODE och MEJL_TRANSPORT igen (samma krav).
Nyckelord: migrations.

## AHZ — kontroll efter deploy (requests, inga mejl, ingen webblasare)
Som 508b ABB (a)-(d) under output/e2e_prod_554/ (mall output/e2e_prod_524/, samma Lahall 12:9-fall, Taby). Dessutom:
(e) GET / (med pilotkod): alla script/link ?v= = vardet i index.html pa main; index.html har placeholder 't.ex. BRYGGAN' for eld-trakt och ingen 'STOCKHOLM'-placeholder; eldstad.js (med ?v=) innehaller 'Justera skorsten', 'Justera tak', 'innervagg_avstand_m' och 'Vänster och höger räknas när du står framför eldstaden'; index.html har knappen id eld-kund-btn med texten 'Skicka handlingarna till kunden' och zip-lanken finns kvar.
(f) GET /api/produkter/skorsten/modeller?varumarke=NVI (med pilotkod): NVI 3000 har yttermatt_bredd_m 0.224.
(g) generate som (a) med sk_produkt_id = NVI 3000 (5d2268ef-2d06-467a-b86d-269decc8b6a1), innervagg ja, sida 'hoger', innervagg_avstand_m {'hoger': 0.60}: zip:ens planritning innehaller 'PLANRITNING', 'A-01', 'Täby kommun', '0,60 m' och 'sett framifrån', ingen 'Stockholm'; fasadritningen innehaller 'Skorsten 0,22 m' och 'Täby kommun'. Rendera planritningen och fasadens blad 1 (120 dpi), oppna VARJE med Read och beskriv.
(h) skorstens-DoP i zip:en: sha256 = registret (som 524 (g)).
(i) POST /api/mejl/kund/skicka med ogiltig e-post ('a b@x') ger 4xx med svensk text och skickar inget.
(j) preview/generate med skarmbildens fall (output/spec/544_max_skarmbild.png: sadeltak 27 grader, vagg 2,70, befintlig skorsten 1,0 m over taket, NVI 3000, cc ca 0,77 m): fasad-meta uppfyllt = true, skorsten_over_takbelaggning_m = 1,0 och ANMARKNINGAR saknar 'Uppfyller inte kravet'; samma fall med 0,95 m: uppfyllt = false.
(k) Finns arende.json i zip:en fran (a): den innehaller fastighet 'LAHÄLL 12:9'. Finns den inte i zip:en: AVVIKELSE, inte STOPP (inga extra kommandon mot servern).
(a)-(j) ar krav for Status.
Nyckelord: e2e_prod_554.

## AIA — dokumenten
Som 508b ABC (session 554, samlad deploy 2026-11-15). 
Nyckelord: COMMITS.

## AIB — avslut
Som 508b ABD med --session 554 --bas V.
Nyckelord: granska.
