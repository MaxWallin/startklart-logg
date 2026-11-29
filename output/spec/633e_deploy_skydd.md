# Session 633e — Deploy av 631, 632, 632b + rattningen 633b (kopieringsskydd steg 1 del A+B). Ersatter 633 (STOPP i svit) och 633c (STOPP: 0d3cb2e saknades i listan). Max godkannande i chatten + DEPLOY_GODKAND (sha256 av prompt.md).

Las om den har filen efter varje kontextsammanfattning. Rapportera under AYV, AYW, AYX, AYY, AYZ, exakt de och inga andra.

## Regler
Som output/spec/585_deploy_577_584.md ## Regler, utan undantag: INGA mejl. ALDRIG 'cd' i Bash. Aldrig git stash. Ingen Chrome, ingen Playwright mot produktionen. Inga migrationer. Ingen andring av docker-compose. IP-adresser, pilotkoder, e-post, lanktoken och SPAR_SALT skrivs ALDRIG ut i klartext.

## Bakgrund
Produktion = fb207d8 (deploy 625), VPS-HEAD V = d9baa85 (625 AWV git pull, bara docs). Sedan dess pa main: 0d3cb2e + 34fc6fa (628 ff natt 627/627b: scripts/skordare_290, tests, output/kartlaggning_621), e40cc41 + 6685b1a + ce13f2d (631: pilotsparr pa /fastighet/search, /ortofoto, /validate, /generate, /submit/prepare; [spar]-logg; kod-id i PDF), 6f8657d + ffc360d (632: kommunkrav-vitlista, tak 40/12 per pilotkod och dygn), 862e549 (632b: TAK_UNDANTAG) 0c74f8a 633b (Request-injektion + cacheversion 20261125a), 633d (test 591 foljer cacheversionen) och 'docs:'-commits (bl.a. e87cc3e efter 633). Nya miljovariabler: SPAR_SALT (hemlig, slumpas pa servern), TAK_UNDANTAG (e2e-pilotkodens id, inte hemligt).

## AYV — forkontroll
Som 625 AWS. git log --oneline V..HEAD: varje commit ar en av ovan eller 'docs:'; annat: STOPP. output/ko/633d/KLAR och output/korningar/633d/rapport.md sista raden SAMLAT, annars STOPP. git diff --stat V..HEAD -- migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore data/regler/ scripts/hooks/: tom; annat: STOPP. Sviten EXAKT EN GANG (bash scripts/svit.sh 633e). STOPP-regel: passed >= 4300 OCH (failed == 0 ELLER (failed <= 2, varje fallet test ar tests/test_etiketter_overlapp_362.py eller tests/test_skorsten_nock_475.py, gront vid EN seriell omkorning mot KUNDFLODE=1-server)); allt annat: STOPP. Faller ett test som laser kommunkrav-svaret (falt utanfor vitlistan): STOPP och redovisa testet och faltet.
Separata grona: 625 AWS-listan samt tests/test_skydd_631.py, tests/test_skydd_632.py, tests/test_skydd_632b.py och de 12 filer som foll i 633 (lista i output/korningar/633/rapport.md).
Nyckelord: passed.

## AYW — miljo och deploy
Kommandona i prompten i ordning. Forst serverns HEAD = V (annat: STOPP, bara AYZ). env_file-kontrollen: star /opt/startklart-secrets/mejl.env INTE som env_file for web: STOPP fore taggning (inget byggs, bara AYZ). Miljokommandot ska skriva 2 (SPAR_SALT + TAK_UNDANTAG finns); annat: STOPP fore taggning. Sedan tag fore633e, pull + bygge. Efter bygget ska miljokontrollen visa SPAR_SALT=finns och TAK_UNDANTAG=finns; saknas: aterstall och STOPP. PILOTSPARR-vardet redovisas. migrate.py --dry-run: exakt 006 okord (kors INTE). ERROR/Traceback 10m fore och efter.
Nyckelord: migrations.

## AYX — kontroll efter deploy (requests, inga mejl, ingen webblasare)
Som 625 AWU (a)-(ak) under output/e2e_prod_633e/ (mall output/e2e_prod_625/; cacheversion ur main:s static/index.html), samma resultat (kanda AVVIKELSE h/k/l/ac). Dessutom:
(al) POST /fastighet/search och GET /ortofoto UTAN cookie: 401 om PILOTSPARR=1 (annars redovisa vardet - ingen STOPP).
(am) GET /api/actions/kommunkrav/0160 med e2e-cookie: nycklarna ar en delmangd av fasadritning_niva_per_rokkanal, fasad_rokkanal_typer, fasad_text; /api/actions/kommunkrav/_grund: 404.
(an) Efter genereringarna: [spar]-raderna i loggen (kommandot i prompten) - minst 1, kod= ar 10 hex-tecken, ingen klartext-IP.
(ao) Kontrollplan-PDF ur en generering med e2e-cookie innehaller 'sk' + 12 hex i metadata (Keywords/Subject); redovisa bara att den finns och langden, inte vardet.
(ap) Ingen 429 i nagon e2e-generering (TAK_UNDANTAG fungerar).
(a)-(ap) ar krav for Status. Spara fillistor i output/e2e_prod_633e/fillistor.json.
Nyckelord: e2e_prod_633e.

## AYY — dokumenten
Som 585 AQA (session 633e, deploy <datum>). STATUS.md: SPAR_SALT och TAK_UNDANTAG under Kanda rester (namn, inte varden).
Nyckelord: COMMITS.

## AYZ — avslut
Som 585 AQB med --session 633e --bas V.
Nyckelord: granska.
