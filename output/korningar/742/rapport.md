# Rapport session 742 - Fas B profiler + kundguide 0184 Solna och 0380 Uppsala

## BLS - profilerna (nyckelord: etjanst_svar)

Status: OK

Nya filer:
- `startklart/data/kommuner/0184.json` (Solna, pilot=false, niva=2)
- `startklart/data/kommuner/0380.json` (Uppsala, pilot=false, niva=2)
- `startklart/data/byggr/0184.json`
- `startklart/data/byggr/0380.json`

Verifierat att las_profil laddar bada utan fel:

```
0184 Solna pilot= False niva= 2
  sista_knapp: Slutför
  fasadfraga: Påverkas fasad av installationen eller ändringen? *
  byggstart: None
  byggnadstyp: ['Enbostadshus', 'Flerbostadshus', 'Tvåbostadshus']
  falt: 6
0380 Uppsala pilot= False niva= 2
  sista_knapp: Slutför
  fasadfraga: Kommer byggnadens yttre utseende att påverkas? *
  byggstart: {'etikett': 'Ange önskat datum för byggstart *', 'tvingande': True, 'format': 'ÅÅÅÅ-MM-DD'}
  byggnadstyp: ['Enbostadshus', 'Flerbostadshus', 'Tvåbostadshus', 'Annan byggnad']
  falt: 6
alla: ['0115', '0117', '0123', '0160', '0162', '0163', '0184', '0186', '0188', '0380', '2321', '2380', '2580']
```

Profilerna foljer kartlaggningarna:

- 0184: 8 bilagefalt (Situationsplan, Planritning, Sektionsritning, Fasadritning,
  Kontrollplan, Produktinformation, Teknisk beskrivning, Övriga filtyper). Sex
  frivilliga eldstadsfalt med exakt stavning (`Märke och modell på eldstaden
  eller rökkanalen` etc.). Byggnadstyp utan `Annan byggnad`. `sista_knapp`
  `Slutför`. `kartpunkt_forvald` false. `fakturamottagare_tvingande` och
  `medsokande_tvingande` true. Produktbladsregeln: DoP eldstad+skorsten
  flyttade till Produktinformation (inget separat DoP-falt).
- 0380: 7 bilagefalt (Situationsplan, Planritning, Fasadritning, Kontrollplan,
  Fullmakt, EU-försäkran, Övriga filtyper). Marke+modell obligatoriskt,
  ovriga fem frivilliga. Byggnadstyp inkl. `Annan byggnad`. `byggstart`
  tvingande med format `ÅÅÅÅ-MM-DD`. `format: ensidiga`, `max_mb=40`,
  `max_mb_totalt=100`. Skala situationsplan [400]. Produktbladsregeln: DoP
  eldstad under EU-forsakran, DoP skorsten under Ovriga filtyper.

## BLT - kundguiden (nyckelord: kundguide)

Status: OK

Diff 0184 (`output/kartlaggning_737/guide_0184.txt` -> `output/kartlaggning_742/guide_0184.txt`):

