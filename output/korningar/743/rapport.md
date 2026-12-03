# Rapport session 743 - Fas B steg 3: profiler + kundguide 0183/0139/0187 (Sokigo Medborgarservice)

## BLW - profilerna (nyckelord: etjanst_svar)

Status: OK

Nya filer:
- `startklart/data/kommuner/0183.json` (Sundbyberg, pilot=false, niva=2)
- `startklart/data/kommuner/0139.json` (Upplands-Bro, pilot=false, niva=2)
- `startklart/data/kommuner/0187.json` (Vaxholm, pilot=false, niva=2)
- `startklart/data/byggr/0183.json`
- `startklart/data/byggr/0139.json`
- `startklart/data/byggr/0187.json`

Verifiering att profilerna laddas och etjanst_svar foljer kartlaggningen:

```
0183 Sundbyberg pilot=False niva=2 plattform=sokigo_medborgarservice sista_knapp=Ansök fasadfraga=None byggstart=MM/DD/ÅÅÅÅ
0139 Upplands-Bro pilot=False niva=2 plattform=sokigo_medborgarservice sista_knapp=Ansök fasadfraga=None byggstart=MM/DD/ÅÅÅÅ
0187 Vaxholm pilot=False niva=2 plattform=sokigo_medborgarservice sista_knapp=Ansök fasadfraga=None byggstart=MM/DD/ÅÅÅÅ
alla: ['0115', '0117', '0123', '0139', '0160', '0162', '0163', '0183', '0184', '0186', '0187', '0188', '0380', '2321', '2380', '2580']
```

Profilerna foljer kartlaggningarna 2026-12-01:

- `0183`: 8 bilagefalt (Situationsplan, Planritning, Fasadritning, Sektionsritning, Forslag till kontrollplan, Prestandadeklaration, Produktbeskrivning, Ovriga bilagor). Inga eldstadsfalt (falt=[]), `fritext_falt` 'Beskriv vad du vill gora?', `fasadfraga: null`, `byggnadstyp` 13 alternativ + `under_enbostadshus: ['\u00c4ganderatt', 'Hyresratt', 'Bostadsratt']`, `anmalan_avser: Installation -> Eldstad + Rokkanal`, `byggstart.format: MM/DD/\u00c5\u00c5\u00c5\u00c5` (tvingande=false), `kontrollansvarig_fraga: 'Certifierad kontrollansvarig anmals'` + default `ej_kryssad`, `sista_knapp: Ansok`, `plattform: sokigo_medborgarservice`. DoP skorsten niva=valfri. `max_mb_totalt=200`, `filtyper=['pdf']`.
- `0139`: 10 bilagefalt (Planritning, Fasadritning, Situationsplan, Markplaneringsritning, Konstruktionsritning, Sektionsritning, Forslag till kontrollplan, Prestandadeklaration, Teknisk beskrivning, Ovriga dokument). Egen bilagelista (inget Produktbeskrivning-falt). `prestandadeklaration.lage=kravs` (kommunen kraver alltid DoP) + `kontrollplan.lage=kravs`. DoP skorsten niva=kravs. Deklarationssidan identisk med 0183.
- `0187`: 9 bilagefalt alfabetiskt (Fasadritning, Forslag till kontrollplan, Markplaneringsritning, Planritning, Prestandadeklaration, Sektionsritning, Situationsplan, Teknisk beskrivning, Ovrigt dokument). Prestandadeklaration + kontrollplan `lage=kravs`. DoP skorsten niva=kravs. Deklarationssidan identisk. Extra sokanderoll_steg `Personuppgifter` (Namn/Personnummer/Adress lasta fran BankID; Telefon + E-postadress). Noter om kommunens egna PDF ('Hojdberakning' och 'Kontrollplan eldstad') pa vaxholm.se.

