# 602 — Kommunspecifika handlingar: paketet innehaller bara handlingar som kommunens profil mappar till ett bilagefalt. Ingen deploy.

Max 2026-11-22 (beslut i chatten, se beslutsloggen): grundregel 'efterfragat + nodvandigt'. Kontrollplan: behalls i Osteraker 0117, Taby 0160 och Norrtalje 0188 (under Ovriga bilagor/filtyper, PBL 10 kap.), tas BORT i Ostersund 2380 (kommunen har sotarprotokoll-kryss i stallet) och finns inte i Lulea 2580. Situationsplan behalls dar den ligger i dag (aven under Ovrigt i 0115, 0117, 0163). Konstruktionshandling skickas nar den behovs (tung eldstad) under det falt profilen anger. Gren main. Startar efter 596 (54b60f7). Ingen deploy, inga mejl, inget mot produktionen eller VPS; Neon bara SELECT. data/regler, docs/regler och startklart/data/byggr rors inte.

## ASE — Kartlagg
1. git status ren, git pull --ff-only (596 ska finnas). Redovisa for alla pilotprofiler (startklart/data/kommuner/*.json, eldstad.bilagor.falt): vilka logiska dokument (situationsplan, planritning, fasad, kontrollplan, dop_eldstad, dop_skorsten, konstruktionshandling, fullmakt) som mappas, och var routes/eldstad.py bestammer vilka filer som genereras och laggs i zip (kontrollplan, situationsplan, konstruktionshandling).
2. Redovisa vilka tester som kraver att alla zip-filer finns i guiden/mejlet (test_zip_i_guide_och_mejl m.fl.) och hur 595 lade kontrollplan under Ovriga filtyper i 2380 for att halla dem grona.

## ASF — Ratta
1. Genereringen: ett dokument laggs i zip och i kundguide/mejl bara om kommunens profil har ett bilagefalt som listar det. Kommuner utan profil: dagens beteende.
2. 2380.json: ta bort 'kontrollplan' ur Ovriga filtyper. 2580.json: kontrollera att kontrollplan inte mappas. Ovriga profiler: inga andringar (kontrollplan kvar i 0117, 0160, 0188 och dar den har egen rubrik).
4. Lulea efter 596 (54b60f7): (a) kundguide_noter-beteckningen ska vara bara fastighetsbeteckningen utan kommunnamn ('ERSNÄS 18:22', inte 'LULEÅ ERSNÄS 18:22'); (b) guide_2580.txt visar Lulea-stegens text ett ord per rad - rendera kundguide.pdf for 2580 (150 dpi), oppna med Read och ratta om texten ar uppbruten i PDF:en; (c) 596 renderade med mockad Lantmateriklient: prova ERSNAS 18:22 med riktig klient (som 595b) och rendera alla blad till output/korningar/602/bilder_2580/, beskriv situationsplan/plan/fasad (1:100) med Read. Gar Lantmateridata inte att hamta for 2580: STOPP for (c), redovisa exakt vad som saknas.
3. Resultatsidan/forhandsvisningen visar inte kontrollplan for kommuner utan mappning (kontrollera static/js; hoj ?v= om static andras).

## ASG — Tester och bilder
1. Ny tests/test_kommunspecifika_handlingar_602.py: (a) 2380-zip saknar kontrollplan, guiden och mejlet namner den inte; (b) 0160, 0188, 0117 har kontrollplan under respektive Ovriga-falt; (c) 2580 saknar kontrollplan; (d) varje fil i zip finns i guiden och tvartom for alla pilotkommuner, aven 2580 (test_zip_i_guide_och_mejl och test_kundguide_j2 ska omfatta 2580; 596 hoppade over dem); (e) 2580-guidens beteckningsnot saknar kommunnamnet.
2. Befintliga tester: andra BARA forvantningar om att kontrollplan finns i 2380/2580-paketet (redovisa fil och rad). Inga 'if False:' eller bortkommenterade assert; sparras en andring av hooken: STOPP for den filen och redovisa.
3. Generera 2380 MASEN 6 och 0160 LAHALL 12:9 lokalt med riktig Lantmateriklient (MEJL_TRANSPORT=mock), lista zip-innehallet och kundguidens bilagetabell i rapporten.
4. Kor test_zip_i_guide_och_mejl, test_mejl_facit, test_kundguide_j2, test_kommunprofil_571/572/2380_595/2580_596, test_officiellt_namn_595b, test_frontend_kontrakt + andrade + den nya. Egen server bara om ingen lyssnar, stang den. HELA SVITEN KORS INTE.

## ASH — Avslut
Commit 'Kommunspecifika handlingar (602)' + push main. granska.py --session 602 --bas <HEAD fore>. Rapport output/korningar/602/rapport.md, Forslag sist, sista raden 'SAMLAT: OK' eller 'SAMLAT: STOPP'.
