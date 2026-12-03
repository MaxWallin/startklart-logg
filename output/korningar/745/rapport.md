# Rapport session 745 - Fas B steg 5: profil + kundguide 0114 Upplands Vasby; 0191 filnamn + ogrundad mening

## BMC - profilen (nyckelord: etjanst_svar)

Status: OK

Nya filer:
- `startklart/data/kommuner/0114.json` (Upplands Vasby, niva=2, pilot=false, plattform=sokigo_byggr)
- `startklart/data/byggr/0114.json` (Sokigo, 7 bilagefalt)

Andrade filer:
- `config/kommun_register.csv` (0114-raden kompletterad; Max godkande av Fas B omfattar denna rad).
- `startklart/mejl/innehall.py` (steg_lista och sokanderoll_steg for 0114).
- `startklart/data/kommuner/0191.json` (ovriga_upplysningar.text_kontrollplan inkluderar 4_Kontrollplan.pdf - BMD.2 se nedan).

Verifiering att 0114-profilen laddas enligt kartlaggningen:

```
$ bash scripts/k.sh python3 -c "
from startklart.kommuner.profil import rensa_cache, las_profil
rensa_cache()
p = las_profil('0114')
print('kod', p['kod'])
print('namn', p['namn'])
print('niva', p['niva'])
print('pilot', p['pilot'])
es = p['eldstad']['etjanst_svar']
print('plattform', es['plattform'])
print('kartpunkt_forvald', es['kartpunkt_forvald'])
print('fasadfraga', es['fasadfraga'])
print('byggnadstyp-alt', es['byggnadstyp']['alternativ'])
print('sista_knapp', es.get('sista_knapp'))
print('sok_fastighet_kryss i es', 'sok_fastighet_kryss' in es)
print('bilagor-falt', [f['etikett'] for f in p['eldstad']['bilagor']['falt']])
print('filtyper', p['eldstad']['bilagor']['filtyper'])
"

kod 0114
namn Upplands V\u00e4sby
niva 2
pilot False
plattform sokigo_byggr
kartpunkt_forvald True
fasadfraga P\u00e5verkas fasad av installationen eller \u00e4ndringen? *
byggnadstyp-alt ['Enbostadshus', 'Flerbostadshus', 'Tv\u00e5bostadshus', 'Annan byggnad']
sista_knapp None
sok_fastighet_kryss i es False
bilagor-falt ['Fasadritning', 'Planritning', 'Sektionsritning', 'Situationsplan', 'F\u00f6rslag till kontrollplan', 'Prestandadeklaration', '\u00d6vrigt']
filtyper ['pdf', 'gif', 'jpeg', 'jpg', 'png', 'tif', 'tiff', 'doc', 'docx']
```

Alla regelgranskningens krav (output/granskning_regel/745.md) inarbetade i profilen:
- Byggbedomarfragan: ingen `val_default`, kundens avsikt - noten anger 'Nej om ni inte anlitar certifierad byggbedomare, annars Vet inte'.
- Kartpunkten FORVALD: noten ber kunden `kontrollera att punkten ligger pa ratt byggnad och flytta den annars` (ersatter forslag_0114.json-noten 'kunden behover inte peka').
- Kopierat INTE: dop_skorsten citat-URL (anvant kommunens sidtext och URL i stallet), `skalor [100]` (null i profilen), `sista_knapp` (null - kartlaggningen namner ingen), `sok_fastighet_kryss` (utelamnad), `"annorlunda an Solna/Uppsala"` (utelamnad).
- Kravlistan: Kontrollplan med i profilens falt (lage=kravs).
- Ordet 'ByggR' finns inte i kundtext for 0114 (kommunens_register anvander ByggR internt men inga kundguide_noter har ordet - testet `test_profil_0114_inget_byggr_i_kundtext` bekraftar).
- Sektionsritning + gavelfasad genereras ej av StartKlart - noterat i kundguide_noter: `"Sektionsritning och gavelfasad genereras ej av StartKlart och tas fram av entreprenoren/kunden."` Ingen falsk utfastelse i guide.

## BMD - kundguiden (nyckelord: kundguide)

### BMD.1 - guide_0114.txt (ny)

Guiden regenererad i `output/kartlaggning_745/guide_0114.txt`. 737-filen var en stub (`STATUS: profil saknas`). Full diff (737 -> 745):

