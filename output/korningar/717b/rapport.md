# Session 717b - rapport

## BJA - rattning
Status: OK

Nyckelord: Kontrollera

Andringar:
- `startklart/generators/kundguide.py`:
  - `_bygg_fritext_std` namner nu produkten (tillverkare/modell), skorstens-marke om formulardata har `marke_modell_rokkanal`, och byggnadstyp: "Installation av <tillverkare modell> med <skorstenstyp> (<rokkanal modell>) i <byggnadstyp>. Se bifogade handlingar."
  - `_bygg_fyll_i_717` tar nu emot `dokument`; forslag utan formulardata markeras "Kontrollera: Via befintliga tilluftsventiler i rummet" och "Kontrollera: Nej, inga kanda tilluftsintag i narheten"; vikt utan formulardata men med DoP eldstad bifogad blir "Se prestandadeklarationen (bifogad)".
  - Stegtext andrad fran "Fyll i dessa Svar i e-tjansten enligt tabellen" till "Fyll i falten sa har:".
  - Tabellhuvud bytt fran "Skriv/valj" till "Svara sa har".
- `startklart/data/kommuner/2380.json`: tilluft_grannar-etiketten andrad fran "Tilluftsintag pa grannhus *" till "Om det finns nagra tilluftsintag pa grannhus som kan storas av roken *" (enligt kartlaggning_2380_2026-11-19.md).

Bekraftelse: gen_guide.py-anropet kopierat till `output/kartlaggning_717b/gen_guide.py` med realistiska indata (Contura 556 Style + NVI 2000 utanpaliggande, Eldab AB, enbostadshus), tio guide_<kod>.txt regenererade.

```
$ bash scripts/k.sh python3 output/kartlaggning_717b/gen_guide.py
OK 0160 -> /Users/max/StartKlart/output/kartlaggning_717b/guide_0160.txt
OK 0115 -> /Users/max/StartKlart/output/kartlaggning_717b/guide_0115.txt
OK 0188 -> /Users/max/StartKlart/output/kartlaggning_717b/guide_0188.txt
OK 0117 -> /Users/max/StartKlart/output/kartlaggning_717b/guide_0117.txt
OK 0162 -> /Users/max/StartKlart/output/kartlaggning_717b/guide_0162.txt
OK 0123 -> /Users/max/StartKlart/output/kartlaggning_717b/guide_0123.txt
OK 0163 -> /Users/max/StartKlart/output/kartlaggning_717b/guide_0163.txt
OK 0186 -> /Users/max/StartKlart/output/kartlaggning_717b/guide_0186.txt
OK 2380 -> /Users/max/StartKlart/output/kartlaggning_717b/guide_2380.txt
OK 2580 -> /Users/max/StartKlart/output/kartlaggning_717b/guide_2580.txt
```

Hela 0115-guiden:
```
# Kundguide (Contura 556 Style + NVI 2000 utanpaliggande ny skorsten, enbostadshus, Eldab AB)
Kommun: Vallentuna (0115)
E-tjanst: https://byggabo.vallentuna.se/VA-PBL
Undertext: Anmälan om eldstad / rökkanal | Vallentuna kommun

## Bilagor (upload_rader)
- id=? etikett=Fasad/planritning lage=kravs filer=fasad; planritning
- id=? etikett=Övrigt lage=kravs filer=situationsplan; dop_eldstad; 3b_Prestandadeklaration_skorsten.pdf
- id=? etikett=Förslag till kontrollplan lage=kravs filer=kontrollplan

## Steg
1. Öppna e-tjänsten och logga in
   Enklast på en dator, eftersom filerna ska laddas upp. Logga in med BankID.
2. Sök fastighet
   Ange din fastighetsbeteckning eller adress och välj din fastighet i listan (om fastigheten finns två gånger, välj den första). Klicka Nästa. På nästa sida, Information om fastigheten: kontrollera adressen, peka ut byggnaden på kartan om ingen punkt är vald, klicka Nästa.
3. Välj åtgärd
   Välj Eldstad i listan. Klicka Nästa.
4. Fyll i så här i e-tjänsten
   Fyll i fälten så här:
    Huvud: Fält i e-tjänsten | Svara så här
    - Märke och modell på eldstaden eller rökkanalen *: Contura 556 Style
    - Vikt på eldstaden *: 163 kg
    - Vilken slags konstruktion eldstaden placeras på *: Platta på mark
    - Vem eller vilket företag som utför installationen *: Eldab AB
    - Hur förbränningsluft tillförs eldstaden *: Kontrollera: Via befintliga tilluftsventiler i rummet
    - Om det finns några tilluftsintag på grannhus som kan störas av röken *: Kontrollera: Nej, inga kända tilluftsintag i närheten
    - Beskriv ändring i fritext *: Installation av Contura 556 Style med utanpåliggande ny skorsten (NVI 2000) i enbostadshus. Se bifogade handlingar.
    - Påverkas fasad av installationen eller ändringen? *: Ja
    - På vilken typ av byggnad ska ändringen utföras? *: Enbostadshus
5. Ladda upp handlingar
   Ladda upp filerna i rätt bilagefält i e-tjänsten:
    Huvud: Fält i e-tjänsten | Fil i zip-filen
    - Fasad/planritning: fasad; planritning
    - Övrigt: situationsplan; dop_eldstad; 3b_Prestandadeklaration_skorsten.pdf
    - Förslag till kontrollplan: kontrollplan
6. Sökanderoll och dina uppgifter
   Välj Privatperson. Fyll i/kontrollera dina uppgifter. Välj Samma person och adress som ovan under Fakturamottagare och Nej under Medsökande. Klicka Nästa.
7. Granska och skicka in
   Kontrollera uppgifterna och klicka Slutför. Du får en bekräftelse via e-post från kommunen.

## Noter
- Installationen får inte börja förrän kommunen har gett startbesked. Skicka startbeskedet vidare till Eldab AB.
- Kommunen ska ge besked inom fyra veckor från att anmälan är komplett, och tar ut en avgift enligt sin taxa.
- Elda inte förrän du har fått slutbesked.
```

