# Session 356 — Max justeringar 2026-11-01, del D: punkt 8 — ETT markerat omrade (1 m runt eldstaden, bokstav A) och EN innervaggsfraga med hall i stallet for omradena A/B/C och deras fragor. Dagtid pa main. Ingen deploy.

Max 2026-11-01 (klickval 'Ja + valj hall'): 'gor alla rutor till ett enda markerat omrade en meter at alla hall fran kaminen. Istallet for fyra separata fragor racker det med en fraga.' Tillverkarna anger olika skyddsavstand framat/at sidorna/bakat, darfor valjer kunden hall. Foljdfragan om brannbart material behalls (Claude alt 1 2026-11-01, Max kan ta bort den), fragan om avstand i cm tas bort. Kartlaggning: output/spec/352_kartlaggning_resultat.md avsnitt Punkt 8 och Session D (las hela). Bygger pa 353-355 (main): pilarna till de tva narmaste vaggarna (355) behalls oforandrade.

Las om den har filen efter varje kontextsammanfattning. Rapportera under EK, EL, EM, EN, EO, exakt de och inga andra.

## Regler
Las CLAUDE.md, STATUS.md och 352_kartlaggning_resultat.md forst. All korning via bash scripts/k.sh. Servern bara med bash scripts/k.sh bash scripts/server.sh start|stop. Ren ASCII i Python, enkla citattecken, unicode-escapes; nya kundtexter med å/ä/ö och testa stavningen. Hogst 60 rader per Write/Edit. kundguide_layout.py och data/byggr/*.json andras inte. Rivningsflodet oforandrat. Montorsflodet (KUNDFLODE=0) far samma steg 3. Tillatna testandringar (bara dessa, for det nya beteendet Max bestamt; inga borttagna kontroller utan ersattning, inga nya skip): tests/test_placering_zoner_ui_319.py, tests/test_placering_zoner_319.py, tests/test_iphone_steg3_329.py, tests/test_mobilzoom_331.py, tests/test_rattning_320.py, tests/test_ingen_fraga_vid_yttervagg_332.py, tests/test_ingen_fraga_vid_yttervagg_ui_332.py, tests/test_stavning_steg3_333.py, tests/test_dolj_vaggruta_324.py, tests/test_frontend_kontrakt.py, tests/test_steg3_nara_yttervagg.py, tests/test_steg3_355.py, tests/test_planritning_pilar_355.py, tests/test_stavning_322.py. Grep FORST i tests/ efter data-zja, data-zbja, data-mat, eldZonerSvar, vagg_bak_, vagg_vanster_, vagg_hoger_, _ELD_ZON_META, eld-zbl, 'område A', 'område B', 'område C', _bygg_textrad, _rita_innervagg och visa traffarna; kraver en annan testfil andring: STOPP och lista. Kor test_frontend_kontrakt.py. Hela sviten kors INTE. Ingen deploy, inga mejl, inga kommandon mot startklart.ai, mot Neon bara SELECT. Anvand aldrig ScheduleWakeup, Monitor eller run_in_background. Dod aldrig processer utanfor Playwrights egen Chromium. Egna hjalpskript under output/e2e_356/. Status OK bara nar det provats, exakt 'Status: OK'. Commit och push utan fraga pa main. Avsluta utan fragor.

## EK — omradet och fragan i steg 3
git switch main, git pull --ff-only, HEAD = origin/main (visa). Baslinje enligt CLAUDE.md.
1. Canvas: i stallet for tre skuggade omraden A/B/C ritas ETT skuggat omrade 1 m utanfor eldstadens kontur at alla hall (buffer kring eldstadens rektangel, klippt mot innerlinjen), med EN bokstav 'A' i ett horn som inte overlappar eldstaden, pilarna eller deras etiketter.
2. Fragan (en ruta, samma stil som i dag): rubrik 'Finns det en innervägg inom område A?', undertext 'Inom 1 m från eldstaden.', knappar Ja / Nej. Vid Ja visas: 'Åt vilket håll?' med fyra knappar Framför / Vänster / Höger / Bakom (flera valbara, toggle), riktningarna relativt luckan (luckans riktning fran 337: Framfor = dit luckan pekar). Sidor dar ytterväggen ligger narmare an 1 m (innerlinjen skar omradet pa den sidan) visas inte som val. Darefter 'Är väggen av brännbart material (t.ex. trä eller gips på träregel)?' Ja / Nej / Vet ej. Ingen fraga om avstand i cm.
3. Fragan om ytterväggens material (eldYttervMaterial) behalls som i dag. Ingen innervaggsfraga nar alla fyra sidor ar yttervagg inom 1 m (som 332).
4. Knappen till nasta steg ar aktiv nar fragan ar besvarad; vid Ja kravs minst ett hall och svar pa materialfragan.
5. Valda hall ritas i canvas som en tjock linje pa omradets kant at det hallet med etiketten 'Innervägg' (inga overlapp med pilar/etiketter/bokstav).
6. Ny drag/placering nollstaller svaret som i dag. Klick-zoom (355) galler det nya omradet.
Skriv OMRADE.
Nyckelord: OMRADE.

## EL — formular, server och planritning
1. JS skickar fd.append('innervagg_finns', 'ja'|'nej'|''), fd.append('innervagg_sidor', 'framfor,vanster,...') och fd.append('innervagg_brannbar', 'ja'|'nej'|'vet_ej'|''); vagg_bak_*, vagg_vanster_*, vagg_hoger_* tas bort ur JS OCH routes/eldstad.py (test_frontend_kontrakt.py ska passera). ytterv_material oforandrat. Alla stallen dar fd byggs (aven montorsflodet och fasadforhandsvisningen) foljer med. scripts/e2e_prod.py foljer med (svarar Nej).
2. routes/eldstad.py: nya Form-parametrar, validering (okanda varden -> 400), vaggsvar till planritningen.
3. planritning_inomhus.py: ETT omrade + bokstav A och valda innervaggar som i canvas, etikett 'Innervägg inom 1 m' (+ ' (brännbar)' vid ja, ' (material okänt)' vid vet ej). En rad i legenden eller under ritningen: 'Innervägg inom 1 m från eldstaden: framför, vänster.' eller 'Ingen innervägg inom 1 m från eldstaden.' Ingen text far overlappa (get_window_extent-test). Pilarna fran 355 oforandrade.
4. Rattningar fran 355-granskningen: (a) den ovre pilen gar rakt genom rumsnamnet ('KOK') i planritningens PDF — rumsnamnet ska flyttas sa att varken pil, etikett eller eldstad korsar det (aven pa skarmen om samma sak sker); (b) rumsnamnet skrivs 'KOK' utan prickar — ska vara 'KÖK' (och SOVRUM, HALL, VARDAGSRUM oforandrade). Kraver (b) en testfil utanfor listan: hoppa over (b), skriv vilket test och ga vidare (ingen STOPP for just (b)).
Skriv FORMULAR.
Nyckelord: FORMULAR.

## EM — tester
Nya tester tests/test_innervagg_356.py (Playwright, 1280x900 och 390x844, lokal server) och tests/test_innervagg_server_356.py: ett omrade och en bokstav A (inga B/C); fragan med exakt text; Ja -> fyra hall (utom yttervaggssidor) + materialfraga; Nej -> knappen aktiv; Ja utan hall -> knappen inaktiv; FormData innehaller innervagg_* och inga vagg_bak_*; server: ogiltigt varde -> 400; PDF-text (PyMuPDF) innehaller 'Innervägg inom 1 m' och raden med valda hall, 'KÖK' nar rummet ar kok, inga overlapp; e2e_prod-klickvagen lokalt (KUNDFLODE=1) for 0160 LAHÄLL 12:9 och 0188 MARUM 8:32 till Handlingar (minst en rad), en gang med Nej och en gang med Ja + Framfor + Vanster + brannbar Ja (kontrollera planritningens PDF).
Berorda tester med lokal server, -q -rs: test_innervagg_356.py, test_innervagg_server_356.py, de fjorton tillatna, test_inre_linje_ui_339.py, test_inre_linje_server_339.py, test_luckans_riktning_337.py, test_planritning_rum_ui_316.py, test_karta_steg1_354.py, test_steg1_353.py, test_rokror_0188_353.py, test_docs_storlek.py. Mal 0 failed; skipped bara redan kanda (visa -rs), nya skip = AVVIKELSE.
Skriv TESTER.
Nyckelord: TESTER.

## EN — bilder
Till output/e2e_356/ (riktig Leaflet om Chrome nar unpkg.com — prova en gang, annars mock och skriv det): steg3_omrade_dator.png, steg3_omrade_iphone.png (fragan synlig), steg3_ja_hall_iphone.png (Framfor + Vanster valda, linjerna ritade), steg3_invid_yttervagg_iphone.png, planritning_nej.png och planritning_ja.png (rendera PDF fran routen, inte direktskript). Oppna med Read och beskriv; kontrollera sjalv att inget overlappar. Skriv BILDER.
Nyckelord: BILDER.

## EO — avslut
STATUS.md: '## Session 356 (2026-11-01) — Ett område runt eldstaden och en fråga om innervägg' overst, 'Senast uppdaterad: 2026-11-01 (session 356)', under 20000 byte (rotera aldsta till docs/status_arkiv.md vid behov). Commit 'feat(session356): ett omrade och en innervaggsfraga' + push main. spegla_docs.py. Servern stoppad. granska.py --session 356 --bas <HEAD vid start, alla 40 tecken> sist; rapporten aven till output/korningar/356/rapport.md. VPS: ej kontrollerad. Skriv ordet granska.
Nyckelord: granska.