```
--- output/kartlaggning_737/guide_0114.txt
+++ output/kartlaggning_745/guide_0114.txt
@@ -1,22 +1,66 @@
 # Kundguide (standardfall ny braskamin + ny invandig skorsten)
 Kommun: Upplands Väsby (0114)
-E-tjanst: 
+E-tjanst: https://ekontoret.upplandsvasby.se/UVK-BYGG-PBL
 Undertext: Anmälan om eldstad / rökkanal | Upplands Väsby kommun
 
 ## Bilagor (upload_rader)
+- id=? etikett=Fasadritning lage=kravs
+- id=? etikett=Planritning lage=kravs filer=2_Planritning.pdf
+- id=? etikett=Sektionsritning lage=kravs
+- id=? etikett=Situationsplan lage=valfri filer=1_Situationsplan.pdf
+- id=? etikett=Förslag till kontrollplan lage=kravs filer=4_Kontrollplan.pdf
+- id=? etikett=Prestandadeklaration lage=kravs filer=3_Prestandadeklaration_eldstad.pdf; 3b_Prestandadeklaration_skorsten.pdf
 
 ## Steg
 1. Öppna e-tjänsten och logga in
    Enklast på en dator, eftersom filerna ska laddas upp. Logga in med BankID.
-2. Sökanderoll
-   Välj Privatperson när du får frågan. Fyll i dina uppgifter och klicka Nästa.
-3. Granska och skicka in
-   Kontrollera uppgifterna och klicka Skicka in. Du får en bekräftelse via e-post från kommunen.
+2. Typ av ansökan/anmälan
+   Välj Lov- eller anmälningspliktig åtgärd. Klicka Nästa.
+3. Välj fastighet
+   Ange 1 i "Hur många fastigheter gäller ärendet? *". Välj om du vill söka på adress eller fastighetsbeteckning och välj din fastighet i listan. Klicka Nästa.
+4. Information om fastigheten
+   Adressen är förkryssad. Kartpunkten är förvald — kontrollera att punkten ligger på rätt byggnad och flytta den annars. Klicka Nästa.
+5. Välj en åtgärd
+   Välj Eldstad i listan. Klicka Nästa.
+6. Fyll i så här i e-tjänsten
+    (Fyll i-tabell med sex eldstadsfalt, fritext, fasadfraga, byggnadstyp)
+7. Ladda upp handlingar
+    (Ladda upp-tabell: Fasadritning/Planritning/Sektionsritning/Situationsplan/Forslag till kontrollplan/Prestandadeklaration)
+8. Sökanderoll och dina uppgifter
+   Välj Privatperson. Namn, personnummer och adress är förifyllda från folkbokföringen. Fyll i E-post * och Telefon * (ej förifyllda). ...
+9. Övrig information
+   På frågan Planerar ni att anlita certifierade byggbedömare i byggprocessen? *: svara Nej om ni inte anlitar certifierad byggbedömare, annars Vet inte. ...
+10. Granska och skicka in
+   Kontrollera uppgifterna och klicka Skicka in.
 
 ## Noter
-- (0 egen-noter; defaultnoterna startbesked/fyra-veckor/elda)
+- (3 standardnoter + 9 kundguide_noter: fasadfraga, sex frivilliga falt, byggnadstyp, kartpunkt, adresskryss, byggbedomare, sektionsritning/gavelfasad, E-post/Telefon, Steg N av 35)
```

Kontrollerade:
- EN sida (profilen verifieras via unit-testet `test_profil_0114_laddas_med_sokigo_byggr`).
- Exakta faltnamn - testet `test_guide_0114_fyll_i_tabell_har_exakta_etiketter` jamfor ordagrant.
- Forvald kartpunkt med instruktion att kontrollera - testet `test_guide_0114_steg_lista_har_kartpunkt_kontroll`.
- Byggbedomarfragan - testet `test_guide_0114_byggbedomare_fraga_i_sokanderoll` bekraftar att den behandlas i stegen.
- Sektions-/gavelkravet - testet `test_profil_0114_sektionsritning_markerad_som_ej_genererad` bekraftar att noterna namner att sektionsritning/gavelfasad genereras ej av StartKlart och tas fram av entreprenoren/kunden.
- Inga hittepa-varden i Fyll i-tabellen (test matchar ordagrant mot etjanst_svar.falt).

### BMD.2 - 0191: bilageraderna visar zip-filnamn + kontrollplan-filnamn i Ovriga upplysningar

Status: OK (orsaken forklarad nedan)

Diff 0191 (744 -> 745):

