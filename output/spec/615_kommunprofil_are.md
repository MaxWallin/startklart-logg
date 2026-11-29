# 615 — Kommunprofil Åre 2321 in i piloten (eldstad). Bara main, ingen deploy.

Dagsession 2026-11-23. Max: 'Läs in Åre kommun innan deploy.' Grundregel (Max 2026-11-22): handlingar = 'efterfrågat + nödvändigt', kommunens egna rubriker. Mall: 2580 Luleå (596/602, samma plattform Open ePlatform) och 2380 (595). Kartlaggning (Claude, webb 2026-11-23, utan inloggning):
- Kravsida: https://www.are.se/bygga-bo-och-miljo/bygga-nytt-andra-eller-riva/vad-ska-du-bygga/installation-eller-andring-av-eldstad-kamin . Ordagrant: 'situationsplan/översiktskarta som visar vilken byggnad åtgärden avser', 'planritning', 'fasadritning om det handlar om installation av ny skorsten' ('det ska framgå att skorstenen mynnar ut 1m över taktäckningsmaterialet enligt BFS 2024:7'), 'sektionsritning om rökrör/skorsten passerar flera plan', 'prestandadeklaration för eldstad och rökrör', 'förslag på kontrollplan - behövs ej för en- och tvåbostadshus'. Undantag: insatsrör/glidgjutning, byte av eldstadsplåt, likvärdig kamin. Handläggning ca 1-4 veckor.
- E-tjänst: Open ePlatform, https://e-tjanster.are.se/bygglov_ansokan (översikt /oversikt/overview/213, flöde /oversikt/flow/897), e-legitimation. Flödets steg och bilagerubriker OKÄNDA (robots + inloggning). PDF-blanketten 'Ärendet avser' har kryss 'Eldstad/rökkanal' och 'Bifogade handlingar': Situationsplan, Kontrollplan/rivningsplan, Sektioner, Fasadritningar med marklinjer, Planritningar, Teknisk beskrivning, Foto.
- Officiellt namn 'Åre kommun'; Samhällsbyggnadsnämnden, byggenheten; kontaktcenter@are.se, 0647-161 00. Avgift oklar (kravsidan 4 784 kr; taxan 2026 oklar) - skrivs inte ut.
- Testfastighet (publik prospekt, Claude): ÅRE MÖRVIKEN 2:37 (Årevägen 79, småhus, detaljplan).
Bara eldstad. HEAD main efter 614b.

## AUP — Fore
git status, git pull --ff-only, git log --oneline -3. Las 2580.json, byggr/2580.json, 2380.json, profil.py, mejl/innehall.py (steg_lista), config/__init__.py. Prova Lantmateridata for ÅRE MÖRVIKEN 2:37 med flodets kod (bara GET, Neon bara SELECT); saknas: STOPP for bilderna, fortsatt ovrigt.

## AUQ — Profil och data
- startklart/data/kommuner/2321.json (pilot true, officiellt_namn 'Åre kommun'): bilagor i kravsidans ordning med e-tjanstens/blankettens ord dar de finns: 'Situationsplan' -> situationsplan; 'Planritningar' -> planritning; 'Fasadritningar' -> fasad BARA vid ny skorsten (befintlig skorsten: ingen fasad, inte valfri-uppladdning heller); prestandadeklaration eldstad + rokror -> dop_eldstad + dop_skorsten; INGEN kontrollplan (en-/tvabostadshus); sektionsritning genereras inte: kundguide_not 'Passerar rökröret/skorstenen flera våningsplan behöver kommunen en sektionsritning. Den ingår inte i paketet.' Ingen skorsten_kommuntext (kommunens krav = BFS 2024:7, samma som var text). kalla = URL:erna ovan, datum 2026-11-23, och 'e-tjänstens rubriker ej verifierade (inloggning)'. Inget påhittat: okänt lamnas tomt och redovisas.
- startklart/data/byggr/2321.json BARA om koden kraver den for pilotkommuner: _meta.login_url = e-tjanstens URL, plattform Open ePlatform, steg tomma + '_ej_verifierat': true. Ingen gissad stegtext. mejl/innehall.py: anvand befintlig generisk/fallback-text om sadan finns; finns ingen: kort text 'Logga in med e-legitimation, välj Eldstad/rökkanal under Ärendet avser och bifoga filerna från paketet.' och redovisa.
- config/__init__.py KOMMUNNAMN 2321 'Åre'; PILOTKOMMUNER/PILOTKOMMUNER_TEXT och static/js/kommuner.js ur profilerna (11 kommuner, alfabetisk ordning som idag). config/testfastigheter.csv: ÅRE MÖRVIKEN 2:37 (godkand_av 'claude 2026-11-23, publik kalla; Max bekraftar'). Hoj ?v= om static andras.
- De tio gamla kommunernas utdata andras inte: kor baslinjeskriptet (571) och jamfor; fixturen far bara fa 2321 + pilotlista/pilottext.

## AUR — Tester
- LARDOM 604: hardkodade pilotlistor finns i manga tester. grep -rln -E 'Östersund|Luleå|2580|2380' tests/ och kor ALLA traffade filer; uppdatera BARA hardkodade kommunlistor/pilottext (10 -> 11, med Åre i ratt ordning). Redovisa fil:rad.
- Ny tests/test_kommunprofil_2321_615.py: profilen validerar; krav_for('2321','eldstad') ordning; ingen kontrollplan; fasad bara vid ny skorsten; generate MÖRVIKEN 2:37 lokalt (MEJL_TRANSPORT=mock) ger 200 och namnruta 'Åre kommun' (skip med orsak om AUP STOPP); 0180 ger 422 med 11 kommuner; gamla kommuner = baslinjen.
- Kor dessutom test_kommunprofil_571, test_pilotkommuner_180, test_etjanst, test_frontend_kontrakt, test_regelgaranti_434. HELA SVITEN KORS INTE (deployen kor den).

## AUS — Bilder och avslut
- Paket for ÅRE MÖRVIKEN 2:37 lokalt (mock, riktig Lantmateriklient), ny skorsten: rendera situationsplan, planritning, fasad blad 1+2 och kundguiden (text) till output/korningar/615/bilder/; oppna varje bild med Read och beskriv namnruta, skala, kommun.
- Commit 'Kommunprofil Åre 2321 (615)' + push main. granska.py --session 615 --bas <HEAD fore>. Rapport output/korningar/615/rapport.md, Forslag sist. Sist: HEAD main, origin/main, git branch --show-current, raden 'SAMLAT: OK' eller 'SAMLAT: STOPP'.