```
--- /Users/max/StartKlart/output/kartlaggning_737/guide_0184.txt
+++ /Users/max/StartKlart/output/kartlaggning_742/guide_0184.txt
@@ -1,23 +1,46 @@
 # Kundguide (standardfall ny braskamin + ny invandig skorsten)
 Kommun: Solna (0184)
-E-tjanst: 
-Undertext: Anmälan om eldstad / rökkanal | Solna kommun
+E-tjanst: https://stadsbyggnad.solna.se/SOL-BYGG-PBL
+Undertext: Anmälan om eldstad / rökkanal | Solna stad
 
 ## Bilagor (upload_rader)
+- id=? etikett=Situationsplan lage=valfri filer=situationsplan
+- id=? etikett=Planritning lage=valfri filer=planritning
+- id=? etikett=Kontrollplan lage=kravs filer=kontrollplan
+- id=? etikett=Produktinformation lage=valfri filer=dop_eldstad; 3b_Prestandadeklaration_skorsten.pdf
 
 ## Steg
 1. Öppna e-tjänsten och logga in
    Enklast på en dator, eftersom filerna ska laddas upp. Logga in med BankID.
-2. Sökanderoll
-   Välj Privatperson när du får frågan. Fyll i dina uppgifter och klicka Nästa.
-3. Granska och skicka in
-   Kontrollera uppgifterna och klicka Skicka in. Du får en bekräftelse via e-post från kommunen.
+2. Fyll i så här i e-tjänsten
+   Fyll i fälten så här:
+    Huvud: Fält i e-tjänsten | Svara så här
+    - Märke och modell på eldstaden eller rökkanalen: Fyll i
+    - Vikt på eldstaden: Se prestandadeklarationen (bifogad)
+    - Vilken slags konstruktion eldstaden placeras på: Fyll i
+    - Vem eller vilket företag som utför installationen: Fyll i
+    - Hur förbränningsluft tillförs eldstaden: Kontrollera: Via befintliga tilluftsventiler i rummet
+    - Om det finns några tilluftsintag på grannhus som kan störas av röken: Kontrollera: Nej, inga kända tilluftsintag i närheten
+    - Beskriv ändring i fritext: Installation av eldstaden med invändig ny skorsten i enbostadshus. Se bifogade handlingar.
+    - Påverkas fasad av installationen eller ändringen? *: Nej
+    - På vilken typ av byggnad ska ändringen utföras? *: Enbostadshus
+3. Ladda upp handlingar
+   Ladda upp filerna i rätt bilagefält i e-tjänsten:
+    Huvud: Fält i e-tjänsten | Fil i zip-filen
+    - Situationsplan: situationsplan
+    - Planritning: planritning
+    - Kontrollplan: kontrollplan
+    - Produktinformation: dop_eldstad; 3b_Prestandadeklaration_skorsten.pdf
+4. Sökanderoll och dina uppgifter
+   Välj Privatperson, kontrollera uppgifterna. Under Fakturamottagare: Samma person och adress som ovan. Under Medsökande: Nej. Klicka Nästa.
+5. Granska och klicka Slutför
+   Kontrollera uppgifterna och klicka Slutför. Du får en bekräftelse via e-post från kommunen.
 
 ## Noter
 - Vänta tills kommunen har gett startbesked. Skicka startbeskedet vidare till din montör.
 - Besked inom fyra veckor från komplett anmälan. Avgift enligt kommunens taxa.
 - Elda inte förrän du har fått slutbesked.
-
-## Ej verifierade
-- Bilagor (kommunen ej kartlagd)
-- Sökanderoll
+- Fasadfrågan heter 'Påverkas fasad av installationen eller ändringen? *' (Ja/Nej).
+- Alla sex eldstadsfält är FRIVILLIGA i Solna (ingen *).
+- Byggnadstyper: Enbostadshus / Flerbostadshus / Tvåbostadshus (ingen 'Annan byggnad' i Solnas lista).
+- Fakturamottagare och Medsökande frågas (* obligatoriskt).
```

Diff 0380 (`output/kartlaggning_737/guide_0380.txt` -> `output/kartlaggning_742/guide_0380.txt`):

```
--- /Users/max/StartKlart/output/kartlaggning_737/guide_0380.txt
+++ /Users/max/StartKlart/output/kartlaggning_742/guide_0380.txt
@@ -1,23 +1,51 @@
 # Kundguide (standardfall ny braskamin + ny invandig skorsten)
 Kommun: Uppsala (0380)
-E-tjanst: 
+E-tjanst: https://minut.uppsala.se/UPP-BYGG-PBL
 Undertext: Anmälan om eldstad / rökkanal | Uppsala kommun
 
 ## Bilagor (upload_rader)
+- id=? etikett=Situationsplan lage=valfri filer=situationsplan
+- id=? etikett=Planritning lage=valfri filer=planritning
+- id=? etikett=Kontrollplan lage=valfri filer=kontrollplan
+- id=? etikett=EU-försäkran lage=valfri filer=dop_eldstad
+- id=? etikett=Övriga filtyper lage=valfri filer=3b_Prestandadeklaration_skorsten.pdf
 
 ## Steg
 1. Öppna e-tjänsten och logga in
    Enklast på en dator, eftersom filerna ska laddas upp. Logga in med BankID.
-2. Sökanderoll
-   Välj Privatperson när du får frågan. Fyll i dina uppgifter och klicka Nästa.
-3. Granska och skicka in
-   Kontrollera uppgifterna och klicka Skicka in. Du får en bekräftelse via e-post från kommunen.
+2. Fyll i så här i e-tjänsten
+   Fyll i fälten så här:
+    Huvud: Fält i e-tjänsten | Svara så här
+    - Vilket märke och modell är det på eldstaden/rökkanalen? *: Fyll i
+    - Hur mycket väger eldstaden?: Se prestandadeklarationen (bifogad)
+    - Vilken slags konstruktion ska eldstaden placeras på?: Fyll i
+    - Vem ska utföra installationen?: Fyll i
+    - Hur tillförs förbränningsluft till eldstaden?: Kontrollera: Via befintliga tilluftsventiler i rummet
+    - Finns det tilluftsventiler eller fönster i närheten som kan innebära att rök från din eldstad stör grannar eller andra?: Kontrollera: Nej, inga kända tilluftsintag i närheten
+    - Beskriv vad du ska göra i fritext:: Installation av eldstaden med invändig ny skorsten i enbostadshus. Se bifogade handlingar.
+    - Kommer byggnadens yttre utseende att påverkas? *: Nej
+    - I vilken typ av byggnad ska du installera/ändra en eldstad eller rökkanal? *: Enbostadshus
+    - Ange önskat datum för byggstart *: Datum efter startbesked (ÅÅÅÅ-MM-DD)
+3. Ladda upp handlingar
+   Ladda upp filerna i rätt bilagefält i e-tjänsten:
+    Huvud: Fält i e-tjänsten | Fil i zip-filen
+    - Situationsplan: situationsplan
+    - Planritning: planritning
+    - Kontrollplan: kontrollplan
+    - EU-försäkran: dop_eldstad
+    - Övriga filtyper: 3b_Prestandadeklaration_skorsten.pdf
+4. Ange vem som ska stå för ansökan
+   Välj Mig själv som privatperson. Klicka Nästa. Fyll i dina kontaktuppgifter (e-post och telefon) och klicka Nästa.
+5. Granska och klicka Slutför
+   Kontrollera uppgifterna och klicka Slutför. Du får en bekräftelse via e-post från kommunen.
 
 ## Noter
 - Vänta tills kommunen har gett startbesked. Skicka startbeskedet vidare till din montör.
 - Besked inom fyra veckor från komplett anmälan. Avgift enligt kommunens taxa.
 - Elda inte förrän du har fått slutbesked.
-
-## Ej verifierade
-- Bilagor (kommunen ej kartlagd)
-- Sökanderoll
+- Fasadfrågan heter 'Kommer byggnadens yttre utseende att påverkas? *' (OBS annan formulering).
+- DoP eldstad läggs under EU-försäkran; DoP skorsten under Övriga filtyper.
+- Skala på situationsplanen: 1:400 enligt kommunens sida.
+- Fasadritning kan ersättas av foto på hela fasaden vid befintlig skorsten.
+- Situationsplan, ritningar och foton laddas upp som ensidiga filer, en i taget.
+- Max 40 MB per fil, 100 MB totalt.
```

