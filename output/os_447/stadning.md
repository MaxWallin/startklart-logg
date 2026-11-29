# Backlogstadning session 447 (144 punkter, 2026-11-07)

## KLAR (27)

| id | prio | rubrik (fork.) | bevis / kort | dubblett_av |
|----|------|----------------|--------------|-------------|
| SK-B002 | 1 | 444 kvalitetspass för docs/os/ (442): varje kategori läses mot källorna, fel och | git_log 6f8db29 docs: StartKlart OS kvalitetspass (session 444)  444 kvalitetspass for docs/os/ klar; bevis commit 6f8db29 |  |
| SK-B014 | 1 | 436 KLAR 368fe6f -> 439 rivningens UI-bedömning KOR -> deploy 437b (429-439, hel | git_log 368fe6f (436) + output/beslutslogg.md:166 deploy 446 Godkanns + STATUS.md:11  436 KLAR, 439 KLAR, deploy 446 (429-445) klar 2026-11- |  |
| SK-B016 | 1 | Köns behörigheter tillåter Write i .claude/agents/ + .claude/skills/ + regel i C | CLAUDE.md 'Nekas ett verktyg: ga aldrig runt det via bash eller python — STOPP och redovisa (Max 2026-11-07)'  Regel i CLAUDE.md pa plats (s |  |
| SK-B018 | 1 | Införande i ordning: (1) 429 regelinventering KLAR + 431 lagtexter/verifiering K | output/beslutslogg.md:166 deploy 446 Godkanns (429-445) + STATUS.md:11  429-445 deployade i 446 den 2026-11-07 |  |
| SK-B024 | 1 | Befintlig skorstens verkliga höjd kontrolleras mot NVI 3000, gul varning om för  | git_log 6a1034c 424: befintlig skorstens hojd matas in, ritas och provas mot NVI 3000  424 implementerade befintlig-hojd mot NVI 3000, deplo |  |
| SK-B029 | 1 | 409: A-punkten (sneddragning: var skorstenen går genom taket om den inte går rak | output/arkiv/backlog_klara.md:8 KLAR 410 17013ec + 411 sneddragning (A-punkten) + 409 skalfel  409/410/411 KLAR; A-punkten och befintlig hoj |  |
| SK-B031 | 2 | A-punkten: beräkna avstånd eldstad -> skorstenens genomföring i tak (sneddragnin | output/arkiv/backlog_klara.md:8 KLAR 410 17013ec sneddragning (A-punkten)  A-punkten (sneddragning) implementerad i 410 | SK-B029 |
| SK-B033 | 1 | 'Ny invändig rökkanal' valbar igen (som före 396) | docs/status_arkiv.md:274 Session 403 (2026-11-05) — Ny invandig rokkanal valbar igen  403 KLAR 26993fd; ingar i deploy 446 |  |
| SK-B038 | 1 | Fyra ändringar: Bygga nytt bort från startsidan, Ny invändig rökkanal = Kommer s | output/beslutslogg.md:88 deploy 399 godkand (395-398: Bygga nytt bort, etc); commit 65d0133  395-398 KLAR, deploy 399 2026-11-04 21:00 |  |
| SK-B040 | 1 | Läsande e2e i produktion efter deploy 390 | output/beslutslogg.md:83 394 godkand: e2e fem kommuner OK, fasadritning i zip  394 lasande e2e efter deploy 390 (fem OK) |  |
| SK-B042 | 1 | Rökrörsdiameter i faktarutan för alla Contura (150 mm, Contura-svar) + sektionen | output/beslutslogg.md:78 deploy 390 godkand (384-388); commit 35dbb31  384-388 Contura-rokror klar, deploy 390 2026-11-04 |  |
| SK-B044 | 2 | Läsande e2e i produktion efter deploy 390 (spec 382 behöver uppdateras: bas cc12 | output/beslutslogg.md:83 394 godkand: e2e fem kommuner OK efter deploy 390  394 lasande e2e till motet 2026-11-05 utford | SK-B040 |
| SK-B051 | 1 | Rättning 370: rumsnamn över/utanför ytterväggen vid hörn och notch, '0,0 m' på v | git_log 0af7e1f + output/arkiv/backlog_klara.md:19 KLAR 2026-11-03 16:25 deploy 373  372 rattning 370 KLAR, deployad i 373 |  |
| SK-B052 | 1 | PDF vid eldstad i hörn (367 plan_horn): pil-etiketter '0,0 m' långt från eldstad | output/beslutslogg.md:49 deploy 373 (367-372) + commit 0af7e1f  370 PDF-rester KLAR, 367-372 deployade i 373 | SK-B051 |
| SK-B053 | 1 | Steg 3 på dator: flamman bredvid eldstaden, A mitt i huset (iPhone rätt); pil oc | git_log deca4ee (367), a31a54f (368), 16af57a (369); deploy 373  366-369 KLAR, deploy 373 (367-372) 2026-11-03 |  |
| SK-B054 | 1 | Planritningen/steg 3: avståndspilen går till vald innervägg i stället för att ko | git_log 16af57a feat(session369): pil till vald innervagg  369 KLAR 16af57a, deploy 373 |  |
| SK-B055 | 2 | Planritning: rumsnamnet ritas delvis över ytterväggen när eldstaden står vid en  | docs/status_arkiv.md:489 Session 372 — rumsnamn och etiketter inom huset, deployad i 373  372 rattade rumsnamn-placeringen (Lahall notch) |  |
| SK-B057 | 1 | Rättningar efter 360: innerväggsetiketter i canvas, PDF-rad under legenden, A mo | git_log 88af5cb (361), 15b25fe (362); docs/status_arkiv.md:577 deploy 364  361-363 KLAR, deploy 364 (2f80475) 2026-11-02 |  |
| SK-B060 | 1 | Tio justeringar i eldstadsflödet (byggnadsval + karta i steg 1, ',' -> ':', fast | output/beslutslogg.md:23 deploy 359 (353-356+358) godkand 2026-11-01  Tio justeringar (352-356+358) deployade i 359 |  |
| SK-B078 | 1 | VPS: apt upgrade (~55 paket) + omstart (reboot-required finns) | output/arkiv/beslutslogg_2026-10.md:337 deploy 298 (290-297 + apt upgrade + omstart av VPS)  apt upgrade + VPS-omstart utford i deploy 298 2 |  |
| SK-B093 | 3 | Specmallen: säg uttryckligen att gallra_lokalt.py --radera enligt CLAUDE.md är t | output/arkiv/backlog_klara.md:104 KLAR 2026-10-23 (252, efff8cb)  252 skrev in regel i specmallen om radering/gallring |  |
| SK-B102 | 2 | En källa för kommunkod → namn: generera KOMMUNNAMN och kommuner.js ur config/kom | output/arkiv/backlog_klara.md:113 KLAR 2026-10-21 Session 241 (e0f876e): KOMMUNNAMN 0117/0115; deployad 242  241 e0f876e deployad i 242 |  |
| SK-B106 | 1 | Specmallen: döda aldrig processer utanför Playwrights Chromium (233 stängde Max  | output/arkiv/backlog_klara.md:5 KLAR 413 d2fea6d: Hook + CLAUDE.md-regel mot git credential/keychain/pkill  413 lade hook + CLAUDE.md-regel: |  |
| SK-B124 | 2 | CLAUDE.md nära 30 000 byte (133 fick korta sitt tillägg) | STATUS.md:11 CLAUDE.md under 12 000 byte + skills (session 438/440); git_log 438/440  CLAUDE.md flyttad till skills, nu under 12 000 byte (4 |  |
| SK-B130 | 1 | STATUS Nästa 1 inaktuell (säger att 120 inte är deployad) | STATUS.md:11 Nasta 1 beskriver commit 8aaf848 sedan 2026-11-07 (session 446)  STATUS Nasta 1 uppdaterad; namner nu kundflode + commit 8aaf84 |  |
| SK-B134 | 2 | fasad_rokkanal_typer i kommunkrav.py (0160 och DEFAULT) får befintlig så att fal | STATUS.md:19 Session 128 synkar scripts/pilotklart.py:62 fasad_rokkanal_typer=['invandig','utanpaliggande','befintlig']  fasad_rokkanal_type |  |
| SK-B137 | 2 | Prompter: raden 'Tillatna testandringar:' när Max tillåter teständring, så att s | output/arkiv/backlog_klara.md:73 KLAR 2026-10-27 (290+291 main 3bbc828): Tillatna-raden med nodeid + sparr mot testskrivning  290+291 lade T |  |

## INAKTUELL (0)

| id | prio | rubrik (fork.) | bevis / kort | dubblett_av |
|----|------|----------------|--------------|-------------|

## KVAR (117)

| id | prio | rubrik (fork.) | bevis / kort | dubblett_av |
|----|------|----------------|--------------|-------------|
| SK-B001 | 2 | Rättning efter 443: 'PBL' före '9 kap. 45 §'; byggnadsarean ur vald byggnad (LM) | Rattning efter 443: PBL-ordning + byggnadsarean; inget pataglig evidens pa att detta ar gjort |  |
| SK-B003 | 2 | Kön: bevakaren ignorerar mappar med bokstav (439b) | Konens bevakare ignorerar NNNb-mappar; ej atgardat |  |
| SK-B004 | 2 | Fasadritning bara vid utanpåliggande skorsten (kunden beställer från kommunen sa | Fasadritning bara vid utanpaliggande skorsten; utredning per kommun saknas |  |
| SK-B005 | 1 | Åkersberga Vedspisar: murade spisar får stå invid vägg, andra kaminer och rökrör | Akersberga Vedspisar murade spisar; utredning kvar |  |
| SK-B006 | 3 | Fasad: fasadmaterial (träpanel/puts m.m.) och takutsprång (t.ex. 20 cm) som fält | Fasadmaterial och takutsprang som falt; ny funktion |  |
| SK-B007 | 3 | Google Maps för fasadritning och takform? | Google Maps for fasadritning; utredning oppen |  |
| SK-B008 | 3 | Boverkets data som indata? | Boverkets data som indata; utredning oppen |  |
| SK-B009 | 2 | Planläge för Claude före bygge (Claude Code plan mode) | Planlage for Claude Code; forslag ej beslutat |  |
| SK-B010 | 1 | Testa effektivare utan att gå mot produktion: testmiljö (staging) med egen billi | Testmiljo staging; Max beslut utestar |  |
| SK-B011 | 1 | Oberoende av Macen: kartlägg allt som bara finns/körs på Macen (kön/launchd, lok | Oberoende av Macen kartlaggning; Max beslut utestar |  |
| SK-B012 | 1 | StartKlart OS (claude.ai-app, chatt per kategori): steg 1 kunskapsindex docs/os/ | StartKlart OS steg 2 app + steg 3 synk kvarstar (steg 1 KLAR i 442) |  |
| SK-B013 | 1 | Ny arbetsstruktur steg 3 (filstruktur output/STRATEGI.md, ARBETSSATT.md, spar/*/ | Arbetsstruktur steg 3 (STRATEGI.md, spar/LAGE.md) och steg 4 kvar; CLAUDE.md delvis (438/440) |  |
| SK-B015 | 2 | Kön: bevakaren håller Macen vaken under körning (caffeinate -i -w <pid>) | Caffeinate for bevakaren; ej atgardat |  |
| SK-B017 | 2 | BBR (BFS 2011:6), EKS, BFS 2024:7/2024:8 saknas i källbiblioteket (Boverkets för | BBR/BFS 2024:7-8 PDF saknas; Max laddar ner |  |
| SK-B019 | 2 | Steg 4-bilden i e2e 428 (0160) visar takform 'Valmat tak' markerad trots --takfo | Utred takform-markering i e2e 428; ej atgardat |  |
| SK-B020 | 2 | Läsande e2e Danderyd (0162) i produktion efter deploy 428 (goto-timeout x2 i 428 | Lasande e2e Danderyd efter 428; ej utfort |  |
| SK-B021 | 2 | scripts/e2e_prod.py: fyll fältet befintlig_skorsten_hojd_over_tak_m (t.ex. --bef | e2e_prod.py --befintlig-hojd; ej atgardat |  |
| SK-B022 | 3 | Skalkontroll planritning i produktion: mät en känd yttervägg i 2_Planritning.pdf | Skalkontroll planritning mot LM-polygon; ej atgardat |  |
| SK-B023 | 3 | test_frontend_klick::test_max_handlingar_tom_localstorage faller i Chrome utan i | Gor test_frontend_klick hermetisk som 416; ej atgardat |  |
| SK-B025 | 2 | takplansritning: PNG med bbox_inches=tight | takplansritning bbox_inches=tight; ej atgardat |  |
| SK-B026 | 1 | Mått för sneddragning: fritt avstånd skorsten-nockbalk och skorsten-yttervägg, s | Matt for sneddragning (fritt avstand); utkast i regelregistret pagar |  |
| SK-B027 | 2 | Hög fri skorsten (t.ex. 2,3 m vid 45 gr tak långt från nock): krävs stagning/til | Hog fri skorsten stagning; regelfraga kvar |  |
| SK-B028 | 2 | Fasadritningens NVI-rad är 5 pt grå och roterad vid sidkanten | NVI-rad 5 pt gra roterad; ej atgardat |  |
| SK-B030 | 1 | Regelregister + bevakning av regelverk (källa, version, ikraft, senast kontrolle | Regelregister + bevakning; Max avvaktar |  |
| SK-B032 | 2 | Kommunernas byggarkiv (plan- och fasadritningar bakom BankID) | Kommunernas byggarkiv bakom BankID; kartlaggning kvar |  |
| SK-B034 | 3 | Steg 3: etiketterna 0,6/1,6 m täcker eldstaden delvis när den står nära ytterväg | Steg 3 etiketter 0,6/1,6 m tacker eldstaden; ej atgardat |  |
| SK-B035 | 2 | 'Nyinstallation av eldstad' (static/index.html #eld-atgard, data-value installat | Nyinstallation av eldstad -> Kommer snart; kraver Max Godkanns |  |
| SK-B036 | 2 | Nattchatten skriver alltid output/natt/<datum>.md, även 'inget kört + skäl' (202 | Nattchatten skriver alltid natt/<datum>.md; ej atgardat |  |
| SK-B037 | 2 | Pilotkoder för Åkersberga Vedspisar och Eldabutiken Norrtälje | Pilotkoder for Akersberga/Eldabutiken; Max utestar |  |
| SK-B039 | 3 | Planritningens PDF, eldstad i hörn: vänstra '0,0 m'-etiketten strax utanför ytte | Planritningens PDF '0,0 m' utanfor yttervagg vid horn; ej atgardat |  |
| SK-B041 | 2 | tests/test_ag2_pilotrutan.py:95/:111 skippas när localhost:8000 inte är uppe vid | test_ag2_pilotrutan skippas utan localhost; ej atgardat |  |
| SK-B043 | 1 | Övriga Contura utan rökrörsdiameter: läs stosmåttet ur Contuas anvisningar; 150  | Ovriga Contura utan rokrorsdiameter; mejl till Contura utestar |  |
| SK-B045 | 2 | Kartläggningar: grep även efter rubriktexter/sektionsnamn i tests/ (375 missade  | Kartlaggningar grep rubriktexter; ej atgardat |  |
| SK-B046 | 3 | Steg 3 på dator: med två valda innerväggar hamnar en '< 1 m'-etikett en bit från | Steg 3 dator '<1 m'-etikett placering; ej atgardat |  |
| SK-B047 | 2 | Pilen visar '0,0 m' när raden säger '5 cm' (dm resp. cm nedåt). Förslag: pilar u | Pilar under 1 m i cm; Max beslutar text |  |
| SK-B048 | 2 | test_pdf_layout_370: de 4 planerade skip (ingen innervägg) gör om till parametri | test_pdf_layout_370 parametrisering; ej atgardat |  |
| SK-B049 | 3 | e2e_prod.py: läge som postar direkt mot /api/generate/eldstad med requests (373  | e2e_prod.py requests-lage; forslag 373; ej atgardat |  |
| SK-B050 | 3 | Gemensamma Playwright-hjälpare för lokala skärmbilder (scripts/ui_lokal_hjalpare | Gemensamma Playwright-hjalpare lokala skarmbilder; ej atgardat |  |
| SK-B056 | 2 | chrome_preflight: använd https://startklart.ai/health i stället för example.com  | chrome_preflight example.com -> startklart.ai; se aven 446 RE4 AVVIKELSE |  |
| SK-B058 | 3 | test_frontend_klick: räkna byggnadsval på kartan + 'Nästa' i steg 1 som handling | test_frontend_klick rakna byggnadsval/Nasta; ej atgardat |  |
| SK-B059 | 3 | map.js: slå ihop rivningens och eldstadens parallella kartfunktioner (354) till  | map.js slaihop rivning+eldstad kartfunktioner; ej atgardat |  |
| SK-B061 | 3 | Deployspec: e2e som eget jobb efter vila i stället för direkt efter sviten (343  | Deployspec e2e eget jobb; ej atgardat |  |
| SK-B062 | 3 | svit.sh: räkna även 'N errors' i SVIT RESULTAT och stoppa (342-rest); granska.py | svit.sh rakna 'N errors' och granska.py bas med extra tecken; ej atgardat |  |
| SK-B063 | 2 | Med KARTBAKGRUND=flygbild faller 4 rivningstester (238/260) | 4 rivningstester faller med KARTBAKGRUND=flygbild; ej atgardat |  |
| SK-B064 | 3 | Planritningen: rumsnamnet (VARDAGSRUM) ritas över ytterväggens linje när eldstad | Planritning VARDAGSRUM over yttervagg i utbyggnad; ej atgardat |  |
| SK-B065 | 3 | inner_coords även i rivningsflödet; fasa ut _eldPolygonInat (339 förslag 2-3) | inner_coords i rivningsflodet; fasa ut _eldPolygonInat; ej atgardat |  |
| SK-B066 | 3 | Varning i kön när Macens uptime > X h eller efter hel svit: be Max starta om (33 | Konvarning nar Macens uptime > X; ej atgardat |  |
| SK-B067 | 3 | Fasadritning: streckade hjälplinjen för 'över takbeläggning' korsar texten 'Skor | Fasadritning hjalplinje korsar text 'Skorstenens topp'; ej atgardat |  |
| SK-B068 | 2 | test_frontend_kontrakt.py (statisk kontroll routes vs eldstad.js) med i berörda  | test_frontend_kontrakt med i berorda tester; ej atgardat |  |
| SK-B069 | 3 | Norrtäljes exempelritning (bifogad i mejlet) till inbox/kommun/norrtalje/ så att | Norrtaljes exempelritning till inbox/; ej atgardat |  |
| SK-B070 | 3 | Planritning: övervåningsfrågan döljs när eldstaden står på övervåningen; avstånd | Planritning overvaningsfraga + 4,42 vs 4,37 avvikelse; ej atgardat |  |
| SK-B071 | 3 | 316 förslag: förklaring under skalan räcker (legend "Ytterväggens insida" finns  | 316 forslag: hook mot fastighetssok; ej atgardat |  |
| SK-B072 | 2 | Mejl till de fem pilotkommunerna om planritningen (innerväggar? övervåning? rökk | Mejl till pilotkommuner om planritningen; Max skickar |  |
| SK-B073 | 2 | BankID-kartläggning av rivningsformuläret 0115/0117/0162 | BankID-kartlaggning rivningsformular; Max 'Vi avvaktar' |  |
| SK-B074 | 3 | Ihopslagningssessioner: docs/ref/ko.md | docs/ref/ko.md ihopslagningssessioner (314 forslag 2-3); ej atgardat |  |
| SK-B075 | 1 | Halvera sviten för att hitta testfilen som slår ut webbläsarnas nät (felet måste | Halvera sviten for att hitta webbnatutslagare; ej atgardat |  |
| SK-B076 | 3 | requirements-dev.txt: httpx, pdfplumber, pymupdf, playwright; test_k_sh_proj_dat | requirements-dev.txt; 306 forslag; ej atgardat |  |
| SK-B077 | 1 | Vanliga sessioner: bara berörda tester; hela sviten en gång i deployen. Samlad d | Specmall: vanliga sessioner bara berorda tester; ej atgardat |  |
| SK-B079 | 2 | baslinje.py: grenläge | baslinje.py grenlage; 290 forslag; ej atgardat |  |
| SK-B080 | 1 | Kvällschatten lägger 1–2 nattsessioner i kön på grenen natt/<datum> vid sista ko | Kvallschatten laggar nattsessioner i kon; ej atgardat |  |
| SK-B081 | 2 | Deployspec-mallen: kör migrate.py (dry-run + körning) före koddeploy när migrati | Deployspec-mallen migrate.py dry-run + kor; ej atgardat |  |
| SK-B082 | 3 | /pilotkoder: visa Senast använd/Antal tydligt så Max ser vilka firmor som kommit | /pilotkoder visa Senast anvand/Antal; ej atgardat |  |
| SK-B083 | 2 | Pilotkod: felförsöksgränsen läser cf-connecting-ip | Pilotkod cf-connecting-ip konfigurerbar; ej atgardat |  |
| SK-B084 | 2 | e2e-extra steg 3 på iPhone: skriptet måste klicka varumärke före modell (283 avv | e2e-extra steg 3 iPhone klickordning; ej atgardat |  |
| SK-B085 | 3 | scripts/sess284_shot.py till scripts/arkiv/ + test som prövar riktig dold/synlig | scripts/sess284_shot.py -> arkiv; ej atgardat |  |
| SK-B086 | 2 | Rökrörsdiametern syns inte i handlingarnas text (0162: e-tjänstens fält saknar r | Rokrorsdiameter i handlingarnas text 0162; ej atgardat |  |
| SK-B087 | 3 | Chrome efter sviten: orsak ej fastställd (curl OK, inga processer kvar) | Chrome efter sviten - DNS/exitlogg; ej atgardat |  |
| SK-B088 | 2 | e2e_prod.py: klick i planritningen landar utanför byggnaden i 0115/0117 | e2e_prod.py klick landar utanfor i 0115/0117; ej atgardat |  |
| SK-B089 | 3 | granska.py: --sedan <tid> så att deploysessioner inte listar äldre sessioners fa | granska.py --sedan <tid>; ej atgardat |  |
| SK-B090 | 3 | 273 förslag: gemensam fdAppendMontor i eldstad.js; smoke-test rökrör visas/döljs | fdAppendMontor i eldstad.js + smoke-test; ej atgardat |  |
| SK-B091 | 1 | Chrome i kön når inte internet efter hela testsviten (261 08:45Z och 269 15:34Z  | Chrome i kon nar inte internet efter svit; ej fastslaget (se aven 446 RE4) |  |
| SK-B092 | 2 | Testerna från 268: ta bort if False-blocken, låt Playwright-mockarna skicka kart | Testerna fran 268 ta bort if False-block; ej atgardat |  |
| SK-B094 | 1 | Chrome på Macen når inte internet igen, trots --no-proxy-server (261 preflight t | Chrome pa Macen -no-proxy-server timeout; aterkommande problem | SK-B091 |
| SK-B095 | 2 | Lokala servern hänger på /api/generate/eldstad efter upprepade testkörningar (pr | Lokala servern hanger pa /api/generate/eldstad; utredning ej gjord |  |
| SK-B096 | 2 | scripts/e2e_prod_proxyfri.py (omslaget från output/e2e_prod_259/kor.py) + gemens | scripts/e2e_prod_proxyfri.py + fixture; ej atgardat |  |
| SK-B097 | 3 | Attefall (kbInitMap) har samma grå byggnadsstil | Attefall kbInitMap byter till ortofoto; ej atgardat |  |
| SK-B098 | 2 | Kartläggning av rivningsformuläret i 0115/0117/0162 med Max BankID (~30 min) | BankID-kartlaggning rivningsformular 0115/0117/0162; Max valjer tid | SK-B073 |
| SK-B099 | 3 | Mejlflödets bilagestorlek (eldstad.js bytes_total, KUNDFLODE=0) visar fortfarand | Mejlflodets bilagestorlek 0,0 MB; ej atgardat |  |
| SK-B100 | 3 | Bevakarens AVBRUTEN_KVOT väntar fast 24 h | Bevakarens AVBRUTEN_KVOT 24 h; ej atgardat |  |
| SK-B101 | 3 | Macen: TLS-mellanhand (självsignerat certifikat) för curl/urllib mot lantmaterie | Macen TLS-mellanhand; ej atgardat |  |
| SK-B103 | 3 | _ortofoto_<hash>.png samlas i OUTPUT_DIR (en per fastighet) | _ortofoto_<hash>.png gallring; ej atgardat |  |
| SK-B104 | 2 | Ersätt networkidle i alla Playwright-tester med domcontentloaded + explicit vänt | networkidle -> domcontentloaded + explicit vantan; ej atgardat |  |
| SK-B105 | 3 | favicon.ico i static/ (233 förslag 3) | favicon.ico i static/; ej atgardat |  |
| SK-B107 | 1 | Hooken/kön: spärra verktygen Monitor och ScheduleWakeup i köade headless-session | Spara Monitor/ScheduleWakeup i hooken; CLAUDE.md har regel men kon-sparr ej verifierad |  |
| SK-B108 | 3 | Vallentunas felstavade URL (marklov-och-rivingslov) i en liten ordlista kommun_l | Vallentunas felstavade URL i kommun_lankar; ej atgardat |  |
| SK-B109 | 1 | Bevakaren: KLAR efter max försök utan rapport ska heta AVBRUTEN (220, 227 fick K | Bevakaren KLAR -> AVBRUTEN efter max forsok; delvis; AVBRUTEN_KVOT finns |  |
| SK-B110 | 1 | Specmallen: vänta på sviten med sleep 500 + tail i förgrunden (Monitor/ScheduleW | Specmallen sleep 500 + tail; ej atgardat |  |
| SK-B111 | 1 | Alla specar/prompter: hela sviten (ca 30 min, över Bash-gränsen 10 min) i bakgru | Specar: sviten i bakgrunden, ALDRIG ScheduleWakeup; delvis i CLAUDE.md | SK-B110 |
| SK-B112 | 3 | regression_kommuner.py: --modell/--rokror, normalisera koordinater, nattlig körn | regression_kommuner.py --modell/--rokror; ej atgardat |  |
| SK-B113 | 3 | Ospårade skript från 203 (scripts/e2e_203_kakelugn.py, tid_203.py) fäller baslin | Osparade skript fran 203 faller baslinjen; ej atgardat |  |
| SK-B114 | 3 | Rapporter skriver rubriker med \u-escape (F\u00f6rslag) i markdown; _rubrik_stat | Rapporter \u-escape i rubriker; 192 forslag; ej atgardat |  |
| SK-B115 | 3 | neon_vakt.log roteras/töms vid k.sh --ny; hookens felmeddelande visar träffat se | neon_vakt.log rotation vid k.sh --ny; 191 forslag; ej atgardat |  |
| SK-B116 | 3 | scripts/kommunval_184.py, steg3_nock_184.py, tid_184.py till scripts/arkiv/ (med | scripts/kommunval_184.py etc -> arkiv; ej atgardat |  |
| SK-B117 | 3 | Kall generate-tid i produktion mäts aldrig vid deploy | Kall generate-tid i produktion mats ej vid deploy; ej atgardat |  |
| SK-B118 | 1 | Nattchatten kör inget (natten 17, 18, 19 och 20; natten 20: begäran om mappåtkom | Nattchatten kor inget; Max avvaktar (2026-10-24) | SK-B036 |
| SK-B119 | 2 | Långlivad inloggning för kön | Langlivad inloggning for kon (OAUTH_TOKEN); Max kor setup-token |  |
| SK-B120 | 2 | Gamla engångsskript | Lista och flytta gamla engangsskript till scripts/arkiv/; ej atgardat |  |
| SK-B121 | 3 | docs/ref/produktregister_dop.md beskriver gammal tung_eldstad-regel; e2e för KH- | docs/ref/produktregister_dop.md gammal tung_eldstad-regel; ej atgardat |  |
| SK-B122 | 1 | Instabila Playwright-tester (8 föll i 209, passerade vid omkörning): test_mejl_u | Instabila Playwright-tester; 254 rattade 4 av 5 |  |
| SK-B123 | 2 | baslinje.py och ospårade loggar | baslinje.py tolerera ospårade logs/; 131 Y1 forslag; ej atgardat |  |
| SK-B125 | 3 | Dokumentkonsistens | Dokumentkonsistens CLAUDE/STATUS vs kod; ej atgardat |  |
| SK-B126 | 2 | e2e sista sidan | e2e sista sidan vantar pa dokumentlistan; ej atgardat |  |
| SK-B127 | 3 | Engångsskript scripts/snapshot_161.py och snapshot_163.py till scripts/arkiv/ (t | snapshot_161/163.py -> arkiv; ej atgardat | SK-B120 |
| SK-B128 | 3 | resultatsida_text.txt saknar pilotrutans text (162 förslag) | resultatsida_text.txt saknar pilotrutans text; ej atgardat |  |
| SK-B129 | 3 | .1-loggarna | .1-loggarna i granskning/rensa; ej atgardat |  |
| SK-B131 | 2 | Långa sessioner får API-timeout (150, 151 avbröts och fortsattes) | Dela specar vid API-timeout; ej atgardat |  |
| SK-B132 | 3 | granska.py SKIPPADE med testnamn ur pytest-utdata (157 förslag) | granska.py SKIPPADE med testnamn; 157 forslag; ej atgardat |  |
| SK-B133 | 3 | baslinje.py: --head default git rev-parse HEAD (157 förslag) | baslinje.py --head default git rev-parse HEAD; ej atgardat |  |
| SK-B135 | 3 | byggr-sökväg: hjälpfunktion byggr_path(kod) så att grep inte träffar fel katalog | byggr_path(kod) hjalpfunktion; 159 forslag 2; ej atgardat |  |
| SK-B136 | 1 | Nattfil alltid | Nattchatten skriver output/natt/<datum>.md alltid; dubblett av SK-B036 | SK-B036 |
| SK-B138 | 3 | poppler (pdftotext/pdftoppm) saknas på Macen | poppler saknas eller byt PyMuPDF; ej atgardat |  |
| SK-B139 | 2 | e2e_166/e2e_170: argument --bas så mobilbevis kan köras mot produktion (171 förs | e2e_166/170 --bas; 171 forslag; ej atgardat |  |
| SK-B140 | 3 | Okänd 404 i konsolen på fasadsteget i produktion | Okand 404 i fasadsteget (favicon?); ej atgardat |  |
| SK-B141 | 1 | Nattkontroll: räkna i serverloggen raderna 'discarding closed connection', 'DB-f | Nattkontroll rakna serverloggens tre tal; se 446 RD discarding=0 men ej som bevakning |  |
| SK-B142 | 2 | Load failed i iPhone 13:40 ej förklarad (servern gav 200) | Load failed iPhone 13:40 ej forklarad; foljs upp |  |
| SK-B143 | 2 | Ortofoto-cache på disk (24 h) så att första Handlingar efter omstart också blir  | Ortofoto-cache pa disk (24 h); 179 har cache per fastighet men ej 24h-disk |  |
| SK-B144 | 2 | tests/test_etjanst.py::test_okand_kommun_422_pilottext: ta bort if False-blocket | tests/test_etjanst.py if False-block + sparra_kommando.py Tillatna; ej atgardat |  |
