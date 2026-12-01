# Session 717 - Kundguidens tabell "Fyll i så här i e-tjänsten"

## BIX - data i profilerna (etjanst_svar)

Status: OK

La till `eldstad.etjanst_svar` i alla 10 kommunprofiler (0160, 0115, 0188, 0117, 0162, 0123, 0163, 0186, 2380, 2580). Blocket har exakta e-tjänst-etiketter ur kartlaggning_<kod>_2026-11-30.md, i kommunens ordning, med `kalla` per falt, `fasadfraga`, `byggnadstyp`, `byggstart`, `sista_knapp`, `kartpunkt_forvald`, `sok_fastighet_kryss`. 2380 har `sotarprotokoll_kryss`. 2580 har `referens_tvingande`, `ange_rum`, `avkryssa_uppdatera_kontakt`, `fasadritning_kravs_ny_skorsten`.

Verifiering:

```
0160 OK falt=0 fasadfraga=True sista=Slutför
0115 OK falt=6 fasadfraga=True sista=Slutför
0188 OK falt=6 fasadfraga=False sista=Slutför
0117 OK falt=6 fasadfraga=True sista=Slutför
0162 OK falt=1 fasadfraga=True sista=Slutför
0123 OK falt=5 fasadfraga=True sista=Slutför
0163 OK falt=6 fasadfraga=True sista=Slutför
0186 OK falt=6 fasadfraga=True sista=Slutför
2380 OK falt=7 fasadfraga=True sista=Slutför
2580 OK falt=0 fasadfraga=False sista=Signera och skicka in
```

## BIY - kundguiden (Fyll i-tabell + stegtexter)

Status: OK

`startklart/generators/kundguide.py`: nya hjalpare `_las_etjanst_svar`, `_norm_etikett`, `_sok_i_falt`, `_bygg_fritext_std`, `_bygg_fyll_i_717`. `_bygg_steg` ersatter "Fyll i uppgifter" med "Fyll i så här i e-tjänsten" nar profilen har `etjanst_svar`. Sista knappen hamtas ur `etjanst_svar.sista_knapp` (Slutför/Signera och skicka in). `startklart/mejl/innehall.py::fulla_steg` matchar nya rubriken.

Varden mappas pa ur etjanst_falt via `kalla`-monster. Saknat varde ger "Fyll i" utom `forbranningsluft` ("Via befintliga tilluftsventiler i rummet") och `tilluft_grannar` ("Nej, inga kända tilluftsintag i närheten"). Fritexten byggs ur `marke_modell` + skorsten-typ.

Ny `output/kartlaggning_717/` med 10 guide_<kod>.txt.

### Diff 0115 (helt)

```
@@ -15,16 +15,28 @@
    Ange din fastighetsbeteckning eller adress och välj din fastighet i listan (om fastigheten finns två gånger, välj den första). Klicka Nästa. På nästa sida, Information om fastigheten: kontrollera adressen, peka ut byggnaden på kartan om ingen punkt är vald, klicka Nästa.
 3. Välj åtgärd
    Välj Eldstad i listan. Klicka Nästa.
-4. Ladda upp handlingar
+4. Fyll i så här i e-tjänsten
+   Fyll i dessa Svar i e-tjänsten enligt tabellen:
+    Huvud: Fält i e-tjänsten | Skriv/välj
+    - Märke och modell på eldstaden eller rökkanalen *: Fyll i
+    - Vikt på eldstaden *: Fyll i
+    - Vilken slags konstruktion eldstaden placeras på *: Fyll i
+    - Vem eller vilket företag som utför installationen *: Fyll i
+    - Hur förbränningsluft tillförs eldstaden *: Via befintliga tilluftsventiler i rummet
+    - Om det finns några tilluftsintag på grannhus som kan störas av röken *: Nej, inga kända tilluftsintag i närheten
+    - Beskriv ändring i fritext *: Installation av eldstaden med utanpåliggande ny skorsten. Se bifogade handlingar.
+    - Påverkas fasad av installationen eller ändringen? *: Ja
+    - På vilken typ av byggnad ska ändringen utföras? *: Enbostadshus
+5. Ladda upp handlingar
    Ladda upp filerna i rätt bilagefält i e-tjänsten:
     Huvud: Fält i e-tjänsten | Fil i zip-filen
     - Fasad/planritning: fasad; planritning
     - Övrigt: situationsplan; dop_eldstad; 3b_Prestandadeklaration_skorsten.pdf
     - Förslag till kontrollplan: kontrollplan
-5. Sökanderoll och dina uppgifter
+6. Sökanderoll och dina uppgifter
    Välj Privatperson. Fyll i/kontrollera dina uppgifter. Välj Samma person och adress som ovan under Fakturamottagare och Nej under Medsökande. Klicka Nästa.
-6. Granska och skicka in
-   Kontrollera uppgifterna och klicka Skicka in. Du får en bekräftelse via e-post från kommunen.
+7. Granska och skicka in
+   Kontrollera uppgifterna och klicka Slutför. Du får en bekräftelse via e-post från kommunen.
```

