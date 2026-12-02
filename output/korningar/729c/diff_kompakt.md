# Diff normal vs kompakt rendering (BKP 729c)

Nyckelord: faltnamn. Kartlagger vilka faltnamn (etiketter) och svar (varden) i
"Fyll i sa har i e-tjansten"-tabellen som skilde mellan normal rendering och
729b:s kompakta rendering, for alla 10 pilotkommuner. Avsnittet "Ovriga
kompaktpass-andringar" visar noter, stegtexter, efter-startbesked och
tidslinje som kompaktpasset flyttar runt.

Indata: output/korningar/729b/kor_lokalt.py (sk_topp 4.0 m, nockhojd 4.92 m, samma for alla 10).

## 0160

- Normal rendering: sidor=1, tabellrader=3
- Kompakt rendering: INTE anropad (ryms pa 1 sida redan)

### Tabellens rader

| # | etikett normal | etikett kompakt | varde normal | varde kompakt | status |
|---|----|----|----|----|----|
| 1 | Beskriv ändring i fritext | Beskriv ändring i fritext | Installation av eldstaden med invändig ny skorsten (Testtillverkare Testmodell) i enbostadshus. Se bifogade handlingar. | Installation av eldstaden med invändig ny skorsten (Testtillverkare Testmodell) i enbostadshus. Se bifogade handlingar. | IDENTISK |
| 2 | Påverkas fasad av installationen eller ändringen? * | Påverkas fasad av installationen eller ändringen? * | Nej | Nej | IDENTISK |
| 3 | På vilken typ av byggnad ska ändringen utföras? * | På vilken typ av byggnad ska ändringen utföras? * | Enbostadshus | Enbostadshus | IDENTISK |

## 0115

- Normal rendering: sidor=1, tabellrader=9
- Kompakt rendering: INTE anropad (ryms pa 1 sida redan)

### Tabellens rader

| # | etikett normal | etikett kompakt | varde normal | varde kompakt | status |
|---|----|----|----|----|----|
| 1 | Märke och modell på eldstaden eller rökkanalen * | Märke och modell på eldstaden eller rökkanalen * | Testtillverkare Testmodell | Testtillverkare Testmodell | IDENTISK |
| 2 | Vikt på eldstaden * | Vikt på eldstaden * | 150 kg | 150 kg | IDENTISK |
| 3 | Vilken slags konstruktion eldstaden placeras på * | Vilken slags konstruktion eldstaden placeras på * | Betongplatta på mark | Betongplatta på mark | IDENTISK |
| 4 | Vem eller vilket företag som utför installationen * | Vem eller vilket företag som utför installationen * | Testfirma AB | Testfirma AB | IDENTISK |
| 5 | Hur förbränningsluft tillförs eldstaden * | Hur förbränningsluft tillförs eldstaden * | Rumsluft (ingen separat tilluft) | Rumsluft (ingen separat tilluft) | IDENTISK |
| 6 | Om det finns några tilluftsintag på grannhus som kan störas av röken * | Om det finns några tilluftsintag på grannhus som kan störas av röken * | Kontrollera: Nej, inga kända tilluftsintag i närheten | Kontrollera: Nej, inga kända tilluftsintag i närheten | IDENTISK |
| 7 | Beskriv ändring i fritext * | Beskriv ändring i fritext * | Installation av Testtillverkare Testmodell med invändig ny skorsten (Naldens Varmeindustri AB NVI 3000) i enbostadshus. Se bifogade handlingar. | Installation av Testtillverkare Testmodell med invändig ny skorsten (Naldens Varmeindustri AB NVI 3000) i enbostadshus. Se bifogade handlingar. | IDENTISK |
| 8 | Påverkas fasad av installationen eller ändringen? * | Påverkas fasad av installationen eller ändringen? * | Nej | Nej | IDENTISK |
| 9 | På vilken typ av byggnad ska ändringen utföras? * | På vilken typ av byggnad ska ändringen utföras? * | Enbostadshus | Enbostadshus | IDENTISK |