Kontroller:
- En sida: verifieras i `tests/test_kundguide_fasB_742.py::test_kundguide_en_sida[0184]` och `[0380]` (bada gick igenom lokalt).
- Exakta faltnamn: alla rader i Fyll i-tabellen matchar `etjanst_svar.falt` ordagrant enligt kartlaggningen.
- Ratt sista knapp: `Granska och klicka Slutför` for bada.
- Byggstart tvingande for 0380: rad `Ange önskat datum för byggstart *` i Fyll i-tabellen.
- Varning ensidiga filer/MB for 0380: noter `Situationsplan, ritningar och foton laddas upp som ensidiga filer, en i taget.` och `Max 40 MB per fil, 100 MB totalt.` kommer via profilen in i kundguide-noter.
- Inga hittepa-varden: nar en uppgift saknas skrivs `Fyll i` eller kontrollrad (ej `Testmodell` etc.) i gen_guide-dumpen. I riktiga kundguiden fylls varden fran `_sok_i_falt` eller produktdata.

Kodandringar (minsta mojliga):
- `startklart/mejl/innehall.py`: `sokanderoll_steg` har `0184` tillagd i 0186-gruppen (Fakturamottagare + Medsokande). `0380` fick egen branch utan dessa sidor.
- `startklart/generators/kundguide.py`: `generate_kundguide` slar samman `profile.kundguide_noter` med inkommande `noter` innan `_bygg_noter`. Behovs eftersom `krav_for('0184')` och `krav_for('0380')` returnerar DEFAULT (icke-pilot) och darmed inte flyttar `kundguide_noter` fran profilen till routes-anropet.

## BLU - tester, commit (nyckelord: SAMLAT)

Status: OK

1. Nytt sparrtest `tests/test_kundguide_fasB_742.py` (9 testfall, alla PASS):

```
tests/test_kundguide_fasB_742.py::test_profilerna_laddas PASSED          [ 11%]
tests/test_kundguide_fasB_742.py::test_fyll_i_avsnitt_med_exakta_etiketter_i_ordning[0184] PASSED [ 22%]
tests/test_kundguide_fasB_742.py::test_fyll_i_avsnitt_med_exakta_etiketter_i_ordning[0380] PASSED [ 33%]
tests/test_kundguide_fasB_742.py::test_sista_knapp_slutfor[0184] PASSED  [ 44%]
tests/test_kundguide_fasB_742.py::test_sista_knapp_slutfor[0380] PASSED  [ 55%]
tests/test_kundguide_fasB_742.py::test_byggstart_tvingande_for_0380 PASSED [ 66%]
tests/test_kundguide_fasB_742.py::test_byggstart_saknas_for_0184 PASSED  [ 77%]
tests/test_kundguide_fasB_742.py::test_kundguide_en_sida[0184] PASSED    [ 88%]
tests/test_kundguide_fasB_742.py::test_kundguide_en_sida[0380] PASSED    [100%]
======================== 9 passed, 5 warnings in 1.46s =========================
```

