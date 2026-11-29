# 596 — Kommunprofil Lulea 2580 in i piloten (eldstad, Open ePlatform). Bara main, ingen deploy.

Bakgrund: Max 2026-11-22: gor Lulea efter Ostersund (595), fore produktbladen; fasadritning ALLTID skala 1:100 i Lulea. Tidigare beslut: skorstenshojd NVI 3000 aven i 2580, varning med kommunens ordval (Godkanns 2026-11-20); testfastighet ERSNAS 18:22 (Max 2026-11-20). Kalla: output/spec/kartlaggning_2580_2026-11-19.md, output/korningar/569/rapport.md (2580-rader, implementationssteg 4). Mall: 595 (startklart/data/kommuner/2380.json, skorsten_kommuntext). Bara eldstad. Startar efter 595b (officiellt_namn i profilerna).

## ARL — kartlaggning
- git status, git pull --ff-only (595 ska finnas), git log --oneline -3. Las kartlaggning_2580 i sin helhet, 2380.json, profil.py, startklart/etjanst/byggr.py:bygg_ifyllnadsplan och mejl/innehall.py.
- Prova Lantmateridata for ERSNAS 18:22 med flodets kod (bara GET; Neon bara SELECT). Gar det inte: STOPP for d) i ARN, redovisa vad som saknas.
- Redovisa var fasadritningens skala valjs och hur en kommun kan lasa den.

## ARM — profil och data
- startklart/data/kommuner/2580.json (pilot true, officiellt_namn 'Luleå kommun' enligt 595b): plattform Open ePlatform, e-tjanst sjalvservice.lulea.se/eldstad (URL ur kartlaggningen), inloggning Norrbottens e-namnd. Bilagor i kommunens ordning: Planritning (obligatorisk, skala 1:100) -> planritning; Fasadritning (valfri, 1:100) -> fasad; Teknisk beskrivning och prestandadeklaration -> dop_eldstad (+ dop_skorsten); Ovriga bilagor -> valfri tom. Ingen kontrollplan. Byggnadstyper enligt kartlaggningen. kundguide_noter ur kartlaggningen: fastighetsbeteckningen skrivs for hand exakt som '<BETECKNING>' (guiden visar kundens beteckning i versaler), fakturareferens (Markning av faktura) ar obligatorisk, slutbesked kraver godkant sotningsintyg, eldstad vid bygglov anmals i bygglovsansokan. Inget pahittat.
- Skala: nytt valfritt profilfalt fasad_skala = 100. Finns faltet: fasadritningen ritas alltid i den skalan (A3; ryms byggnaden inte i 1:100 pa A3: valj A2 om generatorn stoder det, annars STOPP for det fallet och redovisa). Planritning 1:100 om den inte redan ar det. Kommuner utan faltet: oforandrat.
- skorsten_kommuntext = 'skorstenen ska vara minst 1 meter över taktäckningsmaterialet och bör mynna över husets nock' med samma visningsregel som 595 (topp < nock), texten 'Luleå kommun skriver att ...'.
- NY startklart/data/byggr/2580.json for Open ePlatform (8 steg: Kontaktuppgifter, Anmalan, Fastighet, Eldstad, Rokkanal, Bilagor, Forhandsgranska, Signera och skicka in) med falt ur kartlaggningen. Ny gren i bygg_ifyllnadsplan och steg_lista/sokanderoll_steg for 2580 (Kontaktuppgifter forst, privatperson/foretag, ombud). Ingen automation mot e-tjansten, ingen inloggning.
- KOMMUNNAMN 2580 'Luleå'; pilotlistor/pilottext (10 kommuner) som 595. config/testfastigheter.csv: ERSNAS 18:22 (godkand_av max, 2026-11-20). Baslinjekontroll for de nio ovriga som 595. Hoj ?v= om static andras.

## ARN — tester
- Befintliga tester: BARA hardkodade kommunlistor/pilottext med dagens nio koder (redovisa).
- Ny tests/test_kommunprofil_2580_596.py: a) profilen validerar; b) rubrikerna i ordning, Planritning obligatorisk; c) etjanst_lank; d) generate ERSNAS 18:22 200, namnrutan 'Luleå kommun', fasadritningens rubrik och namnruta 1:100 (skip med orsak om ARL STOPP); e) 0160 fasad oforandrad skala; f) skorstensvarning for 2580 vid topp < nock; g) steg_lista 2580 har 8 steg i ordning; h) ovriga kommuner = baslinjen.
- Kor testerna som 595 ARJ + test_kommunprofil_2380_595 + test_officiellt_namn_595b + alla andrade + den nya. Kundflodesfiler mot KUNDFLODE=1-server. Starta egen server bara om ingen lyssnar, stang den du startade. HELA SVITEN KORS INTE.

## ARO — bilder och avslut
- Paket for ERSNAS 18:22 lokalt (mock): situationsplan, planritning, fasad blad 1 och 2 (150 dpi) till output/korningar/596/bilder/, kundguiden till guide_2580.txt.
- Commit 'Kommunprofil Lulea 2580 (596)' + push main. granska.py --session 596 --bas <HEAD fore>. Rapport output/korningar/596/rapport.md, Forslag sist, sista raden 'SAMLAT: OK' eller 'SAMLAT: STOPP'.
