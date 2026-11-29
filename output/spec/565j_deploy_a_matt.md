# Session 565j — Deploy av 562-562c, 565-565d, 565g, 565i, 567, 567b/567d, 567c, 567e, 567f (a-matt, eldstad pa golvet, schematisk rokkanal som alltid ritas, vinkel vid takfot, planritning utan brandavstand med matt utanfor, skorstenshojd BARA enligt NVI 3000 - gamla nock + 1,0 borttagen). Ersatter 562d, 565e, 565f och 565h (STOPP fore servern). Max godkannande i chatten 2026-11-19 11:36, 13:50, 14:35, 16:35 (DEPLOY_GODKAND).

Las om den har filen efter varje kontextsammanfattning. Rapportera under ANC, AND, ANE, ANF, ANG, exakt de och inga andra.

## Regler
Som output/spec/561c_deploy_555_560.md ## Regler (las hela 561c-specen och de specar den hanvisar till, 554 och 508b) med 565j i stallet for 561c, utan undantag: INGA mejl. ALDRIG 'cd' i Bash. Ingen Chrome, ingen Playwright mot produktionen. Inga migrationer.

## Bakgrund
Produktion = 2ff04bd (deploy 561c), VPS-HEAD V = c850042 (raden VPS i output/korningar/561c/rapport.md). Sedan dess pa main: 562 (169028a), 562b (dbba671), 562c (cfa28be), 565 (ee99d4e), 565b (dd48fae), 565c (1945b09), 565d (f99f236), 565g (4483b83), 565i (9e07e9d), 567 (95f151c), 567b+567d (9b1df51), 567c (f097197), 567e (52bcc43), 567f (573dfe9) och 'docs:'-commits. Claude granskade varje session och laste bilderna (output/korningar/567c/bilder/, 567f/steg4.png). Cacheversion ?v= = vardet i index.html pa main (20261118b eller senare). Fore bygget taggas bilden (startklart-web:fore565j).

## ANC — forkontroll
Som 561c AJC med: for 562, 562b, 562c, 565, 565b, 565c, 565d, 565g, 565i, 567, 567d, 567c, 567f: KLAR eller AVBRUTEN med rapportens sista rad 'SAMLAT: OK' (567b har SAMLAT: STOPP och slutfordes i 567d; 567e har SAMLAT: STOPP och slutfordes i 567f - bada godkanda). git log --oneline V..HEAD: varje commit tillhor 562, 562b, 562c, 565, 565b, 565c, 565d, 565g, 565i, 567, 567b+567d, 567c, 567e, 567f eller ar 'docs:'; annat: STOPP. git diff --stat V..HEAD -- migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore data/regler/ scripts/hooks/: bara data/regler/_sparrar/kanda_forekomster.json (567e, Max Regelandring godkand 19:40); annat: STOPP. SVITEN STARTAS EXAKT EN GANG (565e fick tre parallella korningar): fore start ska 'pgrep -fl svit.sh' vara tomt (annars STOPP). Starta med nohup ... & disown EN gang. Syns ingen process direkt: vanta 60 s och las /tmp/svit_565j.log - finns 'FAS A START' gar den, starta ALDRIG igen. Visar loggen fler an en 'FAS A START': STOPP. Hela sviten med bash scripts/svit.sh 565j (svitloggen ska ha 'SVIT MEJL_TRANSPORT=mock'), samma STOPP-REGLER som 554 (passed >= 3930).
Dessa maste ga grona separat efter sviten (default-server MEJL_TRANSPORT=mock respektive KUNDFLODE=1-server dar filen kraver det): alla filer i 561c AJC-listan samt tests/test_a_matt_562.py, tests/test_sparr3_utkast_434.py, tests/test_genomforing_410.py, tests/test_pdf_layout_370.py, tests/test_etiketter_overlapp_362.py, tests/test_planritning_namnruta_537.py, tests/test_planritning_565.py, tests/test_innervagg_etikett_361.py, tests/test_skorsten_hojd_559.py, tests/test_skorsten_bara_nvi_567.py, tests/test_pil_etikett_531.py, tests/test_fasadritning_tva_blad_501.py, tests/test_skorsten_nock_475.py, tests/test_rattning_411.py, tests/test_regelgaranti_434.py, tests/test_cacheversion_519.py, tests/test_hojdreglage_449.py, tests/test_fasad_steg2.py, tests/test_e2e_prod_194.py.
Nyckelord: passed.

## AND — deploy
Som 561c AJD med serverns HEAD = V (annat: STOPP, bara ANG) och tag fore565j. MEJLKONTROLL fore och efter bygget som 561c (MEJL_TRANSPORT=rest, KUNDFLODE=1).
Nyckelord: migrations.

## ANE — kontroll efter deploy (requests, inga mejl, ingen webblasare)
Som 561c AJE (a)-(n) under output/e2e_prod_565j/ (mall output/e2e_prod_561c/). (a)-(n) ska ge samma resultat som i 561c (utan genomforing ar allt oforandrat; (m) topp 4,25-4,40). Dessutom:
(o) preview + generate Lahall 12:9 sadeltak 27 grader, NVI 3000, med genomforing 1,5 m mot nock (genomforing_x/genomforing_y som i output/korningar/565d): meta a_matt_m = 1,5; skorsten_topp_m = NVI-krav (fall 1: over taktackning 1,00 +/- 0,05, over nock >= 0,4) och ALDRIG nock + 1,0 nar kravet ar lagre; fasadens PDF-text innehaller 'A-mått 1,50 m' och 'Rökkanal (invändig, schematisk)', 'monteringsanvisning' och 'Eldstad', och skorsten_topp_m = NVI-kravet (ALDRIG nock + 1,0); zip:ens 2_Planritning.pdf innehaller 'A-mått 1,50 m', 'A-01', '(schematisk)' och INTE 'Brandavstånd'. Rendera fasad blad 2 och planritningen (120 dpi), oppna VARJE med Read och beskriv: eldstaden pa golvet, vinkeln vid en takfot (inte vid skorstenen), lagespilarna raka med mattexter utanfor byggnaden, ingen text korsad av pil.
(p) samma med genomforing 1,5 m bort fran nock: fall 2, over taktackning 1,20 +/- 0,05, Not 1 innehaller lutningen (inte '0°').
(q) genomforing utanfor byggnaden ger 400 med svensk text.
(r) GET / : index.html innehaller 'Går skorstenen genom taket rakt ovanför eldstaden?' och forvalet ar Ja.
(s) generate Lahall utan genomforing: fasadens PDF-text innehaller 'Rökkanal (invändig, schematisk)' och 'Eldstad'; skorsten_topp_m = NVI-kravet; 'Skorsten över nock 1,00' forekommer inte. (t) samma anrop med extra formfalt skorsten_over_nock_m=1,0 ger exakt samma skorsten_topp_m (faltet ignoreras). (u) GET / : index.html innehaller inte 'eld-skorsten-over-nock'. Tar nagon av 561c:s kontroller (a)-(n) in skorsten_over_nock_m: skicka det inte och redovisa.
(a)-(u) ar krav for Status.
Nyckelord: e2e_prod_565j.

## ANF — dokumenten
Som 561c AJF (session 565j, deploy 2026-11-19).
Nyckelord: COMMITS.

## ANG — avslut
Som 561c AJG med --session 565j --bas V.
Nyckelord: granska.
