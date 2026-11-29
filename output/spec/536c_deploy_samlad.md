# Session 536c — Samlad deploy (omtag av 536b + 540 + 541 + 541b mejlfunktion i kundflodet) av main (dagens arbete 2026-11-14): 526 529b 529d (skorstensbredd ur data, justerbar, Justera skorsten/Justera tak), 528 528b (innervagg exakt avstand med - / +), 531 (etiketter vid ratt pil), 532 534 (vanster/hoger sett framifran + vaderstreck), 533 (exempeltrakt BRYGGAN), 537 538 (planritning: namnruta, norrpil, skalstock, ingen default-kommun). 540 (hornfall etiketter), 541 + 541b (kundflodet: Skicka handlingarna till kunden, zip kvar). Max B-536 2026-11-14 16:15 + B-536c 2026-11-15 06:40 (inkl. ETT testmejl efter deploy, bara till info@startklart.ai). Dagtid.

Las om den har filen efter varje kontextsammanfattning. Rapportera under AFW, AFX, AFY, AFZ, AGA, exakt de och inga andra.

## Regler
Som output/spec/508b_deploy_499_509b.md ## Regler (las hela 508b-specen) med 536c i stallet for 508b, MED UNDANTAGET att exakt ett mejl skickas i AFY (j). ALDRIG 'cd' i Bash. Ingen Chrome, ingen Playwright mot produktionen. Neon-data for yttermatt skrevs redan i 529d (inga migrationer).

## Bakgrund
Produktion kor a9bf157 (deploy 524), serverns HEAD 424ee8f (docs). Sedan dess pa main: 526 0e66158, 528 7407f34, 528b 80d8c7a, 529b c35c31c, 529d e78c6f4, 531 259c9d3, 532 7e5f0b2 (commit-hash i git log), 533 75d2dc8 (commit-hash i git log), 534 b4f9d82, 537 (git log), 538 a2bd716, 539 b42dc73 (bara tester), 540 aae801a, 541 (git log, HEAD 3d2458b), 541b (git log, HEAD 2580de5) och 'docs:'-commits. Cacheversion senast ?v=20261115a (541) — kontrollera i index.html vilket varde som galler och anvand det i AFB. Fore bygget taggas bilden (startklart-web:fore536c).

## AFW — forkontroll
Som 508b AAZ med: output/ko/526, 528, 528b, 529b, 529d, 531, 532, 533, 534, 537, 538, 539, 540, 541, 541b har KLAR eller AVBRUTEN; beslutsloggen har en 'granskad'-rad for var och en (rad som borjar med tid och 'Claude'), annars STOPP. git log --oneline 424ee8f..HEAD: varje commit tillhor nagon av sessionerna ovan eller ar 'docs:'; annat: STOPP. git diff --stat 424ee8f..HEAD -- migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore data/regler/ scripts/hooks/: tomt; annat: STOPP. Hela sviten med bash scripts/svit.sh 536c. Jamfor med output/korningar/536/rapport.md (23 failed i 8 filer) — de 8 filerna maste nu ga grona.
STOPP-REGLER FOR SVITEN (alla galler): (1) errors > 0: STOPP. (2) skipped > 10: STOPP. (3) passed (SVIT RESULTAT, summa fas A + B) < 3803: STOPP. (4) failed > 0: kor VARJE fallen testfil om en gang med lokal server i samma lage som sviten; faller nagon igen: STOPP — inget mot servern, bara AGA. Undantag: tests/test_etiketter_overlapp_362.py, tests/test_steg3_355.py och tests/test_fasad_forhandsvisning_463.py far ga grona pa andra omkorningen (max 2) — redovisa. Natverk: faller nagot med 'Network is unreachable'/'No route to host' mot Neon, kor testfilen om en gang; gront = AVVIKELSE, inte STOPP.
Dessa maste ga grona (KUNDFLODE=1-server dar filen kraver det, kor separat efter sviten med bash scripts/server.sh start KUNDFLODE=1 och redovisa): test_cacheversion_519, test_skorsten_bredd_529, test_innervagg_knappar_528b, test_pil_etikett_531, test_sidnamn_532, test_trakt_exempel_533, test_planritning_namnruta_537, test_namnruta_kommun_538, test_kh_kundflode_522, de 8 filerna fran 539 tests/test_pdf_layout_370.py (540), tests/test_mejl_kund_541.py och tests/test_mejl_kund_541_playwright.py (KUNDFLODE=1, MEJL_TRANSPORT=mock).
Visa FAS A/B1/B2/B RESULTAT, SVIT RESULTAT, -rs-raderna och passed jamfort med 3803.
Nyckelord: passed.

