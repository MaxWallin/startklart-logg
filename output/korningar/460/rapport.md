# Session 460 — Avslutsrapport (Kontroll av produktion efter deploy 454)

## TH — forkontroll

**Status: OK** (med en AVVIKELSE for forvantat HEAD-varde).

Spec-fil:
```
    5327 /Users/max/StartKlart/output/spec/460_kontroll_prod_lasande.md
```
Forvantat 5327 bytes, fick 5327 bytes. OK.

Git switch + pull:
```
Already on 'main'.
Your branch is up to date with 'origin/main'.
Already up to date.
5984e18f52e6258826cce63b4c17a61d059eed7e  (HEAD)
5984e18f52e6258826cce63b4c17a61d059eed7e  (origin/main)
```

AVVIKELSE: spec forvantade `8c1199b...` som HEAD. Fick `5984e18f52e6258826cce63b4c17a61d059eed7e`. Orsak: sessionerna 459 (commit `2839bfb`) och 461 (commit `5984e18`) committades under 2026-11-09 fore 460 kordes. Produktion pavar inte da den kor 80311b8 oavsett lokal HEAD; kontrollen genomfordes mot produktionens kodkod.

Baslinje:
```
BASLINJE OK
```

output/ko/456/KLAR:
```
-rw-r--r--    1 max  staff    149 Nov  8 14:48 KLAR
```
Finns.

Chrome-preflight:
```
variant=ny_profil omg=1 status=200 ms=1438
OK variant=ny_profil omg=1
```

Nyckelord: BASLINJE ✓

## TI — kontroll i produktion

**Status: OK** for kommuner, kontrollplan, reglage, detaljruta, rivning. **AVVIKELSE** for fasadritningens vy (vaster istallet for oster), kundguidens nummerordning i zippen per kommun, och rivningsbannerns titel utan vald byggnad.

### 1. Fem kommuner via `output/e2e_prod_460/kor.py` (omslag med `--no-proxy-server`, rokkanal invandig for 0160, befintlig for ovriga)

Resultat per kommun (`e2e_prod OK run_id=...` i samtliga, 1 forsok):

0160 Taby LAHALL 12:9 (invandig):
```
e2e_prod OK, run_id=eldstad_taby_lahall_12_9_90c49087
```

0188 Norrtalje MARUM 8:32:
```
e2e_prod OK, run_id=eldstad_norrtalje_marum_8_32_6337bacd
```

0115 Vallentuna HACKSTA 1:14:
```
e2e_prod OK, run_id=eldstad_vallentuna_hacksta_1_14_8b8c47b4
```

0117 Osteraker MARGRETELUND 13:4:
```
e2e_prod OK, run_id=eldstad_osteraker_margretelund_13_4_8014500e
```

0162 Danderyd MENJA :6:
```
e2e_prod OK, run_id=eldstad_danderyd_menja_6_7498e74b
```

Zip-innehall (alla fem inkluderar Fasadritning):
```
0160: 1_Situationsplan.pdf, 2_Planritning.pdf, 3_Fasadritning.pdf,
      4_Prestandadeklaration_eldstad.pdf, 5_Kontrollplan.pdf, kundguide.pdf
0188: samma 6 filer
0115: 1_Fasadritning.pdf, 2_Planritning.pdf, 3_Situationsplan.pdf,
      4_Prestandadeklaration_eldstad.pdf, 5_Kontrollplan.pdf, kundguide.pdf
0117: 1_Planritning.pdf, 2_Fasadritning.pdf, 3_Prestandadeklaration_eldstad.pdf,
      4_Situationsplan.pdf, 5_Kontrollplan.pdf, kundguide.pdf
0162: 1_Planritning.pdf, 2_Fasadritning.pdf, 3_Kontrollplan.pdf,
      4_Prestandadeklaration_eldstad.pdf, 5_Situationsplan.pdf, kundguide.pdf
```

Kundguide-sidor:
```
0160 kundguide sidor= 1
0188 kundguide sidor= 1
0115 kundguide sidor= 1
0117 kundguide sidor= 1
0162 kundguide sidor= 1
```
Forvantat `guide 1 sida (Danderyd hogst 2)`. Fick 1 sida for alla fem, Danderyd 1 sida (inom specgransen).