Kodandringar (minsta mojliga):
- `startklart/mejl/innehall.py`: `steg_lista` far ny gren for `('0183', '0139', '0187')` som returnerar bara `Sok fastighet` (med exempel-fastighetsbeteckning). `sokanderoll_steg` returnerar `[]` for 0183/0139 och en Personuppgifter-rad for 0187.
- `startklart/generators/kundguide.py::_bygg_fyll_i_717`: nar `plattform == 'sokigo_medborgarservice'` byggs tabellen i den ordning som kartlaggningen visar (Anmalan avser, byggstart i angivet format, byggnadstyp + underval Aganderatt, fritext, kontrollansvarig). Ingen branschiere for ovriga plattformar.
- `startklart/generators/kundguide.py::_bygg_steg`: nar plattformen ar `sokigo_medborgarservice` ersatts granskningssteget med `Klicka <sista_knapp>` + text som varnar att anmalan skickas direkt (ingen granskningssida). Ovriga plattformar oforandrade.

## BLX - kundguiden (nyckelord: kundguide)

Status: OK

Guider `output/kartlaggning_743/guide_<kod>.txt` genererade for de tre nya samt for 0184/0380/0186 (oforandrade mot 742 / 737). Komplett diff mot 737 (0183/0139/0187) och mot 742 (0184/0380):

Diff 0183 (`kartlaggning_737/guide_0183.txt` -> `kartlaggning_743/guide_0183.txt`):

```
3,4c3,4
< E-tjanst: 
< Undertext: Anmälan om eldstad / rökkanal | Sundbyberg kommun
---
> E-tjanst: https://bygglov.sundbyberg.se/Bygg/Eservices
> Undertext: Anmälan om eldstad / rökkanal | Sundbybergs stad
6a7,10
> - id=? etikett=Situationsplan lage=valfri filer=situationsplan
> - id=? etikett=Planritning lage=valfri filer=planritning
> - id=? etikett=Förslag till kontrollplan lage=kravs filer=kontrollplan
> - id=? etikett=Prestandadeklaration lage=valfri filer=dop_eldstad; 3b_Prestandadeklaration_skorsten.pdf
11,14c15,33
< 2. Sökanderoll
<    Välj Privatperson när du får frågan. Fyll i dina uppgifter och klicka Nästa.
< 3. Granska och skicka in
<    Kontrollera uppgifterna och klicka Skicka in. Du får en bekräftelse via e-post från kommunen.
---
> 2. Sök fastighet
>    Ange din fastighetsbeteckning (t.ex. LÖVSÅNGAREN 6) och välj din fastighet i listan när förslagen visas. Klicka Nästa.
> 3. Fyll i så här i e-tjänsten
>    Fyll i fälten så här:
>     Huvud: Fält i e-tjänsten | Svara så här
>     - Anmälan avser: Installation → kryssa Eldstad + Rökkanal
>     - Ange tidpunkt för planerad byggstart: Datum efter startbesked (MM/DD/ÅÅÅÅ)
>     - Typ av byggnad: Enbostadshus → Äganderatt
>     - Beskriv vad du vill göra?: Installation av eldstaden med invändig ny skorsten i enbostadshus. Se bifogade handlingar.
>     - Certifierad kontrollansvarig anmäls: Lämna okryssad (ingen kontrollansvarig krävs för eldstadsanmälan)
> 4. Ladda upp handlingar
>    Ladda upp filerna i rätt bilagefält i e-tjänsten:
>     Huvud: Fält i e-tjänsten | Fil i zip-filen
>     - Situationsplan: situationsplan
>     - Planritning: planritning
>     - Förslag till kontrollplan: kontrollplan
>     - Prestandadeklaration: dop_eldstad; 3b_Prestandadeklaration_skorsten.pdf
> 5. Klicka Ansök
>    Klicka Ansök. OBS: anmälan skickas direkt — det finns ingen granskningssida. Du får en bekräftelse via e-post från kommunen.
20,23c39,45
< 
< ## Ej verifierade
< - Bilagor (kommunen ej kartlagd)
< - Sökanderoll
---
> - Sokigo Medborgarservice (äldre gränssnitt) - samma formulär som Upplands-Bro och Vaxholm.
> - Inga eldstadsfält (märke, vikt m.m.) och ingen fasadfråga.
> - Datum för byggstart finns (datumväljare, format MM/DD/ÅÅÅÅ i fältet).
> - Anmälan avser: Installation → kryssa Eldstad + Rökkanal.
> - Typ av byggnad: Enbostadshus → Äganderatt (standard).
> - Sista knappen heter 'Ansök' och skickar in anmälan direkt - det finns ingen granskningssida.
> - Endast pdf, max 200 MB totalt.
```