## AFX — deploy
Som 508b ABA med serverns HEAD 424ee8f och tag fore536c (kommandona i prompten, i ordning). ls i containern som 508b ABA.
MEJLKONTROLL FORE BYGGET (kommandona i prompten): MEJL_TRANSPORT pa servern far inte vara 'mock' (tomt eller 'rest' = OK; 'mock': STOPP, inget mer mot servern, bara AGA). CF_EMAIL_TOKEN: bara 'finns'/'saknas' skrivs ut, aldrig vardet; 'saknas' = AVVIKELSE (deploy fortsatter, AFY (j) hoppas over och redovisas). KUNDFLODE ska vara 1. Visa vilka rader i docker-compose-filerna som namner output (bestandig volym for output/kund_lankar och korningsmapparna); saknas volym = AVVIKELSE, inte STOPP. Efter bygget: KUNDFLODE och MEJL_TRANSPORT igen (samma krav).
Nyckelord: migrations.

## AFY — kontroll efter deploy (requests, ett enda testmejl i (j), ingen webblasare)
Som 508b ABB (a)-(d) under output/e2e_prod_536c/ (mall output/e2e_prod_524/, samma Lahall 12:9-fall, Taby). Dessutom:
(e) GET / (med pilotkod): alla script/link ?v= = vardet i index.html pa main; index.html har placeholder 't.ex. BRYGGAN' for eld-trakt och ingen 'STOCKHOLM'-placeholder; eldstad.js (med ?v=) innehaller 'Justera skorsten', 'Justera tak', 'innervagg_avstand_m' och 'Vänster och höger räknas när du står framför eldstaden'; index.html har knappen id eld-kund-btn med texten 'Skicka handlingarna till kunden' och zip-lanken finns kvar.
(f) GET /api/produkter/skorsten/modeller?varumarke=NVI (med pilotkod): NVI 3000 har yttermatt_bredd_m 0.224.
(g) generate som (a) med sk_produkt_id = NVI 3000 (5d2268ef-2d06-467a-b86d-269decc8b6a1), innervagg ja, sida 'hoger', innervagg_avstand_m {'hoger': 0.60}: zip:ens planritning innehaller 'PLANRITNING', 'A-01', 'Täby kommun', '0,60 m' och 'sett framifrån', ingen 'Stockholm'; fasadritningen innehaller 'Skorsten 0,22 m' och 'Täby kommun'. Rendera planritningen och fasadens blad 1 (120 dpi), oppna VARJE med Read och beskriv.
(h) skorstens-DoP i zip:en: sha256 = registret (som 524 (g)).
(i) POST /api/mejl/kund/skicka med ogiltig e-post ('a b@x') ger 4xx med svensk text och skickar inget.
(j) ETT testmejl, bara om CF_EMAIL_TOKEN finns: POST /api/mejl/kund/skicka med run_id fran (g), kund_epost exakt info@startklart.ai, meddelande 'Testmejl deploy 536c'. Exakt ett anrop, ingen omkorning vid fel (redovisa svaret). Redovisa status, leveranssatt (bilagor/lank) och storlek. Ingen annan mottagare, aldrig.
(a)-(i) ar krav for Status; (j) redovisas (Claude kontrollerar mottaget mejl i Gmail).
Nyckelord: e2e_prod_536c.

## AFZ — dokumenten
Som 508b ABC (session 536c, samlad deploy 2026-11-15). STATUS Kanda rester: rate-limit in-memory; _OUTPUT_DIR vs config.OUTPUT_DIR i routes/mejl.py (541b Forslag).
Nyckelord: COMMITS.

## AGA — avslut
Som 508b ABD med --session 536c --bas 424ee8f.
Nyckelord: granska.