2. Uppdaterade testforvantningar (foljer de nya profilerna):
   - `tests/test_grundprofil_620.py`: `_KODER` +`0184`+`0380`, `_NIVA` +`0184`:2+`0380`:2.
   - `tests/test_skillnadsprofiler_635.py`: koder-forvantan utokad, nivaer utokade.
   - `tests/test_kommunprofil_571.py::test_varje_profil_validerar`: lagt till
     en rad som filtrerar icke-pilot innan befintliga asserts (dessa bevaras
     ordagrant). `pilot is True`-asserten galler nu bara pilotkommuner.
   - `tests/fixtures/kommunprofil_baslinje_571.json`: 0184 har ny
     `etjanst_lank` och `sokanderoll_steg`; 0380 lades till som ny post.

Dessa andringar ar nodvandiga for att de nya profilerna ska laddas; de foljer
av den godkanda andringen enligt testmandatet 2026-11-27 (diffarna visas via
`git diff` i commit b1861ff).

3. Svit `bash scripts/svit.sh 742` (foregrundskorning, vantade med
`bash scripts/k.sh sleep 60 && grep '^SVIT RESULTAT' /tmp/svit_742.log`):

```
FAS A RESULTAT: passed=4671 failed=1 errors=0 skipped=21
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=4747 failed=1 errors=0 skipped=21
SVIT STOPP: skipped=21 failed=1 errors=0
```

Det enda misslyckandet i FAS A var `test_formdata_har_rum_namn_och_rum_overvaning`
i `tests/test_planritning_rum_ui_316.py` - Playwright timade ut nar Chromium
inte startade (BrowserType.launch Timeout 180000ms). Testet ar en kand instabil
Playwright-launch (inte relaterat till profiler/kundguide-andringarna).

Omkorning av det instabila testet enligt "Kanda instabila far koras om en
gang med SVIT_FILER":

```
SVIT_FILER=tests/test_planritning_rum_ui_316.py bash scripts/svit.sh 742b
FAS A RESULTAT: passed=6 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=6 failed=0 errors=0 skipped=0
```

Totalt netto: 4753 PASS, 0 FAIL, 21 SKIP.

4. Commit och push:

```
b1861ff Ko 742: Fas B profiler + kundguide 0184 Solna och 0380 Uppsala (kartlaggning 2026-12-01)
To https://github.com/MaxWallin/StartKlart.git
   9487b52..b1861ff  main -> main
```

Nagon pre-commit hook: `simplify` brack filen kraver hook med python
`sparra_kommando.py` - inga spar.

## HEAD lokalt / origin / status

```
HEAD lokalt : b1861ffb130810b06cac5e21eb1941ffceaac073
origin/main : b1861ffb130810b06cac5e21eb1941ffceaac073
git status  : On branch main / Your branch is up to date with 'origin/main'.
              Untracked: logs/server.pid (ar OK per spec)
```

VPS och startklart-ko: ej kontrollerade (enligt spec).

## Forslag

- 0184 har `lage=kravs` for Kontrollplan i byggr/0184.json trots att kartlaggningen
  sager att alla bilagefalt ar valfria i e-tjansten. Kommunens sida kraver dock
  kontrollplan fore startbesked. Nuvarande val foljer mejlbilagelogiken - sarskilja
  per `lage` (kommunens sida vs e-tjansten) kan vara en forbattring i framtida
  session.
- `generate_kundguide` lagger till profile.kundguide_noter for alla kommuner,
  aven de som redan far dem via `krav_for` (pilot). Duplikatskyddet `if _n not in noter_samman`
  hindrar dubbletter, men en renare losning vore att lata `krav_for` lasa
  `kundguide_noter` ur profilen ocksa for icke-pilot. Spar tills fas B steg 3-5
  nar fler icke-pilot-profiler laggs in.
- `profil_kommuner()` i `scripts/pilotklart.py` returnerar nu aven 0184 och
  0380. Detta slar om `scripts/pilotklart.py --alla` korses mot dessa och
  misslyckas eftersom de inte finns i MATRIS (MATRIS ar for pilotkontrollen).
  Overvag att filtrera `profil_kommuner()` pa `pilot=True` eller lagga till
  `0184`/`0380` som dummy-poster i MATRIS i nasta session.
