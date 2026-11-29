# Session 545 — Deploy av 544 (skorstenshojd: varningen 'uppfyller inte' vid avrundningsmarginal 0,005 m, fasadritning.py). Max godkanner i chatten. Dagtid/kvall.

Las om den har filen efter varje kontextsammanfattning. Rapportera under AGP, AGQ, AGR, AGS, AGT, exakt de och inga andra.

## Regler
Som output/spec/508b_deploy_499_509b.md ## Regler (las hela 508b-specen) med 545 i stallet for 508b, utan undantag: INGA mejl. ALDRIG 'cd' i Bash. Ingen Chrome, ingen Playwright mot produktionen. Neon-data for yttermatt skrevs redan i 529d (inga migrationer).

## Bakgrund
Produktion kor bd3da51 (deploy 543), serverns HEAD 6a8d0c0 (docs). Sedan dess pa main: 544 3b92aa1 och 'docs:'-commits (605b354). Cacheversion ?v=20261115a (544 rorde inte static). Fore bygget taggas bilden (startklart-web:fore545).

## AGP — forkontroll
Som 508b AAZ med: output/ko/544 har KLAR eller AVBRUTEN; beslutsloggen har en 'granskad'-rad for 544 (rad som borjar med tid och 'Claude'); annars STOPP. git log --oneline 6a8d0c0..HEAD: varje commit tillhor 544 eller ar 'docs:'; annat: STOPP. git diff --stat 6a8d0c0..HEAD -- migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore data/regler/ scripts/hooks/: tomt; annat: STOPP. Hela sviten med bash scripts/svit.sh 545.
STOPP-REGLER FOR SVITEN (alla galler): (1) errors > 0: STOPP. (2) skipped > 10: STOPP. (3) passed (SVIT RESULTAT, summa fas A + B) < 3803: STOPP. (4) failed > 0: kor VARJE fallen testfil om en gang med lokal server i samma lage som sviten; faller nagon igen: STOPP — inget mot servern, bara AGT. Undantag: tests/test_etiketter_overlapp_362.py, tests/test_steg3_355.py och tests/test_fasad_forhandsvisning_463.py far ga grona pa andra omkorningen (max 2) — redovisa. Natverk: faller nagot med 'Network is unreachable'/'No route to host' mot Neon, kor testfilen om en gang; gront = AVVIKELSE, inte STOPP.
Dessa maste ga grona (KUNDFLODE=1-server dar filen kraver det, kor separat efter sviten med bash scripts/server.sh start KUNDFLODE=1 och redovisa): test_cacheversion_519, test_skorsten_bredd_529, test_innervagg_knappar_528b, test_pil_etikett_531, test_sidnamn_532, test_trakt_exempel_533, test_planritning_namnruta_537, test_namnruta_kommun_538, test_kh_kundflode_522, de 8 filerna fran 539 tests/test_pdf_layout_370.py (540), tests/test_mejl_kund_541.py, tests/test_mejl_kund_541_playwright.py och tests/test_mejl_kund_542.py (KUNDFLODE=1, MEJL_TRANSPORT=mock), tests/test_skorstenshojd_544.py.
Visa FAS A/B1/B2/B RESULTAT, SVIT RESULTAT, -rs-raderna och passed jamfort med 3803.
Nyckelord: passed.

## AGQ — deploy
Som 508b ABA med serverns HEAD 6a8d0c0 och tag fore545 (kommandona i prompten, i ordning). ls i containern som 508b ABA.
MEJLKONTROLL FORE BYGGET (kommandona i prompten): MEJL_TRANSPORT pa servern far inte vara 'mock' ('mock': STOPP, inget mer mot servern, bara AGT). CF_EMAIL_TOKEN: bara 'finns'/'saknas' skrivs ut, aldrig vardet. KUNDFLODE ska vara 1. Visa vilka rader i docker-compose-filerna som namner output (bestandig volym for output/kund_lankar och korningsmapparna); saknas volym = AVVIKELSE, inte STOPP. Efter bygget: KUNDFLODE och MEJL_TRANSPORT igen (samma krav).
Nyckelord: migrations.

## AGR — kontroll efter deploy (requests, inga mejl, ingen webblasare)
Som 508b ABB (a)-(d) under output/e2e_prod_545/ (mall output/e2e_prod_524/, samma Lahall 12:9-fall, Taby). Dessutom:
(e) GET / (med pilotkod): alla script/link ?v= = vardet i index.html pa main; index.html har placeholder 't.ex. BRYGGAN' for eld-trakt och ingen 'STOCKHOLM'-placeholder; eldstad.js (med ?v=) innehaller 'Justera skorsten', 'Justera tak', 'innervagg_avstand_m' och 'Vänster och höger räknas när du står framför eldstaden'; index.html har knappen id eld-kund-btn med texten 'Skicka handlingarna till kunden' och zip-lanken finns kvar.
(f) GET /api/produkter/skorsten/modeller?varumarke=NVI (med pilotkod): NVI 3000 har yttermatt_bredd_m 0.224.
(g) generate som (a) med sk_produkt_id = NVI 3000 (5d2268ef-2d06-467a-b86d-269decc8b6a1), innervagg ja, sida 'hoger', innervagg_avstand_m {'hoger': 0.60}: zip:ens planritning innehaller 'PLANRITNING', 'A-01', 'Täby kommun', '0,60 m' och 'sett framifrån', ingen 'Stockholm'; fasadritningen innehaller 'Skorsten 0,22 m' och 'Täby kommun'. Rendera planritningen och fasadens blad 1 (120 dpi), oppna VARJE med Read och beskriv.
(h) skorstens-DoP i zip:en: sha256 = registret (som 524 (g)).
(i) POST /api/mejl/kund/skicka med ogiltig e-post ('a b@x') ger 4xx med svensk text och skickar inget.
(j) preview/generate med skarmbildens fall (output/spec/544_max_skarmbild.png: sadeltak 27 grader, vagg 2,70, befintlig skorsten 1,0 m over taket, NVI 3000, cc ca 0,77 m): fasad-meta uppfyllt = true och ANMARKNINGAR saknar 'Uppfyller inte kravet'; samma fall med 0,95 m: uppfyllt = false.
(a)-(j) ar krav for Status.
Nyckelord: e2e_prod_545.

## AGS — dokumenten
Som 508b ABC (session 545, samlad deploy 2026-11-15). 
Nyckelord: COMMITS.

## AGT — avslut
Som 508b ABD med --session 545 --bas 6a8d0c0.
Nyckelord: granska.
