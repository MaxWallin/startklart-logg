# Session 562d — Deploy av 562/562b/562c (a-matt: genomforing i tak pa annat stalle, streckad invandig rokkanal, NVI-hojd fran genomforingen). Max 2026-11-18 21:25: 'Kor allt ikvall och i natt. Mitt godkannande galler allt for deploy osv' (DEPLOY_GODKAND).

Las om den har filen efter varje kontextsammanfattning. Rapportera under AJY, AJZ, AKA, AKB, AKC, exakt de och inga andra.

## Regler
Som output/spec/561c_deploy_555_560.md ## Regler (las hela 561c-specen och de specar den hanvisar till, 554 och 508b) med 562d i stallet for 561c, utan undantag: INGA mejl. ALDRIG 'cd' i Bash. Ingen Chrome, ingen Playwright mot produktionen. Inga migrationer.

## Bakgrund
Produktion = 2ff04bd (deploy 561c), VPS-HEAD V = c850042 (raden VPS i output/korningar/561c/rapport.md). Sedan dess pa main: 562 (169028a), 562b (dbba671), 562c (cfa28be) och 'docs:'-commits. Claude granskade 562c 2026-11-19 00:30 och laste bilderna i output/korningar/562c/bilder/ (Not 1 26,5 grader, vinkelbage, teckenforklaring utanfor byggnaden, NVI-hojd med genomforing). Cacheversion ?v= = vardet i index.html pa main (20261118b eller senare). Fore bygget taggas bilden (startklart-web:fore562d).

## AJY — forkontroll
Som 561c AJC med: output/ko/562 KLAR; 562b och 562c AVBRUTEN eller KLAR med rapportens sista rad 'SAMLAT: OK'. git log --oneline V..HEAD: varje commit tillhor 562, 562b, 562c eller ar 'docs:'; annat: STOPP. git diff --stat V..HEAD -- migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore data/regler/ scripts/hooks/: tomt; annat: STOPP. Hela sviten med bash scripts/svit.sh 562d (svitloggen ska ha 'SVIT MEJL_TRANSPORT=mock'), samma STOPP-REGLER som 554 (passed >= 3930).
Dessa maste ga grona separat efter sviten (default-server MEJL_TRANSPORT=mock respektive KUNDFLODE=1-server dar filen kraver det): alla filer i 561c AJC-listan samt tests/test_a_matt_562.py, tests/test_sparr3_utkast_434.py, tests/test_genomforing_410.py, tests/test_pdf_layout_370.py, tests/test_etiketter_overlapp_362.py, tests/test_planritning_namnruta_537.py.
Nyckelord: passed.

## AJZ — deploy
Som 561c AJD med serverns HEAD = V (annat: STOPP, bara AKC) och tag fore562d. MEJLKONTROLL fore och efter bygget som 561c (MEJL_TRANSPORT=rest, KUNDFLODE=1).
Nyckelord: migrations.

## AKA — kontroll efter deploy (requests, inga mejl, ingen webblasare)
Som 561c AJE (a)-(n) under output/e2e_prod_562d/ (mall output/e2e_prod_561c/). (a)-(n) ska ge samma resultat som i 561c (utan genomforing ar allt oforandrat; (m) topp 4,25-4,40). Dessutom:
(o) preview + generate Lahall 12:9 sadeltak 27 grader, NVI 3000, med genomforing 1,5 m mot nock (genomforing_x/genomforing_y som i output/korningar/562c): meta a_matt_m = 1,5; skorsten_topp_m = NVI-krav (fall 1: over taktackning 1,00 +/- 0,05, over nock >= 0,4) och ALDRIG nock + 1,0 nar kravet ar lagre; fasadens PDF-text innehaller 'A-mått 1,50 m' och 'Rökkanal (invändig, dold)'; zip:ens 2_Planritning.pdf innehaller 'A-mått 1,50 m' och 'A-01'. Rendera fasad blad 2 och planritningen (120 dpi), oppna VARJE med Read och beskriv.
(p) samma med genomforing 1,5 m bort fran nock: fall 2, over taktackning 1,20 +/- 0,05, Not 1 innehaller lutningen (inte '0°').
(q) genomforing utanfor byggnaden ger 400 med svensk text.
(r) GET / : index.html innehaller 'Går skorstenen genom taket rakt ovanför eldstaden?' och forvalet ar Ja.
(a)-(r) ar krav for Status.
Nyckelord: e2e_prod_562d.

## AKB — dokumenten
Som 561c AJF (session 562d, deploy 2026-11-19).
Nyckelord: COMMITS.

## AKC — avslut
Som 561c AJG med --session 562d --bas V.
Nyckelord: granska.