## 0188

- Normal rendering: sidor=2, tabellrader=9
- Kompakt rendering: tabellrader=9

### Tabellens rader

| # | etikett normal | etikett kompakt | varde normal | varde kompakt | status |
|---|----|----|----|----|----|
| 1 | Märke och modell * | Märke och modell * | Fyll i | Fyll i | IDENTISK |
| 2 | Vikt * | Vikt * | 150 kg | 150 kg | IDENTISK |
| 3 | Vilken slags konstruktion eldstaden placeras på * | Vilken slags konstruktion eldstaden placeras på * | Betongplatta på mark | Betongplatta på mark | IDENTISK |
| 4 | Vem eller vilket företag som utför installationen * | Vem eller vilket företag som utför installationen * | Testfirma AB | Testfirma AB | IDENTISK |
| 5 | Hur förbränningsluft tillförs eldstaden * | Hur förbränningsluft tillförs eldstaden * | Rumsluft (ingen separat tilluft) | Rumsluft (ingen separat tilluft) | IDENTISK |
| 6 | Tilluftsintag på grannhus * | Tilluftsintag på grannhus * | Kontrollera: Nej, inga kända tilluftsintag i närheten | Kontrollera: Nej, inga kända tilluftsintag i närheten | IDENTISK |
| 7 | Beskriv ändring i fritext * | Beskriv ändring i fritext * | Installation av eldstaden med invändig ny skorsten (Testtillverkare Testmodell) i enbostadshus. Se bifogade handlingar. | Installation av eldstaden med invändig ny skorsten (Testtillverkare Testmodell) i enbostadshus. | SKILLNAD |
| 8 | På vilken typ av byggnad ska ändringen utföras? * | På vilken typ av byggnad ska ändringen utföras? * | Enbostadshus | Enbostadshus | IDENTISK |
| 9 | Ange önskat datum för byggstart * | Ange önskat datum för byggstart * | Datum efter startbesked (ÅÅÅÅ-MM-DD) | Datum efter startbesked (ÅÅÅÅ-MM-DD) | IDENTISK |

### Ovriga kompaktpass-andringar

- Noter: 4 normalt, 2 kompakt (indexer med skillnad: [0, 1]; tillagda rader: 0 — byggstart hamnar har)
- Stegtexter andrade: steg 1 (Öppna e-tjänsten och logga in), steg 2 (Typ av ansökan), steg 4 (Vad ska du göra?), steg 6 (Ladda upp handlingar), steg 7 (Sökanderoll och dina uppgifter)
- efter_startbesked andrade: [1, 2, 3, 4]
- Tidslinje: normal=True, kompakt=False

## 0117

- Normal rendering: sidor=2, tabellrader=9
- Kompakt rendering: tabellrader=9

### Tabellens rader

| # | etikett normal | etikett kompakt | varde normal | varde kompakt | status |
|---|----|----|----|----|----|
| 1 | Märke och modell * | Märke och modell * | Testtillverkare Testmodell | Testtillverkare Testmodell | IDENTISK |
| 2 | Vikt * | Vikt * | 150 kg | 150 kg | IDENTISK |
| 3 | Vilken slags konstruktion eldstaden placeras på * | Vilken slags konstruktion eldstaden placeras på * | Betongplatta på mark | Betongplatta på mark | IDENTISK |
| 4 | Vem eller vilket företag som utför installationen * | Vem eller vilket företag som utför installationen * | Testfirma AB | Testfirma AB | IDENTISK |
| 5 | Hur förbränningsluft tillförs eldstaden * | Hur förbränningsluft tillförs eldstaden * | Rumsluft (ingen separat tilluft) | Rumsluft (ingen separat tilluft) | IDENTISK |
| 6 | Tilluftsintag på grannhus * | Tilluftsintag på grannhus * | Kontrollera: Nej, inga kända tilluftsintag i närheten | Kontrollera: Nej, inga kända tilluftsintag i närheten | IDENTISK |
| 7 | Beskriv ändring i fritext * | Beskriv ändring i fritext * | Installation av Testtillverkare Testmodell med invändig ny skorsten (Naldens Varmeindustri AB NVI 3000). Se bifogade handlingar. | Installation av Testtillverkare Testmodell med invändig ny skorsten (Naldens Varmeindustri AB NVI 3000). | SKILLNAD |
| 8 | Påverkas fasad av installationen eller ändringen? * | Påverkas fasad av installationen eller ändringen? * | Nej | Nej | IDENTISK |
| 9 | Ange önskat datum för byggstart * | Ange önskat datum för byggstart * | Datum efter startbesked (ÅÅÅÅ-MM-DD) | Datum efter startbesked (ÅÅÅÅ-MM-DD) | IDENTISK |