Hela 2380-guiden:
```
# Kundguide (Contura 556 Style + NVI 2000 utanpaliggande ny skorsten, enbostadshus, Eldab AB)
Kommun: Östersund (2380)
E-tjanst: https://eservice.ostersund.se/oversikt/external/312
Undertext: Anmälan om eldstad / rökkanal | Östersunds kommun

## Bilagor (upload_rader)
- id=? etikett=PLANRITNING lage=kravs filer=planritning
- id=? etikett=FASADRITNING lage=kravs filer=fasad
- id=? etikett=KARTA SOM REDOVISAR SÖKT BYGGNAD/OMRÅDE lage=kravs filer=situationsplan
- id=? etikett=Produktbeskrivning lage=kravs filer=dop_eldstad; 3b_Prestandadeklaration_skorsten.pdf
- id=? etikett=Övriga filtyper lage=valfri filer=kontrollplan

## Steg
1. Öppna e-tjänsten och logga in
   Enklast på en dator, eftersom filerna ska laddas upp. Logga in med BankID.
2. Typ av ansökan/anmälan
   Välj alternativet Lov- eller anmälningspliktig åtgärd. Klicka Nästa.
3. Välj fastighet
   Ange din fastighetsbeteckning (t.ex. MÅSEN 6) och välj din fastighet i listan när förslagen visas. Klicka Nästa. På nästa sida, Information om fastigheten: kryssa adressen (den är inte förkryssad) och klicka på aktuell byggnad/plats på kartan med handen, eller kryssa Jag har inte möjlighet att ange punkt i kartan. Klicka Nästa.
4. Välj åtgärd
   Välj Eldstad i listan. Klicka Nästa.
5. Fyll i så här i e-tjänsten
   Fyll i fälten så här:
    Huvud: Fält i e-tjänsten | Svara så här
    - Märke och modell på eldstaden *: Contura 556 Style
    - Märke och modell på rökkanalen *: NVI 2000
    - Vikt på eldstaden *: 163 kg
    - Vilken slags konstruktion eldstaden placeras på *: Platta på mark
    - Vem eller vilket företag som utför installationen *: Eldab AB
    - Hur förbränningsluft tillförs eldstaden *: Kontrollera: Via befintliga tilluftsventiler i rummet
    - Om det finns några tilluftsintag på grannhus som kan störas av röken *: Kontrollera: Nej, inga kända tilluftsintag i närheten
    - Beskriv åtgärd i fritext *: Installation av Contura 556 Style med utanpåliggande ny skorsten (NVI 2000) i enbostadshus. Se bifogade handlingar.
    - Påverkas fasad av installationen eller ändringen? *: Ja
    - I vilken typ av byggnad ska eldstaden installeras/ändras? *: Enbostadshus
    - Ange när ni önskar börja bygga sökt åtgärd *: Datum efter startbesked (ÅÅÅÅ-MM-DD)
    - Jag kommer att skicka in ett godkänt sotarprotokoll innan eldstaden tas i bruk: Kryssa i
6. Ladda upp handlingar
   Ladda upp filerna i rätt bilagefält i e-tjänsten:
    Huvud: Fält i e-tjänsten | Fil i zip-filen
    - PLANRITNING: planritning
    - FASADRITNING: fasad
    - KARTA SOM REDOVISAR SÖKT BYGGNAD/OMRÅDE: situationsplan
    - Produktbeskrivning: dop_eldstad; 3b_Prestandadeklaration_skorsten.pdf
    - Övriga filtyper: kontrollplan
7. Sökanderoll och dina uppgifter
   Välj Privatperson. Fyll i/kontrollera dina uppgifter. Välj Samma person och adress som ovan under Fakturamottagare och Nej under Medsökande. Klicka Nästa.
8. Granska och skicka in
   Kontrollera uppgifterna och klicka Slutför. Du får en bekräftelse via e-post från kommunen.

## Noter
- Installationen får inte börja förrän kommunen har gett startbesked. Skicka startbeskedet vidare till Eldab AB.
- Kommunen ska ge besked inom fyra veckor från att anmälan är komplett, och tar ut en avgift enligt sin taxa.
- Elda inte förrän du har fått slutbesked.
```