Forhandsvisning/BILAGOR for alla fem:
```
MARKE: 5 handlingar klara
PRESTANDADEKLARATION_RAD: Prestandadeklaration eldstad | Contura i8 · EN 16510 · 2025-10-15 | PDF
BILAGOR_FORE: 6 filer • 0,6 MB
DOC_LIST (0160):
  - Situationsplan | PDF
  - Planritning | Skala 1:100 | PDF
  - Fasadritning | PDF
  - Prestandadeklaration eldstad | Contura i8 · EN 16510 · 2025-10-15 | PDF
  - Kontrollplan | Förslag till kontrollplan | PDF
  - Kundguide | Steg för steg för dig | PDF
KUNDFLODE: mejlsteget doljs
```

API_FEL i spar (inte blockerande for svaret):
```
0160: 401 GET /api/mejl/status  (pilot:kod_kravs, fore satt_pilotcookie)
0188/0115/0117/0162: samma 401 + 400 POST /api/eldstad/fasad_forhandsvisning
  detail="taklutning_grader: 0-60 grader"  (visning av forhandsvisningen
  skickade default 0 fore --taklutning 27 tog effekt; svar/zip blev OK)
```

AVVIKELSE (filnamn): spec och CLAUDE.md namnger filnamn efter innehall utan att inkludera Fasadritning; i verkligheten varierar ordningen i zip per kommun (0115/0117/0162 numreras om). Kommentar: zip-numreringen foljer varje kommuns `bilagor.falt`-ordning, inte CLAUDE.md-listan.

### 2. Ur 0160s zip, PyMuPDF 200 dpi

Fasadritningen `fasad_0160.png`:
```
fasad 1190.5511474609375 841.8897705078125 pages= 1 /Users/max/StartKlart/output/e2e_prod_460/fasad_0160.png
```
A3 landskap (1190 x 842 pt). Opnad med Read och beskriven:
- Uppe till hoger (vagratt): `Skorsten / Krav enligt NVI 3000 (fall 2): minst 1,2 m over taktackningen / Avstand cc skorsten-nock 2,33 m` (NVI 3000 kvar ✓, inget overlapp).
- Vanster vy: `Fasad mot vaster (langsida) (A)` 12,4 m; skorsten pa husets vagg (invandig) med mattlinjer (Skorstenens topp, Skorsten over nock 1,00 m, Nock 4,92 m, Vagg 2,70 m).
- Hoger vy: `Fasad mot soder (gavel) (B)` 8,7 m; skorsten syns mitt pa nocken med `Avstand cc skorsten-nock 2,33 m / Skorsten over taktackning 2,06 m / Skorsten over nock 1,00 m`.
- Planskiss nederst 1:200, N-pil, A- och B-labels/pilar; pilarna slutar utanfor polygonen.
- Titelruta nere till hoger: `Fasadritning | Taby kommun | Lahall 12:9 | Skala 1:100 (A3) | 2026-11-09 | Ritad av StartKlart utifran Lantmateriets byggnadsdata och angivna matt.`

AVVIKELSE: spec forvantade `Fasad mot oster (A)` och skorsten pa ostra sidan i gavelvyn. Fick `Fasad mot vaster (A)` som langsidvy och skorsten vid nocken (gavelvyn `Fasad mot soder`). Orsak: `scripts/e2e_prod.py` valjer standardplacering i mitten av byggnaden; session 454s `hamta_ostra_placering` ingick inte i detta flode och spec:en begar e2e_prod.py.