### Ovriga kompaktpass-andringar

- Noter: 4 normalt, 4 kompakt (indexer med skillnad: [2]; tillagda rader: 0 — byggstart hamnar har)
- Stegtexter andrade: steg 1 (Öppna e-tjänsten och logga in), steg 2 (Typ ansökan/anmälan), steg 3 (Sök fastighet), steg 4 (Välj åtgärd), steg 6 (Ladda upp handlingar), steg 7 (Sökanderoll och dina uppgifter)
- efter_startbesked andrade: [1, 2, 3, 4]
- Tidslinje: normal=True, kompakt=False

## 0162

- Normal rendering: sidor=1, tabellrader=4
- Kompakt rendering: INTE anropad (ryms pa 1 sida redan)

### Tabellens rader

| # | etikett normal | etikett kompakt | varde normal | varde kompakt | status |
|---|----|----|----|----|----|
| 1 | Om det finns några tilluftsintag på grannhus som kan störas av röken * | Om det finns några tilluftsintag på grannhus som kan störas av röken * | Kontrollera: Nej, inga kända tilluftsintag i närheten | Kontrollera: Nej, inga kända tilluftsintag i närheten | IDENTISK |
| 2 | Beskriv ändring i fritext * | Beskriv ändring i fritext * | Installation av eldstaden med invändig ny skorsten (Naldens Varmeindustri AB NVI 3000) i enbostadshus. Se bifogade handlingar. | Installation av eldstaden med invändig ny skorsten (Naldens Varmeindustri AB NVI 3000) i enbostadshus. Se bifogade handlingar. | IDENTISK |
| 3 | Påverkas fasad av installationen eller ändringen? * | Påverkas fasad av installationen eller ändringen? * | Nej | Nej | IDENTISK |
| 4 | På vilken typ av byggnad ska ändringen utföras? * | På vilken typ av byggnad ska ändringen utföras? * | Enbostadshus | Enbostadshus | IDENTISK |

## 0123

- Normal rendering: sidor=2, tabellrader=9
- Kompakt rendering: tabellrader=9

### Tabellens rader

| # | etikett normal | etikett kompakt | varde normal | varde kompakt | status |
|---|----|----|----|----|----|
| 1 | Märke och modell * | Märke och modell * | Fyll i | Fyll i | IDENTISK |
| 2 | Vikt * | Vikt * | Se prestandadeklarationen (bifogad) | Se prestandadeklarationen (bifogad) | IDENTISK |
| 3 | Vilken slags konstruktion eldstaden placeras på * | Vilken slags konstruktion eldstaden placeras på * | Fyll i | Fyll i | IDENTISK |
| 4 | Hur förbränningsluft tillförs eldstaden * | Hur förbränningsluft tillförs eldstaden * | Kontrollera: Via befintliga tilluftsventiler i rummet | Kontrollera: Via befintliga tilluftsventiler i rummet | IDENTISK |
| 5 | Tilluftsintag på grannhus * | Tilluftsintag på grannhus * | Kontrollera: Nej, inga kända tilluftsintag i närheten | Kontrollera: Nej, inga kända tilluftsintag i närheten | IDENTISK |
| 6 | Ev kommentar * | Ev kommentar * | Installation av eldstaden med invändig ny skorsten (Naldens Varmeindustri AB NVI 3000) i enbostadshus. Se bifogade handlingar. | Installation av eldstaden med invändig ny skorsten (Naldens Varmeindustri AB NVI 3000) i enbostadshus. | SKILLNAD |
| 7 | Påverkas fasad av installationen eller ändringen? * | Påverkas fasad av installationen eller ändringen? * | Nej | Nej | IDENTISK |
| 8 | I vilken typ av byggnad ska installationen/ändringen utföras? * | I vilken typ av byggnad ska installationen/ändringen utföras? * | Enbostadshus | Enbostadshus | IDENTISK |
| 9 | Ange önskat datum för byggstart * | Ange önskat datum för byggstart * | Datum efter startbesked (ÅÅÅÅ-MM-DD) | Datum efter startbesked (ÅÅÅÅ-MM-DD) | IDENTISK |

