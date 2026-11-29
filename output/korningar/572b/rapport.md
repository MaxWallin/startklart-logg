# Rapport 572b — Efter 572

## AOL — PILOTKOMMUNER (sparrade testrader)

Nyckelord: PILOTKOMMUNER

Andrade exakt de rader specen tillater:

- tests/test_kommunprofil_571.py rad 53: profilset = 8 koder
- tests/test_kommunprofil_571.py rad 76: PILOTKOMMUNER = 8 (profilordning)
- tests/test_kommunprofil_571.py rad 77-80: PILOTKOMMUNER_TEXT ny
- tests/test_rivning_pilot_223.py rad 24: sorted(PILOTKOMMUNER) = 8
- tests/test_etjanst.py rad 253-255: ny pilottext

Varden som koden ger (verifierat via python3 -c mot startklart.config):

```
['0115', '0117', '0160', '0162', '0188', '0123', '0163', '0186']
StartKlart finns i piloten bara för Danderyd, Järfälla, Lidingö, Norrtälje, Sollentuna, Täby, Vallentuna och Österåker.
```

Kor de tre filerna:

```
python3 -m pytest tests/test_kommunprofil_571.py tests/test_rivning_pilot_223.py tests/test_etjanst.py -q
...
21 passed, 1 warning in 3.19s
```

Status: OK

## AOM — EREMITEN (riktiga ritningar)

Nyckelord: EREMITEN

Lokal server startad med MEJL_TRANSPORT=mock KUNDFLODE=1 (PILOTSPARR=0 satt av server.sh).
Verifiering av uvicorn-processens miljo:

```
ps -E -o pid,command -p $(cat logs/server.pid)
PID COMMAND
34808 ... python -m uvicorn startklart.server:app --host 127.0.0.1 --port 8000 ...
     PILOTSPARR=0 MEJL_TRANSPORT=mock KUNDFLODE=1 ...
```

Kor `output/korningar/572b/kor.py` som POSTar /api/generate/eldstad direkt (ingen pilotklart._kalla_api).
Standardvarden som Lahall-fallet: eldstad=braskamin, invandig rokkanal, NVI 3000, takform=sadeltak, vagghojd 2,7 m, taklutning 27 grader, nockhojd 4,92 m, skorsten_bredd 0,25 m.

### 0163 Sollentuna EREMITEN 20

Placement (byggnad bostadshus) x=8,25 y=10,03.

```
status=200 tid=2.4s
zip_url: eldstad_sollentuna_eremiten_20_b8d3d4d3/sollentuna_eremiten_20_eldstad.zip
zip-filer: ['kundguide.pdf', '1_Planritning.pdf', '2_Fasadritning.pdf',
            '3_Kontrollplan.pdf', '4_Prestandadeklaration_eldstad.pdf',
            '5_Situationsplan.pdf', '6_Prestandadeklaration_skorsten.pdf']
```

Profilens bilagerubriker i ordning:
Planritning / Fasadritning / Kontrollplan / Prestandadeklaration / Ovriga filtyper (situationsplan+konstruktion).

Zipens 1-4 matchar profilen. 5_Situationsplan och 6_Prestandadeklaration_skorsten hamnar under Ovriga filtyper enligt profilens dokumentlista.

Ritningsbeskrivning (Read av PNG):

- 2_Fasadritning_sida1 (blad 1/2): FASAD MOT NORDVAST, langsida 18,2 m, skorsten 0,25 m, rokkanal invandig schematisk streckad linje, eldstad i golvniva, Not 1 om NVI 3000 fall 3. Nyckelplan nere till hoger med N-pil, L-formad byggnadsyta, NV-pil. Namnrutan: Fastighet Eremiten 20, Kommun Sollentuna kommun, Ritningsnummer F-01, Blad 1/2. Fastighetsnamnet, kommunen, vaderstreck och byggnadsform korrekta.
- 2_Fasadritning_sida2 (blad 2/2): FASAD MOT NORDOST (gavel med sadeltak, 10,6 m), skorsten med A-matt 1,19 m. Nyckelplan med NO-pil och N-pil. Namnrutan: Eremiten 20 / Sollentuna kommun. Byggnaden ritad, inte tom ram.
- 1_Planritning: "Planritning - Eldstad (skala 1:100) Sollentuna Eremiten 20", L-formad byggnadsytteryta med eldstadssymbol (orange flamma) i mitten, grona pilar visar matten 3,6 m och 2,2 m. N-pil uppe till hoger. Namnrutan: Eremiten 20 / Sollentuna kommun.
- 5_Situationsplan: Titel "Situationsplan - Eldstad/Rokkanal - Sollentuna Eremiten 20". Fastighetsgrans (rod), byggnad med eldstad (orange med ELDSTAD-etikett), grannbyggnader (gra). Fastigheten omsluter byggnaden korrekt.

### 0123 Jarfalla VIKSJO 5:43

Placement x=7,80 y=8,07.

```
status=200 tid=2.5s
zip_url: eldstad_jarfalla_viksjo_5_43_9c4ef168/jarfalla_viksjo_5_43_eldstad.zip
zip-filer: ['kundguide.pdf', '1_Situationsplan.pdf', '2_Planritning.pdf',
            '3_Fasadritning.pdf', '4_Kontrollplan.pdf',
            '5_Prestandadeklaration_eldstad.pdf', '6_Prestandadeklaration_skorsten.pdf']
```

Profilens bilagerubriker i ordning:
Situationsplan / Planritning / Fasadritning / Forslag till kontrollplan / Ovriga filtyper.

Zipens 1-4 matchar profilen. 5-6 hamnar under Ovriga filtyper.

Ritningsbeskrivning:

