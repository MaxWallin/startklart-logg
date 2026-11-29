# Session 500 — Andrat flode (Max-beslut): skorstenslistan i steg 2 filtreras INTE pa eldstadens rokrorsdiameter. Dagtid pa main. Ingen deploy.

Max 2026-11-11 20:30: 'Jag valde ny invändig rökkanal. Filtrera inte skorstenen utifrån modell på eldstad. Det är montörens beslut vilken skorsten som hen/hon [väljer]. Dessutom verkar det finnas en adapter så man kan koppla 150 mm till 125 mm.' Klickfraga 20:32: ingen upplysning/varning nar skorstenens innerdiameter ar mindre an eldstadens rokror ('Ingen upplysning'). Bakgrund: NVI 3000 T450/Combi (125 mm, verifierade 490f) syntes i 494 med Contura i8 (150 mm) men Max saknar NVI 3000 i listan — kartlagg varfor (filter pa diameter, eldstadsmodell, kundflode vs montorsflode, cache).

Las om den har filen efter varje kontextsammanfattning. Rapportera under ZI, ZJ, ZK, exakt de och inga andra.

## Regler
- Som output/spec/496_cc_klamp_not_under_nock.md ## Regler (las den). Bade kundflodet och montorsflodet far samma andring (en kalla). Inga nya kundtexter. data/regler, data/byggr, .claude/ rors inte. Kor tests/test_regelgaranti_434.py och test_frontend_kontrakt.py.
- Tillatna testandringar: inga befintliga. Om ett befintligt test asserterar att skorstenslistan filtreras pa eldstadens diameter (eller att en skorsten INTE visas for en viss eldstad): STOPP efter ZI med exakta filnamn, testnamn och assert-rader — andra ingenting.
- Ny testfil tillats: tests/test_skorstenar_ofiltrerade_500.py.

## ZI — kartlaggning, orsak
git switch main, git pull --ff-only, HEAD = origin/main (40 tecken). Hitta var skorstenslistan i steg 2 byggs (static/js/eldstad.js, startklart/routes/produkter.py /api/... typ skorsten, ev. parametrar som rokror/diameter/eldstad_id) och allt som filtrerar eller sorterar pa eldstadens rokror eller modell. Reproducera lokalt (KUNDFLODE=1 och 0): eldstad Contura i8 (150 mm) och minst en eldstad med annan rokrorsdiameter (ur registret) + Ny invandig rokkanal -> lista varumarken och modeller som visas; visas NVI 3000 T450/Combi? Tabell eldstad | KUNDFLODE | varumarken | modeller | NVI synlig. Grep tests/ efter filtreringen. Skriv BASLINJE.
Nyckelord: BASLINJE.

## ZJ — rattning
Ta bort filtreringen pa eldstadens rokror/modell: alla verifierade skorstenar (status 'verifierad', typ 'skorsten') visas for alla eldstadsval i bada floden. Lasraden 'Ur registret: innerdiameter X mm ...' oforandrad; delen '(passar eldstadens rökrör N mm)' visas bara nar diametrarna ar lika (som i dag) — inget nytt varningsord. Kandidat-rader visas fortfarande aldrig. Test tests/test_skorstenar_ofiltrerade_500.py: API + Playwright (riktigt flode till steg 2, mockad karta som test_steg4_rader_414): for Contura i8 och en eldstad med annan diameter finns NVI, Premodul och Schiedel och NVI 3000 T450 + Combi; inga PERMETER 25/SMOOTH AIR; dator 1440 och iPhone 390; bild av listan (steg2_lista_dator.png/iphone.png i output/korningar/500/). Kor nya + tester som traffar grep pa skorstenslistan (sk-mod-sel, sk-brand, typ skorsten, produkter) + test_frontend_kontrakt + test_regelgaranti_434 + test_docs_storlek; kundflodesfiler med KUNDFLODE=1; nya Playwright-filer som kraver kundflodet laggs i scripts/svit_kundflode.txt.
Nyckelord: verifierad.

## ZK — avslut
STATUS.md '## Session 500 (2026-11-11) — Skorstenar visas oavsett eldstad' overst, 'Senast uppdaterad: 2026-11-11 (session 500)', under 20000 byte; test_docs_storlek. Commit + push main. spegla_docs.py. Servern stoppad. granska.py --session 500 --bas <HEAD fran ZI, 40 tecken> sist; rapporten aven till output/korningar/500/rapport.md. Skriv ordet granska.
Nyckelord: granska.
