# 567c — Fasad: eldstad och streckad invandig rokkanal ritas alltid. Bara main, ingen deploy.

Max 2026-11-19 ca 16:30 efter output/korningar/567/bilder/lahall_sadeltak_utan_genomforing_F-02.png: den streckade invandiga rokkanalen syns inte. I dag ritas eldstad och rokkanal bara nar genomforingen ligger pa annat stalle (565/565c, villkor _am > 0 / _a_matt > 0.01). Max beslut (klickfraga): rita ALLTID.

## AMJ — rita alltid
- Fasadritning (F-01 och F-02, alla taktyper): eldstaden ritas alltid som streckad rektangel med underkant pa golvet (som 565), och rokkanalen alltid streckad fran eldstadens ovansida upp till genomforingen/skorstenens underkant i taket. Rakt ovanfor eldstaden = lodrat streckad linje; genomforing pa annat stalle = som i dag (lodratt + snett).
- Etiketten 'Rökkanal (invändig, schematisk)' och anmarkningsraden 'Streckad linje = invändig rökkanal, schematiskt ritad. Verklig dragning bestäms av installatören enligt tillverkarens monteringsanvisning.' visas i alla fall. A-matt visas bara nar a-matt > 0 (oforandrat).
- Planritningens teckenforklaring: raden for rokkanal bara om rokkanalen syns i planen (oforandrat).
- Befintlig skorsten (eld-befintlig-hojd-m): samma ritning.
- Inget overlapp med andra texter/linjer (test 501f/510b/362 ska ga igenom).

## AMK — tester
- Nya testfall i tests/test_a_matt_562.py: utan genomforing (Lahall sadeltak, pulpettak, platt) innehaller fasadens PDF-text 'Rökkanal (invändig, schematisk)', 'monteringsanvisning' och 'Eldstad', och eldstadens underkant = golvnivan.
- Faller befintliga tester som forvantar att rokkanal/eldstad SAKNAS utan genomforing: de raderna far andras (Max beslut), redovisa varje rad. Ovriga fel: ratta koden.
- Kor samma grupper som 567 AMA. Krav 0 failed. HELA SVITEN KORS INTE. Inga nya skip.

## AML — bilder, avslut
- Samma fyra fall som 567b, F-01 och F-02, 150 dpi, till output/korningar/567c/bilder/ + sammanfattning.json (skorstenshojder identiska med 567b).
- Commit 'Fasad: eldstad och rokkanal ritas alltid (567c)' och push pa main; origin/main = lokal HEAD EFTER push. Rapport output/korningar/567c/rapport.md, sista raden 'SAMLAT: OK' eller 'SAMLAT: STOPP'.