### Ovriga kompaktpass-andringar

- Noter: 5 normalt, 3 kompakt (indexer med skillnad: [0, 1, 2]; tillagda rader: 0 — byggstart hamnar har)
- Stegtexter andrade: steg 1 (Öppna e-tjänsten och logga in), steg 2 (Typ av ansökan/anmälan), steg 3 (Sök fastighet), steg 4 (Välj åtgärd), steg 6 (Ladda upp handlingar), steg 7 (Sökanderoll och dina uppgifter)
- efter_startbesked andrade: [1, 2, 3, 4]
- Tidslinje: normal=True, kompakt=False

## 0163

- Normal rendering: sidor=2, tabellrader=9
- Kompakt rendering: tabellrader=9

### Tabellens rader

| # | etikett normal | etikett kompakt | varde normal | varde kompakt | status |
|---|----|----|----|----|----|
| 1 | Märke och modell * | Märke och modell * | Fyll i | Fyll i | IDENTISK |
| 2 | Vikt * | Vikt * | Se prestandadeklarationen (bifogad) | Se prestandadeklarationen (bifogad) | IDENTISK |
| 3 | Vilken slags konstruktion eldstaden placeras på * | Vilken slags konstruktion eldstaden placeras på * | Fyll i | Fyll i | IDENTISK |
| 4 | Vem eller vilket företag som utför installationen * | Vem eller vilket företag som utför installationen * | Fyll i | Fyll i | IDENTISK |
| 5 | Hur förbränningsluft tillförs eldstaden * | Hur förbränningsluft tillförs eldstaden * | Kontrollera: Via befintliga tilluftsventiler i rummet | Kontrollera: Via befintliga tilluftsventiler i rummet | IDENTISK |
| 6 | Tilluftsintag på grannhus * | Tilluftsintag på grannhus * | Kontrollera: Nej, inga kända tilluftsintag i närheten | Kontrollera: Nej, inga kända tilluftsintag i närheten | IDENTISK |
| 7 | Beskriv ändring i fritext * | Beskriv ändring i fritext * | Installation av eldstaden med invändig ny skorsten (Naldens Varmeindustri AB NVI 3000) i enbostadshus. Se bifogade handlingar. | Installation av eldstaden med invändig ny skorsten (Naldens Varmeindustri AB NVI 3000) i enbostadshus. | SKILLNAD |
| 8 | Påverkas fasad av installationen eller ändringen? * | Påverkas fasad av installationen eller ändringen? * | Nej | Nej | IDENTISK |
| 9 | I vilken typ av byggnad ska installationen/ändringen utföras? * | I vilken typ av byggnad ska installationen/ändringen utföras? * | Enbostadshus | Enbostadshus | IDENTISK |

### Ovriga kompaktpass-andringar

- Noter: 6 normalt, 4 kompakt (indexer med skillnad: [0, 1, 2, 3]; tillagda rader: 0 — byggstart hamnar har)
- Stegtexter andrade: steg 1 (Öppna e-tjänsten och logga in), steg 2 (Typ av ansökan/anmälan), steg 3 (Sök fastighet), steg 4 (Välj åtgärd), steg 6 (Ladda upp handlingar), steg 7 (Sökanderoll och dina uppgifter)
- efter_startbesked andrade: [1, 2, 3, 4]
- Tidslinje: normal=True, kompakt=False

