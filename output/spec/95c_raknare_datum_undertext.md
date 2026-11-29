# Session 95c — Räknaren, utgåvans datum och guidens undertext. Ingen deploy.

Läs om den här filen efter varje kontextsammanfattning. Rapportera under beteckningarna F1–F7, exakt de och inga andra, med just det innehåll som står under varje beteckning här.

## Regler
- Läs CLAUDE.md och STATUS.md först. Hitta filer med grep.
- Python: ren ASCII i källkoden, med unicode-escapes för å, ä, ö. Enkla citattecken, inga kommentarer i try/except. HTML-filer: UTF-8.
- All körning via bash scripts/k.sh. Rå utdata under varje beteckning, ordagrant ur logs/k.log. Skriv aldrig en platshållare i stället för utdata.
- Högst 60 rader per Write eller Edit.
- startklart/generators/kundguide_layout.py ändras inte.
- Inga riktiga mejl. Ingen deploy, inga kommandon på VPS. Mot Neon endast SELECT.
- Kan en punkt inte göras: skriv EJ KÖRD med orsak. Hitta inte på utdata och byt inte ut punkten mot något annat.

## Bakgrund (granskning av output/e2e_95/ efter session 95)
Godkänt: guiderna för alla fem kommunerna (en sida, Inter, som referensbilden), mejlet och zip-filen utan handlingspaket, flygbilden fyller kartramen, prestandadeklarationens sha256.
Tre fel i den riktiga körningen:
1. resultatsida.png visar '5 handlingar klara'. Specifikationen sa 4: räknaren räknar de numrerade handlingarna, inte kundguiden.
2. resultatsida.png visar 'Contura i8 · EN 16510' utan datum. Testet i session 95 använde en påhittad dop_meta och fångade därför inte felet.
3. kundguide.pdf har undertexten 'Täby kommun · Täby Lahäll 12:9'. I session 93g stod 'Lahäll 12:9'. Kommunnamnet står nu två gånger.
Dessutom: guide_lank.txt innehåller 'tel:070-0000000' i stället för länken till e-tjänsten, och den fasta sidhuvudraden täcker raden 'Planritning' i helsidesbilden.

## F1 — baslinje
bash scripts/k.sh --ny git status, git log --oneline -3 (HEAD ska vara 4ea75af), pytest-slutrad.

## F2 — räknaren 'N handlingar klara'
- Visa med grep var märkets tal räknas ut.
- Regel: talet är antalet numrerade handlingar, alltså zip-filens medlemmar utom kundguide.pdf. För LAHÄLL 12:9 med Contura i8: '4 handlingar klara'.
- 'Bilagor: 5 filer' i kortet Skicka till kunden ändras inte. Det talet är mejlets bilagor, med kundguiden.
- Test: märkets text för ett svar med fyra numrerade handlingar och kundguide är '4 handlingar klara'.

## F3 — utgåvans datum i undertexten
Följ hela kedjan innan du ändrar något, och visa varje led:
a) SELECT ur produktregistret för Contura i8: modell, en_standard, dop_nummer och de kolumner som kan bära utgåvans datum.
b) Vad svaret från generate innehåller i dop_meta i en riktig körning (nycklar och värden). Ingen påhittad dict.
c) Var eldstad.js bygger undertexten för raden 'Prestandadeklaration eldstad'.
- Redovisa i vilket led datumet försvinner. Rätta där.
- Regel: undertexten är 'Contura i8 · EN 16510 · 2025-10-15'. Kan datumet inte bestämmas för en produkt visas raden utan datum och utan tom avdelare.
- Test som bygger dop_meta samma väg som routen, ur produktregistrets verkliga rad för Contura i8, och kräver dop_datum '2025-10-15'.

## F4 — guidens undertext
- Visa med git show 33a3a81:startklart/generators/kundguide.py hur fastigheten formaterades före session 95, och med grep hur den formateras nu.
- Regel: tredje delen av undertexten är fastigheten utan kommunnamn framför, som före session 95: 'Lahäll 12:9', 'Menja 6'. Använd samma funktion som då.
- Test för 0160, 0188, 0115, 0162, 0117: undertextens tredje del är lika med den funktionens resultat.
- Övrigt innehåll i guiden ändras inte.

## F5 — riktig körning, utan utskick
- scripts/e2e_95c.py efter scripts/e2e_95.py (LAHÄLL 12:9, Contura i8 vald i gränssnittet, kund 'Anna Andersson' info@startklart.ai, montör 'Test Montör', 070-000 00 00, info@startklart.ai, firma 'Testfirma'). Tryck inte på Skicka.
- Spara i output/e2e_95c/: resultatsida.png, resultatsida_text.txt, kundguide.pdf, guide_lank.txt, mejl_text.txt, mejl_bilagor.txt, zip.txt.
- resultatsida_text.txt: märkets text och hela texten i raden 'Prestandadeklaration eldstad', lästa ur sidan i webbläsaren.
- guide_lank.txt: guidens första länk som börjar med http.
- resultatsida.png: gör sidhuvudet icke-fast i skriptet före bilden (page.add_style_tag), så att ingen rad täcks. Ändra inte produktens CSS.
- Visa: cat resultatsida_text.txt, cat guide_lank.txt, cat zip.txt, guidens tre första textrader (pypdf), ls -la output/e2e_95c/. Saknas någon fil: STOPP.

## F6 — hela sviten
Var och en med egen utdata: pytest-slutrad med lokal server igång, python3 scripts/pilotklart.py, python3 scripts/sok_personnummer.py.

## F7 — commits
Kod + push. Därefter CLAUDE.md och STATUS.md med commit 'docs: uppdatera CLAUDE.md och STATUS.md' + push. Ingen deploy.