### Diff 0162 (helt)

```
@@ -19,19 +19,26 @@
    Ange din fastighetsbeteckning och välj din fastighet i listan när förslagen visas. Klicka Nästa.
 4. Välj åtgärd
    Välj Eldstad, installation eller ändring i listan. Klicka Nästa.
-5. Ladda upp handlingar
+5. Fyll i så här i e-tjänsten
+   Fyll i dessa Svar i e-tjänsten enligt tabellen:
+    Huvud: Fält i e-tjänsten | Skriv/välj
+    - Om det finns några tilluftsintag på grannhus som kan störas av röken *: Nej, inga kända tilluftsintag i närheten
+    - Beskriv ändring i fritext *: Installation av eldstaden med utanpåliggande ny skorsten. Se bifogade handlingar.
+    - Påverkas fasad av installationen eller ändringen? *: Ja
+    - På vilken typ av byggnad ska ändringen utföras? *: Enbostadshus
+6. Ladda upp handlingar
...
-8. Granska och skicka in
-   Kontrollera uppgifterna och klicka Skicka in.
+9. Granska och skicka in
+   Kontrollera uppgifterna och klicka Slutför.
```

### Diff 2380 (helt)

```
@@ -19,7 +19,22 @@
-5. Ladda upp handlingar
+5. Fyll i så här i e-tjänsten
+   Fyll i dessa Svar i e-tjänsten enligt tabellen:
+    Huvud: Fält i e-tjänsten | Skriv/välj
+    - Märke och modell på eldstaden *: Fyll i
+    - Märke och modell på rökkanalen *: Fyll i
+    - Vikt på eldstaden *: Fyll i
+    - Vilken slags konstruktion eldstaden placeras på *: Fyll i
+    - Vem eller vilket företag som utför installationen *: Fyll i
+    - Hur förbränningsluft tillförs eldstaden *: Via befintliga tilluftsventiler i rummet
+    - Tilluftsintag på grannhus *: Nej, inga kända tilluftsintag i närheten
+    - Beskriv åtgärd i fritext *: Installation av eldstaden med utanpåliggande ny skorsten. Se bifogade handlingar.
+    - Påverkas fasad av installationen eller ändringen? *: Ja
+    - I vilken typ av byggnad ska eldstaden installeras/ändras? *: Enbostadshus
+    - Ange när ni önskar börja bygga sökt åtgärd *: Datum efter startbesked (ÅÅÅÅ-MM-DD)
+    - Jag kommer att skicka in ett godkänt sotarprotokoll innan eldstaden tas i bruk: Kryssa i
+6. Ladda upp handlingar
...
-7. Granska och skicka in
-   Kontrollera uppgifterna och klicka Skicka in.
+8. Granska och skicka in
+   Kontrollera uppgifterna och klicka Slutför.
```

### Diff 2580 (helt)