## 0186

- Normal rendering: sidor=2, tabellrader=10
- Kompakt rendering: tabellrader=10

### Tabellens rader

| # | etikett normal | etikett kompakt | varde normal | varde kompakt | status |
|---|----|----|----|----|----|
| 1 | Märke och modell * | Märke och modell * | Fyll i | Fyll i | IDENTISK |
| 2 | Vikt * | Vikt * | Se prestandadeklarationen (bifogad) | Se prestandadeklarationen (bifogad) | IDENTISK |
| 3 | Vilken slags konstruktion eldstaden placeras på * | Vilken slags konstruktion eldstaden placeras på * | Fyll i | Fyll i | IDENTISK |
| 4 | Vem eller vilket företag som utför installationen * | Vem eller vilket företag som utför installationen * | Fyll i | Fyll i | IDENTISK |
| 5 | Hur förbränningsluft tillförs eldstaden * | Hur förbränningsluft tillförs eldstaden * | Kontrollera: Via befintliga tilluftsventiler i rummet | Kontrollera: Via befintliga tilluftsventiler i rummet | IDENTISK |
| 6 | Tilluftsintag på grannhus * | Tilluftsintag på grannhus * | Kontrollera: Nej, inga kända tilluftsintag i närheten | Kontrollera: Nej, inga kända tilluftsintag i närheten | IDENTISK |
| 7 | Beskriv ändring i fritext * | Beskriv ändring i fritext * | Installation av eldstaden med invändig ny skorsten (Naldens Varmeindustri AB NVI 3000) i enbostadshus. Se bifogade handlingar. | Installation av eldstaden med invändig ny skorsten (Naldens Varmeindustri AB NVI 3000) i enbostadshus. | SKILLNAD |
| 8 | Påverkas fasad av installationen eller ändringen? * | Påverkas fasad av installationen eller ändringen? * | Nej | Nej | IDENTISK |
| 9 | I vilken typ av byggnad ska installationen/ändringen utföras? * | I vilken typ av byggnad ska installationen/ändringen utföras? * | Enbostadshus | Enbostadshus | IDENTISK |
| 10 | Ange önskat datum för byggstart * | Ange önskat datum för byggstart * | Datum efter startbesked (ÅÅÅÅ-MM-DD) | Datum efter startbesked (ÅÅÅÅ-MM-DD) | IDENTISK |

### Ovriga kompaktpass-andringar

- Noter: 5 normalt, 3 kompakt (indexer med skillnad: [0, 1, 2]; tillagda rader: 0 — byggstart hamnar har)
- Stegtexter andrade: steg 1 (Öppna e-tjänsten och logga in), steg 2 (Typ av ansökan/anmälan), steg 3 (Sök fastighet), steg 4 (Välj åtgärd), steg 6 (Ladda upp handlingar), steg 7 (Sökanderoll och dina uppgifter)
- efter_startbesked andrade: [1, 2, 3, 4]
- Tidslinje: normal=True, kompakt=False

## 2380

- Normal rendering: sidor=2, tabellrader=12
- Kompakt rendering: tabellrader=12

### Tabellens rader