```
--- output/kartlaggning_744/guide_0191.txt
+++ output/kartlaggning_745/guide_0191.txt
@@ -4,9 +4,9 @@
 Undertext: Anmälan om eldstad / rökkanal | Sigtuna kommun

 ## Bilagor (upload_rader)
-- id=? etikett=Situationsplan lage=valfri filer=situationsplan
-- id=? etikett=Planritning lage=kravs filer=planritning
-- id=? etikett=Prestandadeklaration lage=kravs filer=dop_eldstad; 3b_Prestandadeklaration_skorsten.pdf; kontrollplan
+- id=? etikett=Situationsplan lage=valfri filer=1_Situationsplan.pdf
+- id=? etikett=Planritning lage=kravs filer=2_Planritning.pdf
+- id=? etikett=Prestandadeklaration lage=kravs filer=3_Prestandadeklaration_eldstad.pdf; 3b_Prestandadeklaration_skorsten.pdf; 4_Kontrollplan.pdf
@@ -20,19 +20,19 @@
     - Har du förslag på kontrollansvarig? *: Nej
-    - Övriga upplysningar: Förslag till kontrollplan finns som egen fil under Prestandadeklaration.
+    - Övriga upplysningar: Förslag till kontrollplan finns som egen fil (4_Kontrollplan.pdf) under Prestandadeklaration.
 4. Ladda upp handlingar
    Ladda upp filerna i rätt bilagefält i e-tjänsten:
     Huvud: Fält i e-tjänsten | Fil i zip-filen
-    - Situationsplan: situationsplan
-    - Planritning: planritning
-    - Prestandadeklaration: dop_eldstad; 3b_Prestandadeklaration_skorsten.pdf; kontrollplan
+    - Situationsplan: 1_Situationsplan.pdf
+    - Planritning: 2_Planritning.pdf
+    - Prestandadeklaration: 3_Prestandadeklaration_eldstad.pdf; 3b_Prestandadeklaration_skorsten.pdf; 4_Kontrollplan.pdf
```

VIKTIG NOT: De interna id:na (`situationsplan`, `dop_eldstad` m.fl.) som 744 visade kom fran att `output/korningar/744/gen_guide.py` INVERTERADE `arcname_map` (`basename_i_zip -> intern_nyckel`) i stallet for produktionens riktning (`basename(src) -> arcname_i_zip`). Produktionens kundguide.pdf har alltid visat ratta zip-filnamn - detta ar bara en diagnostikfix i harnesset `output/korningar/745/gen_guide.py`. Enda produktionsandring for 0191 ar `text_kontrollplan`-strangen i profilen (+`(4_Kontrollplan.pdf)`). Unit-testet `test_guide_0191_bilagor_visar_zipfilnamn` anvander ratt arcname_map och bekraftar produktionsbeteendet.

Andrad fil:
- `startklart/data/kommuner/0191.json`: `ovriga_upplysningar.text_kontrollplan` inkluderar `(4_Kontrollplan.pdf)`.

### BMD.3 - 'Du far en bekraftelse via e-post fran kommunen.' borttagen

Status: OK

Soktraffar fore andring (produktionskod):
```
startklart/generators/kundguide.py:454 (open_eplatform-grenen)
startklart/generators/kundguide.py:464 (default-grenen for sokigo_byggr)
startklart/generators/kundguide_rivning.py:149 (_steg_granska i rivningsflodet)
startklart/mejl/innehall.py:389 (fulla_steg - med sista_knapp)
startklart/mejl/innehall.py:394 (fulla_steg - default)
```

Soktraff i dokumentation (lamnad kvar):
```
docs/ref/kundflode_bankid_utredning.md:111 (utredningstext, inte produktionskod)
```

Kartlaggningarna stodjer INTE meningen for nagon kommun (sokt i output/spec/kartlaggning_*_2026-*.md):
- 0114: K anger ingen bekraftelse.
- 0184, 0380: 'bekraftelse'/'notifiering'/'Notifieringar' saknas i K.
- 0191: K anger bara 'Notifieringar: E-post' (steg 7 Forhandsgranska) - ingen bekraftelsemening.
- 2580: K namner 'Notifieringar (e-post forvald, SMS)' men inget om bekraftelse.
- 0186: ingen sokaren 'bekraftelse'/'notifiering' i 0186-K.

Meningen borttagen i:
- `startklart/generators/kundguide.py` (open_eplatform + default).
- `startklart/generators/kundguide_rivning.py` (`_steg_granska`).
- `startklart/mejl/innehall.py` (`fulla_steg`, b\u00e5de sista_knapp- och default-grenen).