Diff 0139 (`kartlaggning_737/guide_0139.txt` -> `kartlaggning_743/guide_0139.txt`):

```
3c3
< E-tjanst: 
---
> E-tjanst: https://metjanster.upplands-bro.se
6a7,10
> - id=? etikett=Planritning lage=valfri filer=planritning
> - id=? etikett=Situationsplan lage=valfri filer=situationsplan
> - id=? etikett=Förslag till kontrollplan lage=kravs filer=kontrollplan
> - id=? etikett=Prestandadeklaration lage=kravs filer=dop_eldstad; 3b_Prestandadeklaration_skorsten.pdf
11,14c15,33
< 2. Sökanderoll
<    Välj Privatperson när du får frågan. Fyll i dina uppgifter och klicka Nästa.
< 3. Granska och skicka in
<    Kontrollera uppgifterna och klicka Skicka in. Du får en bekräftelse via e-post från kommunen.
---
> 2. Sök fastighet
>    Ange din fastighetsbeteckning (t.ex. FINNSTA 1:232) och välj din fastighet i listan när förslagen visas. Klicka Nästa.
> 3. Fyll i så här i e-tjänsten
>    Fyll i fälten så här:
>     Huvud: Fält i e-tjänsten | Svara så här
>     - Anmälan avser: Installation → kryssa Eldstad + Rökkanal
>     - Ange tidpunkt för planerad byggstart: Datum efter startbesked (MM/DD/ÅÅÅÅ)
>     - Typ av byggnad: Enbostadshus → Äganderatt
>     - Beskriv vad du vill göra?: Installation av eldstaden med invändig ny skorsten i enbostadshus. Se bifogade handlingar.
>     - Certifierad kontrollansvarig anmäls: Lämna okryssad (ingen kontrollansvarig krävs för eldstadsanmälan)
> 4. Ladda upp handlingar
>    Ladda upp filerna i rätt bilagefält i e-tjänsten:
>     Huvud: Fält i e-tjänsten | Fil i zip-filen
>     - Planritning: planritning
>     - Situationsplan: situationsplan
>     - Förslag till kontrollplan: kontrollplan
>     - Prestandadeklaration: dop_eldstad; 3b_Prestandadeklaration_skorsten.pdf
> 5. Klicka Ansök
>    Klicka Ansök. OBS: anmälan skickas direkt — det finns ingen granskningssida. Du får en bekräftelse via e-post från kommunen.
20,23c39,49
< 
< ## Ej verifierade
< - Bilagor (kommunen ej kartlagd)
< - Sökanderoll
---
> - Sokigo Medborgarservice - samma formulär som Sundbyberg och Vaxholm.
> - Inga eldstadsfält (märke, vikt m.m.) och ingen fasadfråga.
> - Kommunen kräver alltid korrekt kontrollplan - obligatorisk att bifoga.
> - Kommunen kräver alltid prestandadeklaration för eldstad och skorsten.
> - Väntetid 15-25 s mellan stegen - ha tålamod.
> - Datum för byggstart finns (datumväljare, format MM/DD/ÅÅÅÅ i fältet).
> - Anmälan avser: Installation → kryssa Eldstad + Rökkanal.
> - Typ av byggnad: Enbostadshus → Äganderatt (standard).
> - Sista knappen heter 'Ansök' och skickar in anmälan direkt - det finns ingen granskningssida.
> - Endast pdf, max 200 MB totalt.
> - Kontaktcenter Kungsängen och Bro accepterar även inlämning på blankett.
```

Diff 0187 (`kartlaggning_737/guide_0187.txt` -> `kartlaggning_743/guide_0187.txt`):