| # | etikett normal | etikett kompakt | varde normal | varde kompakt | status |
|---|----|----|----|----|----|
| 1 | Märke och modell på eldstaden * | Märke och modell på eldstaden * | Fyll i | Fyll i | IDENTISK |
| 2 | Märke och modell på rökkanalen * | Märke och modell på rökkanalen * | Naldens Varmeindustri AB NVI 3000 | Naldens Varmeindustri AB NVI 3000 | IDENTISK |
| 3 | Vikt på eldstaden * | Vikt på eldstaden * | Se prestandadeklarationen (bifogad) | Se prestandadeklarationen (bifogad) | IDENTISK |
| 4 | Vilken slags konstruktion eldstaden placeras på * | Vilken slags konstruktion eldstaden placeras på * | Fyll i | Fyll i | IDENTISK |
| 5 | Vem eller vilket företag som utför installationen * | Vem eller vilket företag som utför installationen * | Fyll i | Fyll i | IDENTISK |
| 6 | Hur förbränningsluft tillförs eldstaden * | Hur förbränningsluft tillförs eldstaden * | Kontrollera: Via befintliga tilluftsventiler i rummet | Kontrollera: Via befintliga tilluftsventiler i rummet | IDENTISK |
| 7 | Om det finns några tilluftsintag på grannhus som kan störas av röken * | Om det finns några tilluftsintag på grannhus som kan störas av röken * | Kontrollera: Nej, inga kända tilluftsintag i närheten | Kontrollera: Nej, inga kända tilluftsintag i närheten | IDENTISK |
| 8 | Beskriv åtgärd i fritext * | Beskriv åtgärd i fritext * | Installation av eldstaden med invändig ny skorsten (Naldens Varmeindustri AB NVI 3000) i enbostadshus. Se bifogade handlingar. | Installation av eldstaden med invändig ny skorsten (Naldens Varmeindustri AB NVI 3000) i enbostadshus. | SKILLNAD |
| 9 | Påverkas fasad av installationen eller ändringen? * | Påverkas fasad av installationen eller ändringen? * | Nej | Nej | IDENTISK |
| 10 | I vilken typ av byggnad ska eldstaden installeras/ändras? * | I vilken typ av byggnad ska eldstaden installeras/ändras? * | Enbostadshus | Enbostadshus | IDENTISK |
| 11 | Ange när ni önskar börja bygga sökt åtgärd * | Ange när ni önskar börja bygga sökt åtgärd * | Datum efter startbesked (ÅÅÅÅ-MM-DD) | Datum efter startbesked (ÅÅÅÅ-MM-DD) | IDENTISK |
| 12 | Jag kommer att skicka in ett godkänt sotarprotokoll innan eldstaden tas i bruk | Jag kommer att skicka in ett godkänt sotarprotokoll innan eldstaden tas i bruk | Kryssa i | Kryssa i | IDENTISK |

### Ovriga kompaktpass-andringar

- Noter: 8 normalt, 6 kompakt (indexer med skillnad: [0, 1, 2, 3, 4, 5]; tillagda rader: 0 — byggstart hamnar har)
- Stegtexter andrade: steg 1 (Öppna e-tjänsten och logga in), steg 2 (Typ av ansökan/anmälan), steg 3 (Välj fastighet och åtgärd), steg 5 (Ladda upp handlingar), steg 6 (Sökanderoll och dina uppgifter)
- efter_startbesked andrade: [1, 2, 3, 4]
- Tidslinje: normal=True, kompakt=False

## 2580

- Normal rendering: sidor=1, tabellrader=4
- Kompakt rendering: INTE anropad (ryms pa 1 sida redan)

### Tabellens rader

| # | etikett normal | etikett kompakt | varde normal | varde kompakt | status |
|---|----|----|----|----|----|
| 1 | I vilken typ av byggnad ska eldstaden installeras? * | I vilken typ av byggnad ska eldstaden installeras? * | En- eller tvåbostadshus | En- eller tvåbostadshus | IDENTISK |
| 2 | Referens (Märkning av faktura) * | Referens (Märkning av faktura) * | Fyll i (t.ex. ditt namn eller projektbeteckning) | Fyll i (t.ex. ditt namn eller projektbeteckning) | IDENTISK |
| 3 | Ange rum * | Ange rum * | Fyll i (t.ex. Vardagsrum) | Fyll i (t.ex. Vardagsrum) | IDENTISK |
| 4 | Uppdatera kontaktuppgifterna under mina uppgifter | Uppdatera kontaktuppgifterna under mina uppgifter | AVKRYSSA | AVKRYSSA | IDENTISK |