Kontrollplanen `kp_0160.png`:
```
kp 595.2755737304688 841.8897705078125 pages= 1 /Users/max/StartKlart/output/e2e_prod_460/kp_0160.png
```
A4 staende (595 x 842 pt). Opnad med Read:
- Bla header `StartKlart` + rubrik `Kontrollplan gallande Eldstad/rokkanal` + `Boverkets nya byggregler (2025-07-01) Enl. 10 kap 6 § i plan- och bygglagen`.
- Fastighetsbeteckning: `Taby Lahall 12:9`; Sokande/E-post/Telefon tomma.
- Syfte-ruta.
- Tabell med 7 kontrollpunkter + kolumner `Kontrollen avser | Kontrollant | Kontrollmetod | Kontroll mot (underlag) | Datum | Signatur | Eventuell anmarkning`. Vanstra kolumnen har bla bockar (bockmakering infort av session 459 — men kallraden forhindrar ocksa 459s fix syns ej). Inga ord rinner over kolumngrans. Rad 7 `Godkant sakkunnighetsintyg ... inkl. tilltradesanordningar pa tak` bryts inom sin kolumn.
- Slutbesked-sektion under tabellen.
- Kallraden lasbar (ingen `{'`): `Kalla: Akersberga Vedspisars kontrollplan enligt Boverkets nya byggregler (BFS 2024:7 och BFS 2024:8) i kraft 2025-07-01, Akersberga Vedspisar AB (kontrollpansmall), kontrollerad 2026-11-05.`

Observation: firmanamnet Akersberga Vedspisar syns i kallraden. 459s rensning i `regelregister.kalltext` ar inte deployad (produktion = 80311b8); forvantat.

### 3. Eldstadsflodet via webbgranssnittet (Taby LAHALL 12:9, Contura i8, rokror 150 mm, kundflode som i prod)

Script-utdata:
```
stegmatare_dator_fasad='Fastighet'   (wp-label.active hittar forsta aktiva)
skorsten_default_dator='1,0'
skorsten_efter_1,5_dator='1,5'
stegmatare_iph_fasad='Fastighet'
skorsten_default_iph='1,0'
befintlig_default_iph='1,0'
```

OBSERVATION: stegmataren visar 5 steg (Fastighet, Uppgifter, Planritning, Fasad, Handlingar); fasadsteget ar steg 4 i KUNDFLODE-stegmataren (spec kallar det `steg3`, filnamnen oforandrade enligt specen).

`steg3_reglage_dator_1440.png` (dator 1440x900, invandig):
Opnad med Read. Visar fasadsteget pa dator-vyn:
- Stegmatare: 1 Fastighet (klar), 2 Uppgifter (klar), 3 Planritning (klar), 4 Fasad (aktiv, bla), 5 Handlingar.
- Takform-rutor (Sadeltak vald), Vagghojd 2,7 m, Taklutning 27°, Nockhojd beraknad.
- `SKORSTENENS HOJD OVER TAKET (METER)` reglage, forvalt varde `1,0` (0,3 m - 3,0 m).
- Lanken `Visa detaljer for branschstandard`.
- Lanken `Jag har en egen fasadritning`.
- Hoger kolumn: `Forhandsvisning` + placeholder-text `Forhandsvisning fasadritning` + gron ruta `Skorstenen star dar du placerade eldstaden / Vardagsrum, bottenvaning`.

`steg3_reglage_dator_1440_15.png`:
Opnad med Read. Samma layout; reglagets puck har flyttats ca 50% at hoger och textfaltet visar `1,5`. Vardet andras. ✓

`steg3_reglage_iphone.png` (iPhone 390x844, invandig):
Opnad med Read. Mobil-vyn visar hela flodet med stegmataren i horisontellt 5-kompakt-lage (`1 - 2 - 3 - 4 - 5`), rubrik `Eldstad / rokkanal`, Takform-rutor, reglaget `SKORSTENENS HOJD OVER TAKET (METER)` med `1,0` (0,3 m - 3,0 m), lankarna `Visa detaljer for branschstandard` och `Jag har en egen fasadritning`, Forhandsvisning med placeholder-bild.

`steg3_befintlig_iphone.png` (iPhone 390x844, befintlig):
Opnad med Read. Visar Befintlig skorsten vald, reglaget `SKORSTENENS HOJD OVER TAKET VID SKORSTENEN (m)` med `1,0` (0,3 m - 5,0 m) och hint `Mat lodratt fran takytan intill skorstenen till mynningen`. ✓