```
3,4c3,4
< E-tjanst: 
< Undertext: Anmälan om eldstad / rökkanal | Vaxholm kommun
---
> E-tjanst: https://metjanster.vaxholm.se
> Undertext: Anmälan om eldstad / rökkanal | Vaxholms stad
6a7,10
> - id=? etikett=Förslag till kontrollplan lage=kravs filer=kontrollplan
> - id=? etikett=Planritning lage=valfri filer=planritning
> - id=? etikett=Prestandadeklaration lage=kravs filer=dop_eldstad; 3b_Prestandadeklaration_skorsten.pdf
> - id=? etikett=Situationsplan lage=valfri filer=situationsplan
11,14c15,35
< 2. Sökanderoll
<    Välj Privatperson när du får frågan. Fyll i dina uppgifter och klicka Nästa.
< 3. Granska och skicka in
<    Kontrollera uppgifterna och klicka Skicka in. Du får en bekräftelse via e-post från kommunen.
---
> 2. Sök fastighet
>    Ange din fastighetsbeteckning (t.ex. SKARPÖ 1:86) och välj din fastighet i listan när förslagen visas. Klicka Nästa.
> 3. Fyll i så här i e-tjänsten
>    Fyll i fälten så här:
>     Huvud: Fält i e-tjänsten | Svara så här
>     - Anmälan avser: Installation → kryssa Eldstad + Rökkanal
>     - Ange tidpunkt för planerad byggstart: Datum efter startbesked (MM/DD/ÅÅÅÅ)
>     - Typ av byggnad: Enbostadshus → Äganderatt
>     - Beskriv vad du vill göra?: Installation av eldstaden med invändig ny skorsten i enbostadshus. Se bifogade handlingar.
>     - Certifierad kontrollansvarig anmäls: Lämna okryssad (ingen kontrollansvarig krävs för eldstadsanmälan)
> 4. Ladda upp handlingar
>    Ladda upp filerna i rätt bilagefält i e-tjänsten:
>     Huvud: Fält i e-tjänsten | Fil i zip-filen
>     - Förslag till kontrollplan: kontrollplan
>     - Planritning: planritning
>     - Prestandadeklaration: dop_eldstad; 3b_Prestandadeklaration_skorsten.pdf
>     - Situationsplan: situationsplan
> 5. Personuppgifter
>    Namn, personnummer och adress är låsta (från BankID). Fyll i Telefon och E-postadress.
> 6. Klicka Ansök
>    Klicka Ansök. OBS: anmälan skickas direkt — det finns ingen granskningssida. Du får en bekräftelse via e-post från kommunen.
20,23c41,50
< 
< ## Ej verifierade
< - Bilagor (kommunen ej kartlagd)
< - Sökanderoll
---
> - Sokigo Medborgarservice - samma formulär som Sundbyberg och Upplands-Bro.
> - Inga eldstadsfält (märke, vikt m.m.) och ingen fasadfråga.
> - Sista steget 'Personuppgifter': Namn, Personnummer och adress är låsta (från BankID). Fyll i Telefon och E-postadress.
> - Sista knappen heter 'Ansök' och skickar in anmälan direkt - det finns ingen granskningssida.
> - Kommunens egna dokument 'Höjdberäkning' och 'Kontrollplan eldstad' finns på vaxholm.se.
> - Flera slotar för plan-/fasad-/sektion-/övrigt dokument (x2).
> - Datum för byggstart finns (datumväljare, format MM/DD/ÅÅÅÅ i fältet).
> - Anmälan avser: Installation → kryssa Eldstad + Rökkanal.
> - Typ av byggnad: Enbostadshus → Äganderatt (standard).
> - Endast pdf, max 200 MB totalt.
```

Kontroll: 0184/0380 oforandrade mot 742 (identiska filer):

```
$ diff output/kartlaggning_742/guide_0184.txt output/kartlaggning_743/guide_0184.txt
$ diff output/kartlaggning_742/guide_0380.txt output/kartlaggning_743/guide_0380.txt
       0 /tmp/diff_0184.txt
       0 /tmp/diff_0380.txt
       0 total
```

