# 562 — A-matt: skorstenen genom taket pa annat stalle an rakt ovanfor eldstaden. Bara main, ingen deploy.

Max 2026-11-18 ca 20:00: 'Vi ska utga ifran att montoren foljer installationsanvisningarna. Vi ska enbart gora det som kravs for att ansokan ska bli godkand av kommunen.' Forslaget Godkanns: 'Men sakerstall att det blir snyggt i fasadritningen med t.ex en streckad invandig rokkanal eller nagot sa att det ar tydligt.' Spärr 3 (2026-11-06) havs for anvandarens egen genomforingspunkt. Ingen kontroll av vinkel, bojar eller stod (montoren foljer tillverkarens anvisning).

## AJH — kartlaggning (ingen andring)
- Hur skorstenens lage satts i dag: skorsten_x_m/skorsten_y_m, eldstadens lage, frontend steg 3 (planskissens markor), routes/eldstad.py, generators/fasadritning.py, planritning.
- Hur sparr 3 (434: skorsten_genomforing utan flytt nar status != facit) ar byggd: fil:rad, test, regelregister. Fragan: blockerar den en genomforingspunkt som ANVANDAREN anger? Sparren far ligga kvar for automatisk flytt. Kraver det andring i data/regler, docs/regler, _sparrar eller hooken: STOPP for den delen (de rors inte) och beskriv i rapporten vad som behover goras.
- Skriv output/korningar/562/kartlaggning.md.

## AJI — indata och berakning
- Nya falt: genomforing_x_m, genomforing_y_m (byggnadens koordinater, samma system som eldstaden). Saknas de: genomforing = eldstadens lage (dagens beteende, oforandrat).
- a_matt_m = horisontellt avstand eldstadens rokkanalanslutning -> genomforing (2 decimaler). Riktning i klartext ('mot nock', 'langs nock', vaderstreck).
- Skorstenshojden enligt NVI 3000 (beslutstradet, samma funktion som i dag), avstand till nock och fasadens skorstenslage raknas fran GENOMFORINGEN. Validering: genomforingen ska ligga inom byggnadens kontur (annars 400 med svensk text); 0 <= a_matt <= 6 m.
- Inga vinkel-/bojkontroller.

## AJJ — frontend steg 3
- Fraga (radio, forval Nej): 'Gar skorstenen genom taket rakt ovanfor eldstaden?' Ja / 'Nej, pa ett annat stalle'.
- Vid Nej: en andra markor 'Genomforing i tak' i planskissen som kan dras (dator + iPhone, touch), plus falt 'A-matt (m)' som visar och kan andra avstandet langs linjen eldstad->markor. Text under: 'Rokkanalen dras inne i huset enligt tillverkarens anvisning.'
- Forhandsvisningen av fasaden uppdateras som i dag. ?v= hojs (20261118b).

## AJK — ritningar (Max: snyggt och tydligt)
- Fasad (bada bladen): skorstenen ovanfor taket ritas vid genomforingen. Den invandiga rokkanalen fran eldstadens anslutning (ovanfor eldstaden, ca 1,2 m over golv om inget annat finns) upp till genomforingen ritas STRECKAD (samma linjetjocklek som dolda linjer, t.ex. 0,35 mm, streck 3 mm/mellanrum 1,5 mm), sned del som rak linje, med etikett 'Rokkanal (invandig, dold)'. Matt: 'A-matt X,XX m' horisontellt mellan eldstadens centrumlinje och skorstenens centrumlinje, med tunna hjalplinjer. Ingen text far overlappa (befintliga overlappstester ska ga grona).
- Planritning: eldstaden som i dag, genomforingen som kvadrat med skorstenens verkliga bredd (produktens yttermatt), streckad linje mellan dem, mattpil 'A-matt X,XX m'. Teckenforklaring: 'Streckad linje = invandig rokkanal'.
- Ingen andring nar genomforing saknas (befintliga bilder identiska i matt; testerna visar det).
- Rendera till output/korningar/562/bilder/: Lahall 12:9 utan a-matt, och med genomforing 1,5 m mot nock (F-01, F-02, planritning), 150 dpi.

## AJL — tester och avslut
- Nytt tests/test_a_matt_562.py: utan genomforing = dagens resultat; med genomforing: a_matt ratt, NVI-fall/hojd raknat fran genomforingen (cc till nock andras), genomforing utanfor kontur ger 400, PDF-texten innehaller 'A-matt' och 'Rokkanal (invandig, dold)', streckad linje finns i fasaden (pymupdf get_drawings med dashes), ingen textoverlapp.
- Playwright (server KUNDFLODE=1, MEJL_TRANSPORT=mock, vack_neon.py forst): markoren kan dras pa dator och iPhone-emulering och a-mattet uppdateras.
- Kor nya tester + filer som ror fasad, planritning, skorsten, nvi3000, steg 3 (som 559 AIS-listan + test_pdf_layout_370 + test_etiketter_overlapp_362). HELA SVITEN KORS INTE.
- Commit och push pa main. Rapport output/korningar/562/rapport.md. Ingen deploy.