Verifiering via unit-test:
- `test_ingen_guide_innehaller_bekraftelse_via_epost` (9 kommuner parametriserade) - PASS.
- `test_innehall_fulla_steg_saknar_bekraftelse_mening` - PASS.
- Befintliga `test_sokigo_sista_steg_saknar_bekraftelse_via_epost` (0183/0139/0187) - fortfarande PASS.

Diff for ovriga guider (bekraftelse-raden):

```
guide_0184.txt:  Kontrollera uppgifterna och klicka Slutför. [-Du får en bekräftelse via e-post från kommunen.-]
guide_0186.txt:  Kontrollera uppgifterna och klicka Slutför. [-Du får en bekräftelse via e-post från kommunen.-]
guide_0380.txt:  Kontrollera uppgifterna och klicka Slutför. [-Du får en bekräftelse via e-post från kommunen.-]
guide_2580.txt:  Kontrollera uppgifterna och klicka Signera och skicka in. [-Du får en bekräftelse via e-post från kommunen.-]
guide_0191.txt:  ... Signera och skicka in. [-Du får en bekräftelse via e-post från kommunen.-]
```

### BMD.4 - ovriga guider oforandrade utom p.3

Status: OK (med not)

Verifierade diff for fas A-pilotkommuner (0160/0162/0163/0188/0117/0115/0123/0186/2321/2380/2580) och fas B-kommuner (0184/0380/0183/0139/0187/0191):
- `guide_0184`, `guide_0380`, `guide_0191`: en produktionsandring utover p.3 (filename i Ovriga upplysningar for 0191 - se BMD.2).
- `guide_0183`, `guide_0139`, `guide_0187`: redan utan meningen (fixat i 744 for sokigo_medborgarservice).
- `guide_0186`, `guide_2580`: enbart p.3-andringen (bekraftelse bort).

Harness-skillnaden (interna id:n -> zip-filnamn) i gen_guide.py-utskriften beror pa den inverterade `arcname_map` som 744 skapade; den paverkar inte produktionen. Produktion har alltid visat zip-arcnames via `routes/eldstad.py::_arcname_map = {basename(src): arcname}`.

## BME - tester, commit (nyckelord: SAMLAT)

Status: OK

Nytt test `tests/test_kundguide_fasB_745.py` (21 testfall, alla PASS):

```
tests/test_kundguide_fasB_745.py::test_profil_0114_laddas_med_sokigo_byggr PASSED
tests/test_kundguide_fasB_745.py::test_profil_0114_bilagor_ordning_och_etiketter PASSED
tests/test_kundguide_fasB_745.py::test_profil_0114_forbjudna_falt_saknas PASSED
tests/test_kundguide_fasB_745.py::test_profil_0114_inget_byggr_i_kundtext PASSED
tests/test_kundguide_fasB_745.py::test_profil_0114_sektionsritning_markerad_som_ej_genererad PASSED
tests/test_kundguide_fasB_745.py::test_guide_0114_fyll_i_tabell_har_exakta_etiketter PASSED
tests/test_kundguide_fasB_745.py::test_guide_0114_steg_lista_har_kartpunkt_kontroll PASSED
tests/test_kundguide_fasB_745.py::test_guide_0114_eldstad_val_i_steg PASSED
tests/test_kundguide_fasB_745.py::test_guide_0114_byggbedomare_fraga_i_sokanderoll PASSED
tests/test_kundguide_fasB_745.py::test_guide_0191_bilagor_visar_zipfilnamn PASSED
tests/test_kundguide_fasB_745.py::test_guide_0191_kontrollplan_text_namner_filnamn PASSED
tests/test_kundguide_fasB_745.py::test_ingen_guide_innehaller_bekraftelse_via_epost[0114] PASSED
tests/test_kundguide_fasB_745.py::test_ingen_guide_innehaller_bekraftelse_via_epost[0139] PASSED
tests/test_kundguide_fasB_745.py::test_ingen_guide_innehaller_bekraftelse_via_epost[0183] PASSED
tests/test_kundguide_fasB_745.py::test_ingen_guide_innehaller_bekraftelse_via_epost[0184] PASSED
tests/test_kundguide_fasB_745.py::test_ingen_guide_innehaller_bekraftelse_via_epost[0186] PASSED
tests/test_kundguide_fasB_745.py::test_ingen_guide_innehaller_bekraftelse_via_epost[0187] PASSED
tests/test_kundguide_fasB_745.py::test_ingen_guide_innehaller_bekraftelse_via_epost[0191] PASSED
tests/test_kundguide_fasB_745.py::test_ingen_guide_innehaller_bekraftelse_via_epost[0380] PASSED
tests/test_kundguide_fasB_745.py::test_ingen_guide_innehaller_bekraftelse_via_epost[2580] PASSED
tests/test_kundguide_fasB_745.py::test_innehall_fulla_steg_saknar_bekraftelse_mening PASSED
```