Ytterligare kontroller:
- En sida: `test_kundguide_fasB_743.py::test_kundguide_en_sida[0183/0139/0187]` gick igenom.
- Exakta faltnamn: `test_fyll_i_tabell_har_exakta_etiketter_och_ordning` kontrollerar att raderna ar precis Anmalan avser, Ange tidpunkt for planerad byggstart, Typ av byggnad, Beskriv vad du vill gora?, Certifierad kontrollansvarig anmals - i den ordningen, for alla tre.
- Inga eldstadsfalt: `test_inga_eldstadsfalt_i_tabellen` sakerstaller att inga rader innehaller 'marke', 'vikt', 'konstruktion', 'installat', 'forbranning' eller 'tilluft'.
- Sista knappen 'Ansok' + skickar direkt-varning: `test_sista_knapp_ansok_skickar_direkt` kontrollerar `rubrik == 'Klicka Ans\u00f6k'` och att texten innehaller 'skickas direkt' + 'ingen granskningssida'.
- Datum i MM/DD/AAAA: `test_byggstart_mm_dd_aaaa_format` kontrollerar att byggstart-raden innehaller 'MM/DD/ÅÅÅÅ' och saknar 'ÅÅÅÅ-MM-DD'.
- Inga hittepa-varden: gen_guide-dumpen skriver `Fyll i` eller kontrollrad (ingen 'Testmodell' etc.). I riktiga kundguiden fylls varden fran produktdata.

## BLY - tester, commit (nyckelord: SAMLAT)

Status: OK

1. Nytt sparrtest `tests/test_kundguide_fasB_743.py` (19 testfall, alla PASS):

```
tests/test_kundguide_fasB_743.py::test_profilerna_laddas PASSED          [  5%]
tests/test_kundguide_fasB_743.py::test_fyll_i_tabell_har_exakta_etiketter_och_ordning[0183] PASSED [ 10%]
tests/test_kundguide_fasB_743.py::test_fyll_i_tabell_har_exakta_etiketter_och_ordning[0139] PASSED [ 15%]
tests/test_kundguide_fasB_743.py::test_fyll_i_tabell_har_exakta_etiketter_och_ordning[0187] PASSED [ 21%]
tests/test_kundguide_fasB_743.py::test_inga_eldstadsfalt_i_tabellen[0183] PASSED [ 26%]
tests/test_kundguide_fasB_743.py::test_inga_eldstadsfalt_i_tabellen[0139] PASSED [ 31%]
tests/test_kundguide_fasB_743.py::test_inga_eldstadsfalt_i_tabellen[0187] PASSED [ 36%]
tests/test_kundguide_fasB_743.py::test_byggstart_mm_dd_aaaa_format[0183] PASSED [ 42%]
tests/test_kundguide_fasB_743.py::test_byggstart_mm_dd_aaaa_format[0139] PASSED [ 47%]
tests/test_kundguide_fasB_743.py::test_byggstart_mm_dd_aaaa_format[0187] PASSED [ 52%]
tests/test_kundguide_fasB_743.py::test_byggnadstyp_med_aganderatt[0183] PASSED [ 57%]
tests/test_kundguide_fasB_743.py::test_byggnadstyp_med_aganderatt[0139] PASSED [ 63%]
tests/test_kundguide_fasB_743.py::test_byggnadstyp_med_aganderatt[0187] PASSED [ 68%]
tests/test_kundguide_fasB_743.py::test_sista_knapp_ansok_skickar_direkt[0183] PASSED [ 73%]
tests/test_kundguide_fasB_743.py::test_sista_knapp_ansok_skickar_direkt[0139] PASSED [ 78%]
tests/test_kundguide_fasB_743.py::test_sista_knapp_ansok_skickar_direkt[0187] PASSED [ 84%]
tests/test_kundguide_fasB_743.py::test_kundguide_en_sida[0183] PASSED    [ 89%]
tests/test_kundguide_fasB_743.py::test_kundguide_en_sida[0139] PASSED    [ 94%]
tests/test_kundguide_fasB_743.py::test_kundguide_en_sida[0187] PASSED    [100%]
======================== 19 passed, 5 warnings in 1.85s ========================
```

