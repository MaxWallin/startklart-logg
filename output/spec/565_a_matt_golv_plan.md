# 565 — A-matt: eldstad pa golvet i fasaden, tydligare planritning, brandavstand bort. Bara main, ingen deploy.

Max 2026-11-19 ca 06:50 efter att ha sett 562c-bilderna (output/korningar/562c/bilder/):
1. Fasaden: A-mattet 'svavar i luften' - eldstaden ska sta pa golvet.
2. Planritningen: for manga matt pa liten yta, otydligt. Forstydliga A-mattet. Grona pilar far ligga kvar inne i planen men mattexterna placeras utanfor byggnaden. Streckad skorstenssymbol dar skorstenen gar upp genom taket.
3. Planritningen: brandavstandet (rod streckad ring + 'Brandavstånd 500 mm' i teckenforklaringen) tas bort. Max beslut: kommunen kraver det inte; schablonvarde.
Max har godkant andringarna. Deploy sker senare som egen session (562d ersatts), inte har.

## AKI — lage och var i koden
- git status, git log --oneline -3 (ska vara main, origin/main = cfa28be eller senare). Redovisa.
- Hitta (fil:rad): ritningen av rokkanal/A-matt i fasaden (blad F-01 och F-02), planritningens A-matt, grona lagespilar, skorstenssymbol, brandavstandsringen och teckenforklaringen. Sok i tests/ efter 'randavst' och redovisa traffar (fil:rad) innan nagot andras.

## AKJ — fasad: eldstaden star pa golvet
- Rita eldstaden som en enkel streckad rektangel (dold, invandig) med underkant pa fardigt golv (samma niva som fasadens +0,00 / vaggens underkant), bredd och hojd ur produktens matt om de finns, annars 0,5 x 1,0 m.
- Rokkanalen (streckad) gar fran eldstadens ovansida rakt upp och sedan till genomforingen i taket, som i dag.
- A-mattet ritas som mattlinje strax ovanfor golvet (eller under marklinjen i mattkedjan), fran eldstadens mitt till skorstenens mitt, text 'A-mått 1,50 m'. Inget far svava i luften: varje linje ska borja eller sluta i eldstad, rokkanal, skorsten eller tak.
- Galler bade mot nock och bort fran nock, F-01 och F-02. Utan genomforing (eldstad rakt under skorsten): oforandrat.
- Inget overlapp mellan texter (test_etiketter_overlapp_362 ska fortfarande ga igenom).

## AKK — planritning: tydligt A-matt, matt utanfor
- Ta bort brandavstandsringen och dess rad i teckenforklaringen (galler alla fall, aven utan genomforing).
- Skorstenen vid genomforingen: streckad kvadratisk symbol (skorstenens yttermatt) med etikett 'Skorsten (genom tak)'. Eldstaden som i dag.
- A-mattet: mattlinje med andmarkeringar mellan eldstadens mitt och skorstenens mitt, text 'A-mått 1,50 m' placerad bredvid linjen utan att korsa nagon annan linje eller pil. Streckad rokkanal som i dag.
- Grona lagespilar (eldstad till ytterveggens insida) ligger kvar inne i planen, men deras mattexter (5,6 m / 1,9 m) flyttas utanfor byggnadens kontur som mattkedja (vid den vagg pilen pekar mot), i samma gron farg.
- Teckenforklaring utanfor byggnaden (som 562c): Ytterväggens insida, Streckad linje = invändig rökkanal, Streckad kvadrat = skorsten genom tak, Grön pil = eldstadens läge.
- Inga overlapp mellan texter, pilar, teckenforklaring, norrpil, namnruta.

## AKL — tester
- Nya testfall i tests/test_a_matt_562.py (eller ny fil tests/test_planritning_565.py):
  a) planritningens PDF-text innehaller inte 'Brandavstånd' (med och utan genomforing);
  b) planritningens mattexter for lagespilarna ligger utanfor byggnadens bbox;
  c) fasaden med genomforing: eldstadens underkant = golvnivan (+-0,01 m) i ritkoordinater.
- Paverkas befintliga tester av att brandavstandet tas bort (AKI-traffarna): andra INTE dem, redovisa fil:rad och STOPP for den delen (Claude gor en 565b).
- Kor test_a_matt_562, test_planritning_565 (om ny), test_skorsten_hojd_559, test_pdf_layout_370, test_etiketter_overlapp_362, test_planritning_namnruta_537. HELA SVITEN KORS INTE.

## AKM — bilder, avslut
- Samma tre fall som 562c AJX ur riktiga generate-flodets zip (fasad blad 1 och 2 + planritning, 150 dpi) till output/korningar/565/bilder/ + sammanfattning.json.
- Commit 'A-matt: eldstad pa golv, tydligare planritning, brandavstand bort (565)' och push pa main; origin/main = lokal HEAD EFTER push. Rapport output/korningar/565/rapport.md, sista raden 'SAMLAT: OK' eller 'SAMLAT: STOPP'.
