# 566 — Fasad och plan: ratt vaderstreck ur byggnadens verkliga orientering, bara vaderstreck (A/B bort). Bara main, ingen deploy.

Max 2026-11-19 ca 11:55: nocken gar alltid langs langsidan (sjalvklart, ska inte vara ett val). Pa Lahall 12:9 gar nocken nord-syd, alltsa ligger langsidan nord-syd och langsidorna vetter mot oster och vaster, gavlarna mot norr och soder. Vara ritningar visar motsatsen: F-01 'Fasad mot söder (A)' = langsida 12,4 m, F-02 'Fasad mot öster (B)' = gavel 8,7 m, och planritningen/nyckelplanen ritar byggnaden med langsidan vagratt och norrpilen rakt upp. Misstanke: byggnaden ritas alltid med langsidan ost-vast oavsett Lantmateriets polygon, eller polygonens rotation tappas/tolkas fel (t.ex. x/y- eller lat/lon-byte, SWEREF99 TM nord=y). Max har godkant rattningen, aven andrade testforvantningar som bara galler vaderstreck och A/B-beteckningar (redovisa varje rad). Ingen ny fraga till anvandaren om nockriktning.
2. A/B-pilar bort. Standard pa svenska bygglovs- och anmalningsritningar: fasader namnges efter vaderstreck ('Fasad mot söder'); bokstaver med pilar anvands for sektioner. Max valde: bara vaderstreck.

## ALD — kartlaggning och orsak
- git status, git log --oneline -3 (main ska vara bc817fc, efter deploy 565j; annars redovisa).
- Hamta Lahall 12:9:s byggnadspolygon ur samma kalla som flodet (cache/fixture om den finns; annars den riktiga Lantmateri-tjansten bara med GET, inga skrivningar). Rakna langsidans riktning (azimut, grader fran norr) ur polygonen och redovisa: ar langsidan nord-syd (+-45 grader)?
- Hitta (fil:rad): var byggnadens rotation/orientering bestams for fasadritning.py (vilka vaderstreck F-01/F-02 far), planritning_inomhus.py och nyckelplan/planskiss, och var norrpilen ritas. Forklara i rapporten exakt varfor Lahall blev 'Fasad mot söder' for langsidan (orsaken, fil:rad).
- grep i tests/ efter '(A)', '(B)', 'Fasad A', 'vyriktning', 'mot söder', 'mot öster'; redovisa fil:rad.

## ALE — ratt vaderstreck
- TILLAGG 2026-11-20 (Claude, beslutslogg 2026-11-19 14:25): bilden lahall_sadeltak med RIKTIG polygon visade gaveln som 'Fasad mot söder' = ratt; 565-seriens bilder anvande en syntetisk rektangel 12,4 x 8,7 ost-vast. Kontrollera darfor FORST i det riktiga generate-flodet med Lahalls riktiga polygon vilka vaderstreck F-01/F-02 far. Ar de ratt (langsida mot oster/vaster, gavel mot norr/soder) och foljer norrpilen verklig norr: andra INTE orienteringslogiken, redovisa och gor bara ALF + testfall a-e. Ar de fel: ratta enligt punkterna nedan.
- Varje fasads vaderstreck = den riktning fasadens utatnormal pekar at, avrundad till narmaste av norr/oster/soder/vaster, beraknad ur polygonens verkliga orientering. Nocken alltid langs langsidan (oforandrat).
- Planritning, nyckelplan och planskiss: byggnaden far ritas med langsidan vagratt, men norrpilen roteras sa att den visar verklig norr (eller sa ritas byggnaden roterad med norr upp; valj det som ger minst andring och redovisa). Vaderstreck i rubriker och pilar foljer verklig norr.
- Avstand/matt (lagespilar, a-matt, NVI skorsten-nock) paverkas inte av rotationen; kontrollera att varden ar oforandrade for Lahall.
- Fasadvalet: F-01 = den langsida dar skorstenen/genomforingen syns bast (som i dag), F-02 = gaveln dar a-mattets forskjutning syns (som i dag), bara namnen andras.

## ALF — bara vaderstreck
- Rubriker 'FASAD MOT SÖDER' utan '(A)'. Namnrutans 'Innehåll': t.ex. 'Fasad mot söder (långsida), nyckelplan'.
- Nyckelplan/planskiss: pilen marks med vaderstrecket ('Söder' resp. 'Öster' eller 'S'/'Ö') i stallet for A/B; norrpilen kvar. Texten 'Nyckelplan – vyriktning A' blir 'Nyckelplan'.
- Ingen 'A'/'B'-beteckning kvar for fasader nagonstans (PDF, preview, zip-filnamn om de innehaller A/B: redovisa, byt inte filnamn utan att redovisa).

## ALG — tester, bilder, avslut
- Nya testfall i ny fil tests/test_nock_vaderstreck_566.py: a) en polygon med langsidan nord-syd ger langsidesfasad mot öster eller väster och gavel mot norr eller söder; b) en polygon med langsidan ost-vast ger langsida mot norr eller söder; c) en polygon roterad 30 grader ger narmaste vaderstreck; d) ingen fasad-PDF innehaller '(A)', '(B)' eller 'vyriktning'; e) Lahall-fallets matt (a-matt, lagespilar, NVI) oforandrade.
- Befintliga tester som bara forvantar 'A'/'B'-beteckningar far andras (redovisa varje rad, ange fil). Andra befintliga tester som faller: andra inte, redovisa och STOPP for den delen.
- Kor test_nock_vaderstreck_566, test_a_matt_562, test_planritning_565, test_skorsten_hojd_559, test_pdf_layout_370, test_etiketter_overlapp_362, test_planritning_namnruta_537 samt de filer som andrats. HELA SVITEN KORS INTE.
- Bilder ur riktiga generate-flodets zip, 150 dpi, till output/korningar/566/bilder/: Lahall genomforing 1,5 m bort fran nock (F-01, F-02, planritning) + sammanfattning.json (polygonens azimut, vaderstreck per blad, NVI-fall, avstand skorsten-nock).
- Commit 'Ritningar: vaderstreck ur verklig orientering, A/B bort (566)' och push pa main; origin/main = lokal HEAD EFTER push. Rapport output/korningar/566/rapport.md, sista raden 'SAMLAT: OK' eller 'SAMLAT: STOPP'.