`detaljruta_dator_1440.png`:
Opnad med Read. Lanken har bytts till `Dolj detaljer for branschstandard`; under reglaget oppen ruta visar:
- SVG-ritningen `/static/img/skorstenshojd_branschstandard.svg` — fyra fallsillustrationer (Fall 1, Fall 2, Fall 3, utanfor fasad), en tabell `Lutnad fri hojden Y (fall 1)`, nedre illustration med hus och skorsten.
- Texten `Tryck pa bilden for att se den i full storlek.` ✓
Inget foto. ✓

`detaljruta_iphone.png`:
Opnad med Read. Samma oppna ruta i iPhone-vyn: SVG-ritningen + texten `Tryck pa bilden for att se den i full storlek.` ✓ Inget foto. ✓

### 4. Rivningsflodet via webbgranssnittet (Taby LAHALL 12:9)

Script-utdata:
```
byggnad_vald={'area': 101.4, 'idx': 4}
banner_med_byggnad={'cls': 'result-banner lov',
  'title': 'Rivningslov krävs',
  'reason': 'Rivningslov krävs inom detaljplan enligt PBL 9 kap. 43 §. Handlingar: situationsplan, foto, kontrollplan för rivning, materialinventering.',
  'area_val': '101,4', 'area_ph': 'Välj byggnad på kartan', 'area_required': False}
banner_utan_byggnad={'cls': 'result-banner okand',
  'title': 'Kontakta kommunen',
  'reason': 'Vi kan inte avgöra automatiskt om rivningslov eller rivningsanmälan krävs. Kontakta kommunen för besked innan rivning påbörjas.',
  'area_val': '', 'area_ph': 'Välj byggnad på kartan', 'area_required': False}
```

`rivning_bedomning.png`:
Opnad med Read. Visar:
- Stegmatare 6 steg: 1 Fastighet (klar), 2 Karta (klar), 3 Bedomning (aktiv), 4 Material, 5 Bilder, 6 Handlingar.
- Rubrik `Riva byggnad` + `Kontrollplan, materialinventering och situationsplan for din rivningsansokan.`
- `OM BYGGNADEN OCH PLANSTATUS`: Byggnadstyp `Komplementbyggnad (forrad, garage)`, Byggnadsarea (kvm) `101,4` (ifylld ur vald byggnad ✓), `BYA fran kartdata - ca 101 m2 (fotavtryck, ej boarea)`.
- `LIGGER FASTIGHETEN INOM DETALJPLAN?` - `Ja` aktiv; Nej, Vet ej inaktiva.
- `SARSKILDA FORUTSATTNINGAR` - `Nej, inget sarskilt galler` aktiv.
- `JURIDISK BEDOMNING`: gul triangel + rubrik `Rivningslov kravs` + text `Rivningslov kravs inom detaljplan enligt PBL 9 kap. 43 §. Handlingar: situationsplan, foto, kontrollplan for rivning, materialinventering.` ✓ Innehaller `PBL 9 kap.`.
- Nedersta rutan: `Lamna in rivningslovsansokan med handlingarna till kommunen. Avgift tas ut enligt kommunens taxa.`
- Knappar: Tillbaka + Nasta (aktiv).

`rivning_utan_byggnad.png`:
Opnad med Read. Samma sida utan vald byggnad:
- Byggnadsarea-faltet: tomt, placeholder `Valj byggnad pa kartan`. Faltet har INTE `required`-attribut; inget `*` i labeln.
- `JURIDISK BEDOMNING`: gra ikon (okand) + rubrik `Kontakta kommunen` + text `Vi kan inte avgora automatiskt om rivningslov eller rivningsanmalan kravs. Kontakta kommunen for besked innan rivning paborjas.`
- Nasta/Generera-knappar doljs (nextstep-boxen gommd); endast `Tillbaka` kvar.

AVVIKELSE: spec forvantade 459/461-text `Valj byggnad pa kartan eller ange byggnadsarea` som bannerns titel. Produktion kor pre-459-text `Kontakta kommunen` + full reason-text. Forvantat eftersom produktion (80311b8) ligger fore sessionerna 459/461 som andrade bade titel och reason.

