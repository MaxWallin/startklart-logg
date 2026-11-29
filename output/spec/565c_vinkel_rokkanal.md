# 565c — Fasad: vinkelmarkering placeras som pa en riktig ritning, rokkanalen markeras som schematisk. Bara main, ingen deploy.

Max 2026-11-19 ca 09:40 efter 565-bilderna (output/korningar/565/bilder/lahall_med_amatt_1_5_*_F-02.png): vinkeln '26,5°' sitter vid skorstenens genomforing med en bage ner mot takfoten — 'sa skulle aldrig en vinkel placeras'. Den ska placeras optimalt, t.ex. langs taket. Dessutom: ett fortydligande att den invandiga rokkanalen ar pahittad (schematisk). Max har godkant andringarna.

## AKR — var i koden
- git status, git log --oneline -3 (main, efter 565b). Hitta (fil:rad) vinkelbagen/'26,5°' i fasadritning.py for alla fall (utan genomforing, mot nock, bort fran nock; F-01 och F-02 dar lutningen ritas).

## AKS — vinkelmarkering, en regel for alla fall
- Vinkeln ritas alltid vid en takfot (dar takfallet moter vaggens overkant), mellan en kort horisontell referenslinje som gar UT fran takfoten (utanfor byggnaden, langd ca 0,8 m i ritskala, tunn linje) och takfallets forlangning/takfallet. Bage med radie ca 0,6 m utanfor byggnaden, texten 'X,X°' utanfor bagen, aldrig over takytan eller vaggen.
- Valj den takfot dar det finns minst annat: inte pa skorstenens sida om den andra sidan ar fri; aldrig dar texten krockar med mattkedjor (takfot-/nockmatt pa vanster sida), skorsten, mattlinjer eller teckenforklaring. Krockar bada: lagg bagen inne i takfaltet langs takfallet nara takfoten med texten parallellt med takfallet (roterad som takfallet), vit bakgrund.
- Ingen vinkelbage vid skorstenen eller genomforingen. Galler med och utan genomforing, F-01 och F-02 (dar lutningen visas i dag). Lutningen i Not 1 oforandrad.

## AKS2 — planritning: lagespilar vinkelrata (fynd vid granskning av 565b)
- 565b (main dd48fae) flyttade mattexterna ut (bra) men gjorde pilen mot sodervaggen SNED for att undvika A-mattet. En lagespil ska alltid vara vinkelrat mot vaggen den matter till. Ratta: pilen startar i eldstadssymbolens kant/hörn pa den sida som ar bort fran rokkanalen (sidoforskjuten parallellt, minst 0,3 m fran A-mattlinjen) och gar rakt (vinkelratt) till vaggen. Mattet ar fortfarande avstandet vinkelratt fran eldstadens mitt till vaggens insida (oforandrat varde), bara linjen forskjuts; tunn streckad hjalplinje fran eldstadens mitt till pilens start om det behovs for tydlighet.
- Test (ny i tests/test_planritning_565.py, tillatet for denna punkt): alla lagespilar ar axelparallella (dx==0 eller dy==0, tolerans 1e-6).

## AKT — rokkanalen ar schematisk
- Etiketten i fasaden blir 'Rökkanal (invändig, schematisk)'.
- Rad i ANMÄRKNINGAR under Skorsten ersatts: 'Streckad linje = invändig rökkanal, schematiskt ritad. Verklig dragning bestäms av installatören enligt tillverkarens monteringsanvisning.'
- Planritningens teckenforklaring: 'Streckad linje = invändig rökkanal (schematisk)'.
- Bara nar rokkanal ritas (genomforing pa annat stalle). Utan genomforing: oforandrat.

## AKU — tester
- Nya testfall i tests/test_a_matt_562.py (bara nya testfall): a) fasadens PDF-text med genomforing innehaller 'schematisk' och 'monteringsanvisning'; b) vinkeltextens bbox ligger utanfor byggnadens kontur (vagg + takpolygon) ELLER (fallbacken) helt inom takpolygonen utan overlapp med skorsten; c) vinkeltexten overlappar inga andra texter. Fall: utan genomforing, mot nock, bort fran nock.
- Kor test_a_matt_562, test_planritning_565, test_skorsten_hojd_559, test_pdf_layout_370, test_etiketter_overlapp_362, test_planritning_namnruta_537. HELA SVITEN KORS INTE. Faller ett befintligt test pa grund av ny text eller ny vinkelplats: andra det inte, redovisa fil:rad och STOPP for den delen.

## AKV — bilder, avslut
- Samma tre fall som 565 AKM (fasad blad 1 och 2 + planritning) ur riktiga generate-flodets zip, 150 dpi, till output/korningar/565c/bilder/ + sammanfattning.json (vinkelns placering: takfot vanster/hoger/fallback).
- Commit 'Fasad: vinkel vid takfot, rokkanal schematisk (565c)' och push pa main; origin/main = lokal HEAD EFTER push. Rapport output/korningar/565c/rapport.md, sista raden 'SAMLAT: OK' eller 'SAMLAT: STOPP'.