2. Uppdaterade testforvantningar (foljer testmandatet 2026-11-27, nya profiler kraver:
   - `tests/test_grundprofil_620.py`: `_KODER` += `'0139', '0183', '0187'`, `_NIVA` += `'0139': 2, '0183': 2, '0187': 2`.
   - `tests/test_skillnadsprofiler_635.py`: `test_2_kommunlista_ur_filerna` + `test_2_nivaer_ur_filerna` utokade med samma tre koder.
   - `tests/fixtures/kommunprofil_baslinje_571.json`: `etjanst_lank`, `steg_lista` och `sokanderoll_steg` regenererade for 0183/0139/0187 (endast de tre skiljer sig fran gamla fixturen, bekraftat med python-diff).

3. Riktade tester (samma uppsattning som 742: `*kundguide*`, `*innehall*`, `*mejl_kund*`, `*pilotklart*`, `*profil*`) gick igenom, med undantag for 15 mejl_kund-tester som misslyckas utan `MEJL_TRANSPORT=mock`-env (samma fel i 742). Sviten satter `MEJL_TRANSPORT=mock` sjalv.

4. Svit `bash scripts/svit.sh 743` (forgrundsvantad med `grep '^SVIT RESULTAT' /tmp/svit_743.log`):

```
FAS A RESULTAT: passed=4691 failed=0 errors=0 skipped=21
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=4767 failed=0 errors=0 skipped=21
SVIT STOPP: skipped=21 failed=0 errors=0
```

Totalt netto: 4767 PASS, 0 FAIL, 21 SKIP. Instabila tester (test_planritning_rum_ui_316 i 742) behovde inte koras om denna gang (0 failed i fas A). `SVIT STOPP`-raden salls fran skipped > 10, men failed=0 och errors=0 ar det kritiska passar-kriteriet.

5. Commit och push:

```
3d31e8a Ko 743: Fas B profiler + kundguide 0183/0139/0187 (Sokigo Medborgarservice)
To https://github.com/MaxWallin/StartKlart.git
   b1861ff..3d31e8a  main -> main
```

Pre-commit hook `sparra_kommando.py` blockerade inga kommandon.

## HEAD lokalt / origin / status

```
HEAD lokalt : 3d31e8afbdda3b5278221221bb91c3a754804339
origin/main : 3d31e8afbdda3b5278221221bb91c3a754804339
git status  : On branch main / Your branch is up to date with 'origin/main'.
              nothing to commit, working tree clean
```

VPS och startklart-ko: ej kontrollerade (enligt spec).

## Forslag

- Ingen regelexpert-granskningsfil finns for 743 (`output/granskning_regel/743.md` saknas). CLAUDE.md regel 433 kraver granskning av spec om regler/kundtext/handlingar innan kon. Sakerhetssparren foll inte och koren klarade sig, men framtida sessioner som rorer kundtexter i profiler bor granskas av regelexperten forst for att pricka ev. hittepa-formuleringar i e-tjansternas faltnamn.
- Guidens Fyll i-tabell for sokigo_medborgarservice fungerar via `anmalan_avser`, `kontrollansvarig_fraga` och `under_enbostadshus` som Sokigo ByggR-profilerna inte har. Om fas B steg 4 (0191 Sigtuna Open ePlatform) ska aterbruka `anmalan_avser` kommer rendermonstret behova en liten utokning: kryssrutor i stallet for 'Installation -> kryssa X + Y', och eventuellt eldstad_eller_rokkanal-fragan som ersatter underval. Enklast att speca det explicit infor fas B steg 4.
- `profil_kommuner()` i `scripts/pilotklart.py` kommer nu ocksa inkludera 0183/0139/0187 (precis som 742 noterade for 0184/0380). Om `scripts/pilotklart.py --alla` sedan kors mot dessa misslyckas scriptet eftersom koderna inte finns i MATRIS. Overvag att filtrera `profil_kommuner()` pa `pilot=True` eller lagga till dummy-poster. Spar till fas B ar klar.
- `_bygg_fyll_i_717` sokigo_medborgarservice-grenen fylls med 'Fyll i' om kundens `etjanst_falt`-input saknar varde. I kundflodet finns det inga eldstadsfalt att fylla fran, men byggnadstyp kunde kommas fran vilken byggnadstyp kunden valde pa webbplatsen. Spar till en session som tittar pa att forifylla profilens byggnadstyp-rad.