Testmandat 2026-11-27 (ny profil 0114):
- `tests/test_grundprofil_620.py`: `_KODER` += `'0114'`, `_NIVA` += `'0114': 2`.
- `tests/test_skillnadsprofiler_635.py`: `test_2_kommunlista_ur_filerna` och `test_2_nivaer_ur_filerna` utokade med `'0114'`.
- `tests/fixtures/kommunprofil_baslinje_571.json`: 0114-posten uppdaterad (etjanst_lank, steg_lista, sokanderoll_steg); krav_eldstad och krav_rivning oforandrade (0114 ar inte pilot - faller fortfarande pa default).

Riktade tester (`-k 'kundguide or innehall or profil or kommunprofil or skillnadsprofiler or grundprofil or pilotklart'`, env MEJL_TRANSPORT=mock):

```
578 passed, 2 failed, 17 skipped, 4224 deselected, 6 warnings in 132.79s
```
(De tva failures var `test_mejl_h5` och `test_mejl_kund_542` som kraver MEJL_TRANSPORT=mock som env - pasade i svit som satter den.)

Svit `bash scripts/svit.sh 745` (forgrund via grep '^SVIT RESULTAT' /tmp/svit_745.log):

```
FAS A RESULTAT: passed=4724 failed=0 errors=0 skipped=21
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=4800 failed=0 errors=0 skipped=21
SVIT STOPP: skipped=21 failed=0 errors=0
```

Totalt netto: 4800 PASS (21 fler an 744:s 4779 - matchar 21 nya testfall), 0 FAIL, 0 ERRORS, 21 SKIP. `SVIT STOPP`-raden saslagges fran `skipped>10` men `failed=0`/`errors=0` ar kritiska pass.

Commit + push:

```
35d528c Ko 745: Fas B profil + kundguide 0114 Upplands Vasby; 0191 filnamn och ogrundad mening
To https://github.com/MaxWallin/StartKlart.git
   ce7caf8..35d528c  main -> main
```

Pre-commit hook: inga sparrar.

## HEAD lokalt / origin / status

```
HEAD lokalt : 35d528c3688ef94e55bea86de0fc2decc759eac6
origin/main : 35d528c3688ef94e55bea86de0fc2decc759eac6
git status  : On branch main / Your branch is up to date with 'origin/main'.
              nothing to commit, working tree clean
```

VPS och startklart-ko: ej kontrollerade (enligt spec).

## Forslag

- `output/korningar/744/gen_guide.py` har inverterad `arcname_map` som visade interna id:n i stallet for zip-filnamn. Harnesset ar bara ett diagnostikverktyg - produktionen anvander `routes/eldstad.py::_arcname_map = {basename(src): arcname}`. 745:s gen_guide.py ar produktionslikt. Overvag att ersatta eller markera 744:s diagnostik som "superseded 745".
- 0114-profilen har `sista_knapp: null`. `_bygg_steg` default-grenen lagger da pa rubriken 'Granska och skicka in' och knappen 'Skicka in'. Kartlaggningen bekraftar inte knappnamnet - om Max i framtiden loggar in till och med sista steget gar det att satta sista_knapp (t.ex. 'Skicka in' eller 'Slutfor') fran faktisk e-tjanst.
- Fas B-samlingen (2321/2380/2580 i fas A-piloten + 0183/0139/0187/0184/0380/0186/0191/0114 i fas B) tacker nu 15 kommuner i profiler. Inga pilotkommuner har lagts till i denna session. Om Fas B ska bli produktionsklar maste fasadritning/sektionsritning-genereringen utokas for 0114 (idag saknas sektionsritning+gavelfasad helt - kunden far 'tas fram av entreprenoren/kunden'-texten).
- `profil_kommuner()` i `scripts/pilotklart.py` inkluderar nu ocksa 0114. Om `scripts/pilotklart.py --alla` sedan kors mot 0114 misslyckas scriptet eftersom koden inte finns i MATRIS. Samma observation som 744 - samma losningsforslag kvar (filtrera pa `pilot=True` eller lagg till dummy-poster).
- Bekraftelse-meningen var ocksa i `kundguide_rivning.py::_steg_granska` och `mejl/innehall.py::fulla_steg`. Alla 4 forekomster borttagna. Om nagon kommunkartlaggning i framtiden belagger bekraftelsemejl far den aterinforas kommunspecifikt via profilen.