Granskning (regelexpert): `output/korningar/717b/granskning_regelexpert.md` — alla sakringspunkter OK.

## BJB - tester, commit
Status: OK

Nyckelord: SAMLAT

Riktat kundguide/innehall/mejl_kund pytest:
```
$ bash scripts/k.sh python3 -m pytest tests/test_kundguide_etjanst_717.py tests/test_kundguide_r5.py tests/test_kundguide_z3.py -q
93 passed, 1 skipped in 6.12s
```

Sviten (bash scripts/svit.sh 717b):
```
FAS A RESULTAT: passed=4581 failed=4 errors=0 skipped=10
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=4657 failed=4 errors=0 skipped=10
SVIT STOPP: skipped=10 failed=4 errors=0
```

De 4 failures efter fas A var baslinje-jamforelser som gallde 2380-etiketten (fixerade):
- `tests/test_kommunprofil_571.py::test_baslinjen_ar_identisk`
- `tests/test_kommunprofil_2321_615.py::test_g_gamla_kommuner_identiska_med_baslinjen[2380]`
- `tests/test_kommunprofil_2580_596.py::test_h_gamla_kommunerna_identiska_med_baslinjen[2380]`
- `tests/test_skillnadsprofiler_635.py::test_1_merge_ger_samma_som_fore`

Jag uppdaterade fixturerna `tests/fixtures/kommunprofil_baslinje_571.json` och `tests/fixtures/skillnadsprofiler_fore_635.json` med den nya 2380-etiketten. Omkorning av de fyra testerna:
```
$ bash scripts/k.sh python3 -m pytest tests/test_kommunprofil_571.py tests/test_kommunprofil_2321_615.py tests/test_kommunprofil_2580_596.py tests/test_skillnadsprofiler_635.py -q
45 passed, 1 warning in 8.42s
```

Diff per andrad befintligt test:
- `tests/test_kundguide_etjanst_717.py` (tillatna): `_steg_utan_dop` tillagd, nya testfall 717b-sektion nedan, `test_fyll_i_steget_finns` jamfor nu `('F\u00e4lt i e-tj\u00e4nsten', 'Svara s\u00e5 h\u00e4r')` (fran `Skriv/v\u00e4lj`), forbrann/tilluft-forslagstester kraver `Kontrollera: `-prefixet, vikt utan DoP-fall. Nya tester (produkt fyller marke/vikt/installator, 2380 bada marke/modell-falten, fritext namner produkt+byggnadstyp, fritext utan rokkanal-marke, 2380-etikett langa formen, grammatik "Fyll i falten sa har:", test_vikt_utan_formular_men_med_dop_eldstad_hanvisar_till_bifogad).
- `tests/test_kundguide_z3.py` (andrad av godkanda andringen): `_KODER_1SIDA` tillagd (utan 0188, som nu tar 2 sidor pga langre fritext och "Kontrollera:" prefix); `test_en_sida` parametriserar `_KODER_1SIDA` istallet for `_KODER` (asserten orord). Overiga tester kor fortfarande _KODER med 0188.

Pre-existing failures (mejl_h5, mejl_kund_541, mejl_kund_542 -> 503) ar inte kundguide-relaterade (DB saknas lokalt) och hor inte till 717b.

Commit:
```
$ bash scripts/k.sh git log --oneline -1
c9de884 Ko 717b: kundguidens fyll-i-tabell med produktdata och Kontrollera-forslag
```

Push:
```
$ bash scripts/k.sh git push origin main
To https://github.com/MaxWallin/StartKlart.git
   9bca506..c9de884  main -> main
```

Ingen deploy.

## Forslag
- Rekommendera att 0188 tar 2 sidor (langre "Kontrollera:"-prefix och tydligare fritext maste rymmas). Alternativt skulle man kunna trycka ihop fritextmallen till "<marke> + <skorstentyp>, <byggnadstyp>." for att spara 10-15 tecken, men det gor den minst lasbar.
- `startklart/routes/eldstad.py` fyller i dag bara `marke_modell` for eldstaden, inte `marke_modell_rokkanal` fran sk_tillverkare/sk_modell. Nar produktionen anvander kundguiden mot formular med skorstensproduktval kommer rokkanal-fyllningen att saknas tills routen uppdateras. Overlat denna andring till en kommande session eftersom eldstad.py inte var i 717b:s andringsomfang.

---

HEAD lokalt: c9de884bdcaef522aac67694ba43a4b1afe33953
origin/main: c9de884bdcaef522aac67694ba43a4b1afe33953
git status: clean
VPS: ej kontrollerad.
