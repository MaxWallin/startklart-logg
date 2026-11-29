# 562b — A-matt: rattningar efter granskning av 562. Bara main, ingen deploy.

Claude granskade 562 (main 169028a) 2026-11-18 22:40 och laste bilderna i output/korningar/562/bilder/. Max krav: 'sakerstall att det blir snyggt i fasadritningen med t.ex en streckad invandig rokkanal ... sa att det ar tydligt' och 2026-11-18: skorstenen far ALDRIG ritas med gamla regeln nock + 1,0 (559/559b). Fel som ska rattas:

1. lahall_med_amatt_1_5_mot_nock_F-01/F-02: 'Skorstenens topp 5,92 m' och 'Skorsten over nock 1,00 m' = nock + 1,0. Med genomforing 0,35 m fran nock (fall 1) ska toppen vara NVI-kravet: max(taktackning vid skorstenen + 1,0; nock + 0,4), avrundat uppat 0,05.
2. F-02: 'A-matt 1,50 m' krockar med 'Skorsten 0,25 m'. Etiketten 'Rokkanal (invandig, dold)' ar for liten och ligger pa det gra taket (svarlast).
3. planritning_med_amatt_1_5.png ar inte den planritning som gar i zip:en (saknar namnruta A-01, norrpil, skalstock; 'A-matt 1.50 m' med punkt).
4. Frontend: fragan 'Gar skorstenen genom taket rakt ovanfor eldstaden?' har forval Nej. Ratt forval: Ja (rakt ovanfor = dagens beteende).

## AJP — orsak skorstenshojd
- Ta reda pa varfor 562-bilderna fick 5,92 (skriptet som ritade dem skickade skorsten_over_nock_m? eller kodvag med genomforing som hoppar NVI-forvalet?). Fil:rad i rapporten.
- Rattning: med genomforing och utan anvandarens skorsten_over_nock_m ska forvalet vara NVI-kravet raknat fran genomforingen (samma funktion som utan genomforing). Bildskriptet far inte skicka skorsten_over_nock_m.
- Utoka tests/test_skorsten_hojd_559.py med fall: genomforing 1,5 m mot nock (fall 1) och genomforing 1,5 m bort fran nock (fall 2): topp = krav +/- 0,05 och aldrig nock + 1,0 nar kravet ar lagre. Kallkodssparren ska aven tacka startklart/routes/eldstad.py och scripts/ (bildskript).

## AJQ — fasadritningen snygg och tydlig
- A-mattet: horisontell mattlinje i fasadens vaggyta (under takfoten), pa hojden for rokkanalens anslutning ovanfor eldstaden, mellan eldstadens centrumlinje och skorstenens centrumlinje (tunna lodrata hjalplinjer upp till skorstenen). Text 'A-mått 1,50 m' ovanfor linjen, vit bakgrund, samma typsnitt/storlek som ovriga mattexter. Aldrig i omradet ovanfor taket.
- Den streckade rokkanalen: fran anslutningen ovanfor eldstaden lodratt upp till ca 0,3 m under taket, sedan rak sned linje till skorstenens fot (centrum). Streck tydligt synligt mot gra takfyllning (svart, 0,35 mm, 3/1,5 mm). Etikett 'Rökkanal (invändig, dold)' i samma storlek som ovriga etiketter, vit bakgrund, placerad i vaggytan intill den lodrata delen.
- Vy dar forskjutningen ar vinkelrat mot betraktaren (ingen synlig sidoforskjutning): rita den streckade rokkanalen lodratt fran eldstaden till skorstenen och skriv ingen A-matt-linje i den vyn (A-mattet star i anmarkningarna).
- Inga overlapp: kor test_etiketter_overlapp_362 och lagg till en kontroll i test_a_matt_562 att A-matt-textens ruta inte overlappar nagon annan text.

## AJR — planritningen
- A-mattet och genomforingen ska ritas i DEN planritning som gar i zip:en (2_Planritning.pdf med namnruta A-01). Decimalkomma ('A-mått 1,50 m'). Skorstenen som kvadrat med verklig bredd. Streckad linje mellan eldstaden och skorstenen. Teckenforklaring 'Streckad linje = invändig rökkanal'.

## AJS — frontend
- Forval 'Ja' (rakt ovanfor). Vid Ja visas ingen andra markor och inget skickas (genomforing_x/y tomma). Playwright dator + iPhone: forval Ja; byt till Nej, dra, a-matt uppdateras; tillbaka till Ja nollstaller.

## AJT — bilder, tester, avslut
- Bilder ENDAST via riktiga generate-flodet (TestClient eller lokal server KUNDFLODE=1 MEJL_TRANSPORT=mock, vack_neon.py forst), ur zip:en: Lahall 12:9 utan genomforing, med genomforing 1,5 m mot nock, med genomforing 1,5 m bort fran nock: fasad blad 1 och 2 + planritning, 150 dpi, till output/korningar/562b/bilder/. Skriv i rapporten for varje bild: NVI-fall, skorstenstopp, over taktackning, over/under nock.
- Kor test_a_matt_562, test_skorsten_hojd_559 och samma filer som 562 AJL + test_planritning_namnruta_537. HELA SVITEN KORS INTE.
- Commit och push pa main. Rapport output/korningar/562b/rapport.md, sista raden 'SAMLAT: OK' eller 'SAMLAT: STOPP'.
