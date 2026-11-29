# 595b — Efter 595: kommunens officiella namn ('Östersunds kommun') och riktiga bilder for MASEN 6. Ingen deploy.

595 (main 1068d8b) godkand med tva brister: (1) kundguiden skriver 'Östersund kommun' (ska vara 'Östersunds kommun'); (2) ARK-bilderna renderades med mockad Lantmateriklient: 2_Fasadritning.pdf och 4_Prestandadeklaration_eldstad.pdf ar 1355 B 'Testdokument', sa ritningarna for Ostersund ar inte sedda. Lantmateridata for MASEN 6 gick att hamta i 595 ARH. Gren main. Ingen deploy, inga mejl, inget mot produktionen eller VPS; mot Neon bara SELECT. data/regler, docs/regler rors inte; i startklart/data/byggr rors inget.

## ARX2 — Officiellt namn
1. grep -rn "+ ' kommun'\|kommun'\|_kommun\b\|kommunnamn" startklart/ static/js --include=*.py --include=*.js | grep -v test. Redovisa alla stallen dar '<namn> kommun' byggs (kundguide, ritningarnas namnruta, mejl, upload_warnings, etjanst-texter).
2. Nytt profilfalt officiellt_namn i startklart/data/kommuner/<kod>.json for alla tio pilotkommuner (inkl. 2580 om profilen finns, annars bara nio): 0115 'Vallentuna kommun', 0117 'Österåkers kommun', 0123 'Järfälla kommun', 0160 'Täby kommun', 0162 'Danderyds kommun', 0163 'Sollentuna kommun', 0186 'Lidingö stad', 0188 'Norrtälje kommun', 2380 'Östersunds kommun'. Alla stallen i punkt 1 anvander faltet; saknas profil: dagens beteende. Redovisa varje kommun dar texten andras jamfort med i dag (vantat: Danderyd, Osteraker, Lidingo, Ostersund om de i dag saknar s/stad) - ingen annan andring.
3. Baslinjen (571-skriptet): de gamla kommunernas poster far bara andras i namntexterna enligt punkt 2; redovisa diffen. Hoj ?v= om static andras.

## ARY2 — Riktiga bilder
1. Generera MASEN 6-paketet lokalt utan mock av Lantmateriklienten (lokal server MEJL_TRANSPORT=mock, samma vag som e2e: vack_neon.py, POST /api/generate/eldstad med en eldstad ur registret, placering inne i byggnaden). Rendera ALLA PDF-sidor i zipen (150 dpi) till output/korningar/595b/bilder/. Oppna varje bild med Read och beskriv: situationsplan (karta, fastighetsgrans, byggnad markerad, skala), planritning (namnruta 'Östersunds kommun'), fasad (bada bladen, skorsten, NVI-hojd, varningens fall: ligger toppen under nock?).
2. Kundguiden till output/korningar/595b/guide_2380.txt; rubriken ska ha 'Östersunds kommun'.
3. Ta bort scripts/bilder_595.py om den bara anvands for mockad rendering (redovisa).

## ARZ2 — Tester och avslut
- Andra BARA forvantade kommunnamnstexter i befintliga tester som foljer av punkt ARX2 (redovisa fil och rad). Inga 'if False:'-konstruktioner eller bortkommenterade assert: ar en andring sparrad av hooken, STOPP for den filen och redovisa.
- Ny tests/test_officiellt_namn_595b.py: alla profiler har officiellt_namn; kundguide och planritningens namnruta for 2380 och 0162 innehaller officiellt_namn.
- Kor testfilerna fran 595 ARJ + den nya. Kundflodesfiler mot KUNDFLODE=1-server, egen server bara om ingen lyssnar, stang den. HELA SVITEN KORS INTE.
- Commit 'Officiellt kommunnamn + Ostersund bilder (595b)' + push main. granska.py --session 595b --bas 1068d8b. Rapport output/korningar/595b/rapport.md, Forslag sist, sista raden 'SAMLAT: OK' eller 'SAMLAT: STOPP'.