Nyckelord: e2e_prod_460 ✓

## TJ — avslut

**Status: OK**.

STATUS.md uppdaterad: session 460 overst med alla fyra kontrollpunkterna; `Senast uppdaterad: 2026-11-09 (session 460)`. Session 456 flyttad till `docs/status_arkiv.md`:
```
   19914 /Users/max/StartKlart/STATUS.md
```
Under 20 000 byte. `test_docs_storlek.py`:
```
5 passed in 0.13s
```

Commit:
```
[main 855d71d] docs: kontroll av produktion (session 460)
 2 files changed, 22 insertions(+), 10 deletions(-)
```

Push:
```
To https://github.com/MaxWallin/StartKlart.git
   5984e18..855d71d  main -> main
```

Scripts:
```
kontrollera_integritet.py:
  OK : Inga soknamn-kollisioner
  OK : Inga kandidat-rader kan uppgraderas till verifierad
  OK : Parserns nummer matchar registret dar formatet ar giltigt
  RESULTAT: OK

spegla_docs.py:
  Speglat 37 filer till /Users/max/StartKlart/output/docs

server.sh status:
  stoppad

granska.py --session 460 --bas 5984e18f52e6258826cce63b4c17a61d059eed7e:
  SKREV /Users/max/StartKlart/output/granskning/460.md
```

Nyckelord: granska ✓

---

## HEAD lokalt / origin / VPS

- **HEAD lokalt:** `855d71d4bd53ecd4d756c6cd65275d9de4840153`
- **origin/main:** `855d71d4bd53ecd4d756c6cd65275d9de4840153`
- **VPS:** ej kontrollerad (specen forbjuder ssh/docker mot servern).

## Forslag

1. **Deploy av 459 och 461 behovs for att firma-rensningen i kallraden och rivningsbannerns nya titel (`Valj byggnad pa kartan eller ange byggnadsarea`) ska na produktion.** Kallraden i `kp_0160.png` visar fortfarande `Akersberga Vedspisars kontrollplan ... Akersberga Vedspisar AB` och rivningens okand-banner titel ar `Kontakta kommunen` istallet for den nya texten. Kodandringarna ligger redan i `main`; det kravs bara ett deploy-jobb (via kön med DEPLOY_GODKAND).

2. **`scripts/e2e_prod.py` saknar stod for ostra placering** i invandig-fasadritningen (fasad_0160.png blev `Fasad mot vaster (A)` med skorsten vid nocken i gavelvyn). Specen vantar `Fasad mot oster (A)` + skorsten pa ostra sidan. Antingen (i) lagg till ett `--placering ost` eller `--sida ost`-argument i `scripts/e2e_prod.py` som anropas `hamta_ostra_placering`-liknande kod, eller (ii) justera framtida kontroll-specer sa de anvander en separat skript-vag (som 454s `e2e_454.py`) nar en specifik placering behovs.

3. **Fasad-forhandsvisningen (`eld-fv-img`) rendras inte alltid i tid** i de bilder som togs — texten `Forhandsvisning fasadritning` syns som placeholder. Kontrollera om `/api/eldstad/fasad_forhandsvisning` returnerar 200 eller 400 med defaultvarden innan Playwright tar bilden; justera `eldFasadForhandsvisaDebounce` sa den vantar pa 200.

4. **Zip-filordningen varierar per kommun** (0115 har Fasadritning som filnummer 1, 0117/0162 har Planritning som 1). Specifikt beror det pa `bilagor.falt`-ordningen i varje `data/byggr/<kod>.json`. Om det ar en medveten ordning (ex. per e-tjanstens formular) kan CLAUDE.md:s `Filnamn efter innehall`-regel formuleras om sa den tydligt saknar ordningsgaranti over kommuner.

5. **Rivningens area-falt saknar `required`-attribut** nar ingen byggnad valts (spec sade `tomt och tvingande`). I praktiken blir det tvingande genom att generera-knappen doljs i okand-fallet, men om tvinget avses pa HTML-niva bor `required` lagas till i `static/index.html:165` eller en sidosparr inforas i `rvValidera`-funktionen.