- 3_Fasadritning_sida1 (blad 1/2): FASAD MOT SYDOST, langsida 12,4 m (oklar siffra, mork text). Not 1 om NVI 3000 fall 3. Namnrutan: Viksjo 5:43 / Jarfalla kommun / Langsida mot sydost, nyckelplan, F-01 Blad 1/2. Byggnad ritad med tak och skorsten.
- 3_Fasadritning_sida2 (blad 2/2): FASAD MOT SYDVAST (gavel). Nyckelplan med SV-pil. Namnrutan: Viksjo 5:43 / Jarfalla kommun. Byggnad ritad.
- 2_Planritning: Titel "Planritning - Eldstad (skala 1:100) Jarfalla Viksjo 5:43". Byggnad (gra lite kvadrat) centrerad med eldstad (orange flamma), grona matttpilar at bada hall "4,7 m" (symmetrisk placering i kvadratisk byggnad). Fastighetsgrans ritad som roterad kvadrat runt. N-pil uppe till hoger. Namnrutan: Viksjo 5:43 / Jarfalla kommun. Fastighet och kommun korrekta. Avvikelse: byggnaden visas inte sa stor jamfort med fastigheten eftersom fastigheten ar stor och skalas till sidan A3 - byggnaden blir visuellt liten. Ingen felaktighet i data, men visuellt otydligt.
- 1_Situationsplan: Titel "Situationsplan - Eldstad/Rokkanal - Jarfalla Viksjo 5:43". Fastighetsgrans rod, byggnad orange med ELDSTAD-etikett, grannbyggnader gra. Fastigheten omsluter byggnaden.

### 0186 Lidingo JARVEN 3

Placement x=8,73 y=12,37.

```
status=200 tid=2.3s
zip_url: eldstad_lidingo_jarven_3_3b4fe936/lidingo_jarven_3_eldstad.zip
zip-filer: ['kundguide.pdf', '1_Situationsplan.pdf', '2_Planritning.png',
            '3_Fasadritning.pdf', '4_Kontrollplan.pdf',
            '5_Prestandadeklaration_eldstad.pdf', '6_Prestandadeklaration_skorsten.pdf']
```

Avvikelse: 2_Planritning levereras som PNG (inte PDF) i detta fall.

Profilens bilagerubriker i ordning:
Situationsplan / Planritning / Fasadritning / Forslag till kontrollplan / Produktinformation / Ovriga bilagor / Prestandadeklaration.

Zipens 1-4 matchar profilens 1-4. 5_Prestandadeklaration_eldstad motsvarar profilens Prestandadeklaration (position 7) och 6_Prestandadeklaration_skorsten gar via Ovriga bilagor. Profilens Produktinformation-rubrik har ingen motsvarande fil i zipen (okand om det ar fel - inget verifiering i denna session).

Ritningsbeskrivning:

- 3_Fasadritning_sida1 (blad 1/2): FASAD MOT OSTER, langsida 24,5 m (lang byggnad). Skorsten 0,25 m. Not 1 om NVI 3000 fall 3, taklutning 14,7°. Nyckelplan med O-pil och N-pil, I-formad byggnad. Namnrutan: Jarven 3 / Lidingo kommun / Langsida mot oster, nyckelplan.
- 3_Fasadritning_sida2 (blad 2/2): FASAD MOT SODER (gavel, 16,9 m). Nyckelplan med S-pil. Namnrutan: Jarven 3 / Lidingo kommun.
- 2_Planritning (PNG): Titel "Planritning - Eldstad (skala 1:100) Lidingo Jarven 3". Byggnadsyttergrans visas, eldstad (orange) i mitten med gron pil, matt 19 m. N-pil. Byggnaden ritad, byggnadens form syns med ratt proportion.
- 1_Situationsplan: Titel "Situationsplan - Eldstad/Rokkanal - Lidingo Jarven 3". Fastighetsgrans rod, byggnad orange med ELDSTAD-etikett, grannbyggnader. Fastigheten omsluter byggnaden.

Alla bilder genererade till `output/korningar/572b/bilder/`.

Status: OK

## AON — SAMLAT (tester och avslut)

Nyckelord: SAMLAT

Kor testerna i specen (hela sviten kors INTE):

```
python3 -m pytest tests/test_kommunprofil_571.py tests/test_kommunprofil_572.py \
                   tests/test_rivning_pilot_223.py tests/test_etjanst.py \
                   tests/test_pilotkommuner_180.py tests/test_kommunnamn_241.py \
                   tests/test_kommunkrav.py -q
...
100 passed, 2 skipped, 1 warning in 8.39s
```

Commit och push pa main:

```
[main 62ad37a] Tester: pilotlistor 8 kommuner (572b)
 3 files changed, 5 insertions(+), 5 deletions(-)
To https://github.com/MaxWallin/StartKlart.git
   07aa286..62ad37a  main -> main
```

Status: OK

## Forslag

- 0186 2_Planritning levereras som PNG istallet for PDF - undersok varfor; det kan bryta kommunens krav pa PDF-bilagor i e-tjansten.
- 0186 profil har bilagerubriken "Produktinformation" men zip:en har inget sant fallet - kontrollera om produktinformation ska fyllas automatiskt eller tas bort ur profilen.
- 0123/0186 planritningar skalas sa att fastighet dominerar och byggnad blir visuellt liten - fundera pa om planritningen ska zooma in pa byggnadens bbox istallet for att visa hela fastigheten.
- 0123 Fasadritning blad 1: maattexten langst upp verkar vara oklart (mork siffra). Kontrollera grafisk rendering vid storre langsider.

## HEAD

- HEAD lokalt (main): 62ad37a1560646518fda1f1ab8f48ef6db76cc17
- origin/main (efter push): 62ad37a1560646518fda1f1ab8f48ef6db76cc17
- VPS: ej kontrollerad

SAMLAT: OK