```
@@ -21,14 +21,21 @@
-7. Ladda upp handlingar
+7. Fyll i så här i e-tjänsten
+   Fyll i dessa Svar i e-tjänsten enligt tabellen:
+    Huvud: Fält i e-tjänsten | Skriv/välj
+    - I vilken typ av byggnad ska eldstaden installeras? *: En- eller tvåbostadshus
+    - Referens (Märkning av faktura) *: Fyll i (t.ex. ditt namn eller projektbeteckning)
+    - Ange rum *: Fyll i (t.ex. Vardagsrum)
+    - Uppdatera kontaktuppgifterna under mina uppgifter: AVKRYSSA
+8. Ladda upp handlingar
...
-8. Granska och skicka in
-   Kontrollera uppgifterna och klicka Skicka in.
+9. Granska och skicka in
+   Kontrollera uppgifterna och klicka Signera och skicka in.
```

### Sammandrag ovriga sex (0160, 0188, 0117, 0123, 0163, 0186)

Alla fick nytt steg "Fyll i så här i e-tjänsten" med kommunens falt-etiketter i ordning, fasadfraga "Ja" (vid utanpaliggande), byggnadstyp "Enbostadshus" (0117 saknar fragan - ingen rad), byggstart-rad dar e-tjansten har falt (0188, 0117, 0123, 0186, 2380). Sista knappen uppdaterad till "Slutför". 0160 fick dessutom en text om informativa punktlista-faltet.

## BIZ - tester, commit

Status: OK

Nya `tests/test_kundguide_etjanst_717.py` med 61 tester. Befintliga tester uppdaterade:
- `tests/test_kundguide.py::test_kundguide_etjanst_falt_i_pdf`: byte kommun_kod 0160 -> 9999 (fallback-flode, ingen etjanst_svar).
- `tests/test_kundguide_k2.py::_RUBRIK_KIND_FORSTA`: lagg till rad ('Fyll i s\u00e5 h\u00e4r', 'uppgifter').
- `tests/fixtures/kommunprofil_baslinje_571.json` och `tests/fixtures/skillnadsprofiler_fore_635.json`: regenererade for nya etjanst_svar-blocken.

Sviten (bash scripts/svit.sh 717):

```
FAS A RESULTAT: passed=4579 failed=0 errors=0 skipped=10
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=4655 failed=0 errors=0 skipped=10
```

Playwright kordes ej (ingen frontend-andring i denna session).

Commit:

```
9bca506 Ko 717: kundguiden fyll-i-tabell per kommun ur inloggad kartlaggning 2026-11-30
```

Nyckelord: SAMLAT.

## Forslag

1. **Formulardata till kundguiden:** `routes/eldstad.py::_em_entry` stoppar in ett semantiskt `kalla`-falt sa att kundguiden inte behover pattern-matcha etikett. Da kan tabellen alltid plocka ratt varde ur formulardatan oavsett om kommunens etikett avviker fran byggr. Berorar bara en rad kod.
2. **Punktlistan i 0160:** Nar kunden fyller i Tabys informativa punktlista visas den som text i stegtexten. Overvag att lagga den som egna rader i tabellen med varde "Skriv i beskrivning" om layout-bredden racker.
3. **Ange rum / Referens for 2580:** idag blir vardet alltid "Fyll i". Om formularet lagger till rum-falt (tabell i resultatsidan) kan kundguiden fylla i. Billig vinst.
4. **Byggstart-datum:** Om profilen har `byggstart_offset_veckor` kan guiden rakna ut faktiskt datum (dagens + 6v) och skriva ut som default. Spar mojliga fel hos kunden.
5. **2580 fasadritning vid ny skorsten:** `etjanst_svar.fasadritning_kravs_ny_skorsten=true` ar satt men anvands inte av upload_rader. Nasta session kan koppla det till logik i upload.py sa att fasadritning visas som "kravs" i bilagetabellen vid utanpaliggande skorsten.
6. **gen_guide.py i output/kartlaggning_717:** generatorn ligger under output/ som tracakatalog. Bor kanske flyttas till scripts/ dir sa att varje session inte duplicerar koden.

## HEAD / origin / VPS

HEAD main: `9bca506fdd4f65d0b7dd6356754ae55ec8c7d425`
origin/main: `9bca506fdd4f65d0b7dd6356754ae55ec8c7d425`
VPS: ej kontrollerad (ingen deploy i denna session).

git status:

```
On branch main
Your branch is up to date with 'origin/main'.
nothing to commit, working tree clean
```
