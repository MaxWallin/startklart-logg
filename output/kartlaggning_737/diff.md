# Session 737 - Diff: inloggad kartlaggning 2026-12-01 mot profiler + kundguide (fas B, 7 kommuner)

Jamforelsen gors mot:
- output/spec/kartlaggning_<kod>_2026-12-01.md (e-tjansten 2026-12-01)
- startklart/data/kommuner/<kod>.json om den finns, annars _grund.json + skordad niva i output/kartlaggning_706/samlat/<kod>.json
- output/kartlaggning_737/guide_<kod>.txt (kundguidens steg for standardfall ny braskamin + ny invandig skorsten, genererad via startklart/generators/kundguide._bygg_steg)

Markering per forslag:
- (T) = text kunden ser i guiden
- (D) = data/regel i profil-JSON eller byggr-JSON
- (N) = ny funktion i koden (t.ex. ny falttyp i kundguide.py)

## VIKTIGT: ingen av de 7 fas B-kommunerna har en profil

Katalogen startklart/data/kommuner/ saknar filer for 0380, 0191, 0184, 0183, 0139, 0187, 0114. las_profil(kod) kastar ProfilFel och kundguiden faller tillbaka pa en nastan tom generisk guide (tre generiska steg, inga bilagor, inga noter). Hela kundguiden ar alltsa en avvikelse jamfort med fas A-kommunerna, och allt nedan ar forslag.

Standardfallet i guide-generatorn (ny braskamin + ny invandig skorsten, enbostadshus) ger idag:

    1. Oppna e-tjansten och logga in
    2. Sokanderoll
    3. Granska och skicka in

plus tre generiska noter. Ingen bilagelista, inga eldstadsfalt, ingen kommunspecifik text.

## Oversikt

### Avvikelser per kommun

| Kommun | Plattform | Avvikelser totalt | Varav (N) kraver kodandring | Kommentar |
|---|---|---|---|---|
| 0380 Uppsala | Sokigo ByggR | hela profilen saknas | 1 (byggstart tvingande) | 6 eldstadsfalt (bara marke/modell *); fasadfraga har annan formulering; byggstart TVINGANDE; situationsplan 1:400; DoP eldstad under EU-forsakran; ensidiga filer; max 40 MB/fil, 100 MB totalt |
| 0191 Sigtuna | Open ePlatform | hela profilen saknas | 2 (plattform + eldstad_eller_rokkanal) | Inga eldstadsfalt; sista knappen "Ga till signering" pa Forhandsgranska + "Signera och skicka in"; situationsplan 1:500 eller 1:1000; kontrollplan har inget eget bilagfalt; en handling per fil, endast pdf; eldstad_eller_rokkanal-val; adress sok pa gatuadress inte beteckning |
| 0184 Solna | Sokigo ByggR | hela profilen saknas | 0 (samma monster som 0186 Lidingo) | Sex FRIVILLIGA eldstadsfalt; fasadfraga; byggnadstyper utan "Annan byggnad"; separat Produktinformation (DoP dar); fakturamottagare + medsokande TVINGANDE; ingen byggstartssida |
| 0183 Sundbyberg | Sokigo Medborgarservice | hela profilen saknas | 2 (ny plattform; anmalan_avser-struktur) | Inga eldstadsfalt, ingen fasadfraga; fritext "Beskriv vad du vill gora?"; datumvaljare MM/DD/AAAA; Anmalan avser: Installation -> Eldstad + Rokkanal; Typ av byggnad: Enbostadshus -> Aganderatt; endast pdf, 200 MB totalt; sista knapp "Ansok" |
| 0139 Upplands-Bro | Sokigo Medborgarservice | hela profilen saknas | 0 (samma plattform som 0183) | IDENTISK deklarationssida med 0183; egen bilagelista (tva slotar for planritning/fasadritning/ovriga, separat Prestandadeklaration, inget Produktbeskrivning); laddning 15-25 s mellan stegen |
| 0187 Vaxholm | Sokigo Medborgarservice | hela profilen saknas | 0 (samma plattform som 0183) | IDENTISK deklarationssida med 0183; egen bilagelista (alfabetisk, tva slotar); kommunens dokument "Hojdberakning" och "Kontrollplan eldstad" pa vaxholm.se; sista knapp "Ansok" |
| 0114 Upplands Vasby | Sokigo ByggR | hela profilen saknas + kommun saknas i register | 1 (byggbedomare-fraga NY obligatorisk) | Steg N av 35; kommunen begar sektionsritning + gavelfasad med skorstenens hojd; kartpunkt FORVALD, adresskryss FORKRYSSAD; NY obligatorisk fraga "Planerar ni att anlita certifierade byggbedomare i byggprocessen?"; sex FRIVILLIGA eldstadsfalt; fasadfraga |

### Avvikelser per omrade

| Omrade | Berorda kommuner | Typ | Kommentar |
|---|---|---|---|
| Profilen saknas helt | Alla 7 | (D) | Ingen av 0380, 0191, 0184, 0183, 0139, 0187, 0114 har JSON i startklart/data/kommuner/ -> las_profil kastar ProfilFel och kundguiden faller tillbaka pa tre generiska steg. Allt nedan forutsatter att profilen laggs in |
| Plattform (ny) | 0191 Open ePlatform; 0183/0139/0187 Sokigo Medborgarservice | (D)+(N) | Fas A hade bara Sokigo ByggR + OEP (Lulea). Open ePlatform (0191) och Sokigo Medborgarservice (0183/0139/0187) kraver nya plattform-varden i profilen och moj. nya greningar i startklart/mejl/innehall.py::steg_lista |
| Sista knappen | 0380 Slutfor; 0191 "Ga till signering" + "Signera och skicka in"; 0184 Slutfor; 0183/0139/0187 "Ansok"; 0114 Slutfor | (T)+(D) | Tre olika varden. Guiden ska saga ratt knapp per kommun; 0191 har TVA knappar i rad |
| Eldstadsfalt (6 st FRIVILLIGA) | 0380 (bara marke/modell *), 0184, 0114 | (N)+(D) | Samma sex falt som Lidingo 0186, men alla frivilliga. Guiden bor anda fylla dem fran DoP/orderdata for att ge kunden en komplett bild |
| Inga eldstadsfalt | 0191, 0183, 0139, 0187 | (T) | Kundguiden ska inte be om marke/vikt osv for dessa 4 kommuner. Guiden anvander da bara fritext och bilagor |
| Fasadfraga | 0380 "Kommer byggnadens yttre utseende att paverkas? *"; 0184 och 0114 "Paverkas fasad av installationen eller andringen? *" | (T)+(D) | Tre varianter av fasadfragan. 0191/0183/0139/0187 saknar fasadfraga helt |
| Byggstart | 0380 TVINGANDE AAAA-MM-DD; 0184/0191 ingen sida; 0183/0139/0187 datumvaljare MM/DD/AAAA (ej tvingande); 0114 Ange onskat datum (ej tvingande) | (T)+(N) | Sju varianter. 0380 ar enda i fas B som tvingar. 0183/0139/0187 har MM/DD/AAAA (inte svensk ordning) |
| Byggnadstyp | Alla 7 har olika listor | (T)+(D) | 0380 inkl. "Annan byggnad"; 0184 saknar "Annan byggnad"; 0191 "En- och tvabostadshus" + Komplementbyggnad; 0183/0139/0187 har LANG lista (13 alternativ) + underval Aganderatt/Hyresratt/Bostadsratt; 0114 fyra alternativ |
| Kartpunkt | 0380 ej forvald; 0184 ej forvald; 0114 FORVALD; 0191/0183/0139/0187 ej aktuellt (ingen karta) | (T)+(D) | 0114 skiljer sig med forvald punkt och forkryssad adress |
| Bilagor: en handling per fil | 0191 (uttryckligen); 0380 (ensidiga) | (T) | Guiden bor varna 0191 och 0380 |
| Max MB | 0380 40 MB/fil + 100 MB totalt; 0191 100 MB/fil; 0183/0139/0187 200 MB totalt; 0184/0114 ingen uppgift | (D) | Guiden bor visa varnet for 0380 (strikt), 0183/0139/0187 (generos) |
| Kontrollplan-rubrik | 0380 "Kontrollplan"; 0184 "Kontrollplan"; 0191 SAKNAS (bifoga via Prestandadeklaration eller note i Ovriga upplysningar); 0183/0139/0187 "Forslag till kontrollplan"; 0114 "Forslag till kontrollplan" | (D) | 0191 unik - kontrollplan har inget bilagfalt alls, trots att kommunen begar det |
| DoP skorsten-niva | 0380 valfri; 0184 valfri; 0191 kravs; 0183 valfri; 0139 kravs; 0187 kravs; 0114 kravs | (D) | Blandat. 0191/0139/0187/0114 kraver DoP skorsten |
| Produktbladsregel (DoP i ett annat falt) | 0380 (DoP eldstad under EU-forsakran; DoP skorsten under Ovriga filtyper); 0184 (bada under Produktinformation; inget separat DoP-falt) | (D) | Tva varianter av produktbladsregeln. 0183/0139/0187/0114 har eget Prestandadeklaration-falt |
| Sektionsritning | 0184 (bland bilagfalten), 0183 (bland bilagfalten), 0139 (bland bilagfalten), 0187 (bland bilagfalten), 0114 (OBLIGATORISK; sarskilt gavelfasad) | (D) | 0114 kraver sektionsritning explicit. Ovriga har falt men ej obligatoriskt |
| NY obligatorisk fraga | 0114 "Planerar ni att anlita certifierade byggbedomare i byggprocessen? *" Ja/Nej/Vet inte | (N)+(D) | Nytt falt i kundguide.py; default "Nej" |
| Anmalan avser (ny modell) | 0191 kryssrutor; 0183/0139/0187 Installation -> Eldstad+Rokkanal | (D)+(N) | Fas A-profilerna saknar sadan struktur. Kraver nytt profilfalt |
| 0191 Sigtuna sarfall | eldstad_eller_rokkanal-fraga (Eldstad/Rokkanal/Bada); kontrollansvarig-fraga; Open ePlatform-steg; kontrollplan utan eget falt | (N)+(D) | Avsevart olika fran ovriga 6 |
| 0114 Upplands Vasby - saknas i kommun_register.csv | - | (D) | Kommunen saknas i config/kommun_register.csv enligt kartlaggning. Behover laggas in |

### Kraver kodandring i kundguide.py / nya falt (MATRIS)

Nya falt/greningar som behovs utover det 716 redan identifierat:

1. Ny plattform open_eplatform (0191): Redan hanterad for 2580 Lulea; galler att startklart/mejl/innehall.py::steg_lista kan generera Ditt arende-steget. For 0191 tilkommer kontrollansvarig_fraga som kundguiden besvarar "Nej". Guiden ska forklara "Ga till signering" + "Signera och skicka in" som TVA steg.
2. Ny plattform sokigo_medborgarservice (0183, 0139, 0187): Aldre Sokigo ByggR-granssnitt med lang deklarationssida. Steget "Anmalan avser: Installation -> Eldstad + Rokkanal" och byggnadstyp "Enbostadshus -> Aganderatt" (underkategori) kraver ny faltstruktur. Datumformat MM/DD/AAAA (ej svensk ordning) - kundguiden visar tydligt.
3. Nytt falt etjanst_svar.byggstart med format-attribut (AAAA-MM-DD eller MM/DD/AAAA). Sex kommuner har byggstart, med fyra olika varianter.
4. Nytt falt etjanst_svar.anmalan_avser med huvudgrupp + underval (0183/0139/0187: Installation -> Eldstad + Rokkanal; 0191: "Installation eller vasentlig andring av eldstad och/eller rokkanal").
5. Nytt falt etjanst_svar.eldstad_eller_rokkanal (0191 bara): val_ny_eldstad_ny_skorsten = "Bada", val_ny_eldstad_befintlig_skorsten = "Eldstad".
6. Nytt falt etjanst_svar.byggbedomare_fraga (0114 bara): tvingande=true, val_default="Nej".
7. Nytt falt etjanst_svar.under_enbostadshus (0183/0139/0187 bara): Aganderatt / Hyresratt / Bostadsratt.
8. Nytt falt kontrollansvarig_fraga (0191, 0183/0139/0187): "Nej" som standardsvar; guiden ska visa fragan + svaret.
9. Eldstadsfalt-tabellen (fran 716 punkt 1) ska anvandas for 0380/0184/0114 (falt FRIVILLIGA men hjalpsamt att fylla).
10. Sektionsritning som obligatorisk bilagfalt for 0114 - kundguiden ska beratta att den behovs; vi har ingen sektionsritningsgenerator an (ritningsgeneratorn skapar bara plan+fasad) - (N) stor punkt.

### Ordning for genomforande

1. Steg 1 - Enbart (D): Skapa 0184.json (Solna) forst - samma monster som Lidingo 0186, bara sex FRIVILLIGA falt. Ingen kodandring.
2. Steg 2 - Enbart (D): Skapa 0380.json (Uppsala) - kraver bara byggstart.tvingande=true + fasadfraga-varianten. Fasad-flaggan kan hanteras i text.
3. Steg 3 - Enbart (D): Skapa 0114.json (Upplands Vasby) - kraver ny byggbedomare_fraga + kommun_register.csv uppdateras. Sektionsritning ar stor (N) men kan markas som "skapas ej" tillfalligt.
4. Steg 4 - (D)+(N): Skapa 0183/0139/0187.json - gemensam plattform=sokigo_medborgarservice. Kraver nytt steg i innehall.py.
5. Steg 5 - (D)+(N): Skapa 0191.json - samma plattform som Lulea 2580, men andra falt. Kraver nytt steg i innehall.py for eldstad_eller_rokkanal och kontrollansvarig.

---

## 0380 Uppsala

E-tjanst: minut.uppsala.se/UPP-BYGG-PBL (Sokigo). Steg: 1 Fastighet - 2 Propertyinfo - 3 Vad vill du gora - 4 Eldstad - 5 Bilagor - 6 Sokanderoll - 7 Kontakt - 8 Ovrig info. Sista knapp: Slutfor.

| Omrade | E-tjansten 2026-12-01 | Profil/guide idag | Avvikelse | Forslag |
|---|---|---|---|---|
| Profilen saknas | Inget | - | ja | (D) Lagga in startklart/data/kommuner/0380.json enligt forslag_0380.json |
| Fasadfraga | "Kommer byggnadens yttre utseende att paverkas? *" Ja/Nej (OBS annan formulering) | Inget | ja | (T)+(D) Lagga raden med den exakta fragan |
| Fritext | "Beskriv vad du ska gora i fritext:" (EJ *) | Inget | ja | (T) Standardbeskrivning (ej obligatorisk) |
| Eldstadsfalt | 6 FRIVILLIGA falt; bara marke+modell * | Inget | ja | (N) Eldstadsfalt-tabell (fas A punkt 1) |
| Byggnadstyp | Enbostadshus/Flerbostadshus/Tvabostadshus/Annan byggnad | Inget | ja | (T)+(D) default "Enbostadshus" |
| Bilagor | Situationsplan/Planritning/Fasadritning/Kontrollplan/Fullmakt/EU-forsakran/Ovriga filtyper | Grundprofil tomt | ja | (D) Lagga in bilagelistan i profilen |
| Produktbladsregel | Inget DoP-falt; DoP eldstad under EU-forsakran, DoP skorsten under Ovriga filtyper | Grundprofilens DoP-falt matchar ej | ja | (D) bilagor._ordning + dokument-listor per falt |
| Situationsplan skala | 1:400 enligt kommunens sida | Grundprofil 1:400/500/1000 | nej | (D) Satta skalor=[400] |
| Ensidiga filer | Ja (uttryckligen) | Guide saknar | ja | (T) Steg-text "En handling per fil, en i taget" |
| Max MB | 40 MB/fil, 100 MB totalt | Grundprofil "kalla_saknas" | ja | (D) max_mb=40, max_mb_totalt=100 |
| Byggstart | "Ange onskat datum for byggstart *" TVINGANDE, AAAA-MM-DD | Guide saknar | ja | (N)+(T) tvingande datumforslag |
| Sista knapp | "Slutfor" | Guide saknar | ja | (T) Steg-text |
| Kartpunkt | Ej forvald; kryssruta "Jag har inte mojlighet..." | Guide saknar text | ja | (T) Steg-text |
| "Sok fastighet"-kryss | Ja | Guide saknar | ja | (T) Steg-text |

Kommentar: 0380 ar strukturellt likt 0186 Lidingo (Sokigo ByggR + sex eldstadsfalt), men med viktiga skillnader: alla sex falt ar FRIVILLIGA (bara marke+modell *), fasadfragan har annan formulering, situationsplan 1:400, byggstart TVINGANDE, ensidiga filer, och DoP eldstad laggs under EU-forsakran (inte ett separat DoP-falt).

## 0191 Sigtuna

E-tjanst: e-bmf.sigtuna.se/oversikt/overview/61 -> flow/314 (Open ePlatform, som Lulea). Steg: 1 Ditt arende - 2 Teknisk beskrivning (tomt) - 3 Kontrollansvarig - 4 Kontaktuppgifter - 5 Medanmalare - 6 Information - 7 Forhandsgranska -> "Ga till signering" -> "Signera och skicka in".

| Omrade | E-tjansten 2026-12-01 | Profil/guide idag | Avvikelse | Forslag |
|---|---|---|---|---|
| Profilen saknas | Inget | - | ja | (D) Lagga in 0191.json enligt forslag_0191.json |
| Plattform | Open ePlatform (som 2580 Lulea) | Grundprofil anger ingen plattform | ja | (D) plattform=open_eplatform |
| Anmalan avser | Kryssrutor; valt "Installation eller vasentlig andring av eldstad och/eller rokkanal" | Grundprofil saknar struktur | ja | (D) anmalan_avser |
| Byggnadstyp | En- och tvabostadshus / Flerbostadshus / Komplementbyggnad / Fritidshus / Verksamhetsbyggnad / Annan | Guide saknar | ja | (T)+(D) default "En- och tvabostadshus" |
| Eldstad/rokkanal/bada | "Galler arendet eldstad, rokkanal eller bada tva?" (val) | Inget | ja | (N)+(D) nytt faltval eldstad_eller_rokkanal |
| Inga eldstadsfalt (marke, vikt m.m.) | - | Inget | nej (ingen avvikelse) | - |
| Fasadfraga | SAKNAS i e-tjansten | Grundprofil saknar | nej | - |
| Bilagor | Situationsplan (ej *) / Planritning * / Fasadritningar (ej *) / Prestandadeklaration * / Fotografi | Grundprofil bred | ja | (D) bilagor._ordning och lage per falt |
| Kontrollplan | Inget eget bilagfalt | Grundprofil har | ja (D) + (T) | (D) Kontrollplan saknas i profilen bilagor; (T) "Nota i Ovriga upplysningar att kontrollplan bifogas i Prestandadeklaration" |
| Filregler | Endast pdf, en handling per fil, max 100 MB/fil, max 255 tecken filnamn | Grundprofil "kalla_saknas" | ja | (D) max_mb=100, max_filnamn_tecken=255, filtyper=[pdf], format=en_handling_per_fil |
| Situationsplan skala | 1:500 eller 1:1000 (kontrollera var) | Grundprofil 1:400/500/1000 | ja | (D) skalor=[500, 1000] |
| Adress | Sok pa gatuadress; fastighetsbeteckning ger inga traffar | Guide saknar | ja | (T) Steg-text "Sok pa adress, inte beteckning" |
| Kontrollansvarig | "Har du forslag pa kontrollansvarig? *" Ja/Nej | Inget | ja | (N)+(D) kontrollansvarig_fraga + default "Nej" |
| Sista knapp | "Ga till signering" pa Forhandsgranska, sedan "Signera och skicka in" | Guide saknar | ja | (T) Steg-text for bada knapparna |

Kommentar: 0191 ar strukturellt likt 2580 Lulea (Open ePlatform, egna steg-sidor), men betydligt enklare: inga eldstadsfalt, ingen fasadfraga. Viktigast ar kontrollplan-saken (saknar eget falt) och tva knappar i rad vid signering.

## 0184 Solna

E-tjanst: stadsbyggnad.solna.se/SOL-BYGG-PBL (Sokigo). Steg: 1 Typ ansokan/anmalan - 2 Fastighet - 3 Fastighetsinfo - 4 Vad - 5 Eldstad - 6 Bilagor - 7 Sokanderoll - 8 Kontakt.

| Omrade | E-tjansten 2026-12-01 | Profil/guide idag | Avvikelse | Forslag |
|---|---|---|---|---|
| Profilen saknas | Inget | - | ja | (D) Lagga in 0184.json enligt forslag_0184.json |
| Fasadfraga | "Paverkas fasad av installationen eller andringen? *" Ja/Nej | Inget | ja | (T)+(D) som Lidingo 0186 |
| Fritext | "Beskriv andring i fritext" (FRIVILLIG) | Inget | ja | (T) Standardbeskrivning |
| Eldstadsfalt | 6 FRIVILLIGA (samma sex som 0380/0186) | Inget | ja | (N) Eldstadsfalt-tabell |
| Byggnadstyp | Enbostadshus / Flerbostadshus / Tvabostadshus (SAKNAR "Annan byggnad"!) | Inget | ja | (T)+(D) default "Enbostadshus" |
| Bilagor | Situationsplan/Planritning/Sektionsritning/Fasadritning/Kontrollplan/Produktinformation/Teknisk beskrivning/Ovriga | Grundprofil bred | ja | (D) bilagor._ordning |
| Produktbladsregel | Inget DoP-falt; DoP i Produktinformation | Grundprofil har DoP | ja | (D) bilagor.falt[produktinformation].dokument=[dop_eldstad, dop_skorsten, ...] |
| Sektionsritning | Falt finns (ej obligatoriskt) | Grundprofil saknar | ja | (D) bilagfaltet |
| Fakturamottagare | "Samma person..." / "Annan privatperson" / "Annan foretag" * (TVINGANDE) | Inget | ja | (T)+(D) forifylld "Samma person..." |
| Medsokande | "* Ja, jag onskar..." / "Nej" (TVINGANDE) | Inget | ja | (T)+(D) forvalt "Nej" |
| Byggstart | Ingen sida | - | nej | - |
| Sista knapp | "Slutfor" | Guide saknar | ja | (T) Steg-text |

Kommentar: 0184 ar nast enklaste fallet - samma monster som 0186 Lidingo men med sex FRIVILLIGA falt (inte sex obligatoriska), smalare byggnadstyplista (inget "Annan byggnad"), och produktbladsregel (inget separat DoP-falt). Fakturamottagare och Medsokande ar TVINGANDE val.

## 0183 Sundbyberg

E-tjanst: bygglov.sundbyberg.se/Bygg/Eservices (Sokigo ByggR Medborgarservice, aldre granssnitt). Steg: 1 Sok fastighet - 2 Anmalan (lang sida) - 3 Begarda handlingar. Sista knapp: Ansok.

| Omrade | E-tjansten 2026-12-01 | Profil/guide idag | Avvikelse | Forslag |
|---|---|---|---|---|
| Profilen saknas | Inget | - | ja | (D) Lagga in 0183.json enligt forslag_0183.json |
| Plattform | Sokigo Medborgarservice (NY plattform) | Grundprofil anger ingen | ja | (D)+(N) plattform=sokigo_medborgarservice + ny grening i innehall.py |
| Anmalan avser | "Installation" huvudgrupp -> kryssa "Eldstad" + "Rokkanal" | Inget | ja | (N)+(D) anmalan_avser.huvudgrupp="Installation", underval=["Eldstad","Rokkanal"] |
| Typ av byggnad | 13 alternativ (Enbostadshus/Tvabostadshus/.../Annan); under Enbostadshus: Aganderatt/Hyresratt/Bostadsratt | Inget | ja | (D)+(N) ny falt under_enbostadshus; default "Enbostadshus" + "Aganderatt" |
| Inga eldstadsfalt | - | Inget | nej | - |
| Fasadfraga | SAKNAS | - | nej | - |
| Fritext | "Beskriv vad du vill gora?" (FRIVILLIG) | Inget | ja | (T) Standardbeskrivning |
| Datum byggstart | "Ange tidpunkt for planerad byggstart" datumvaljare, format MM/DD/AAAA i faltet (OBS inte svensk ordning) | Inget | ja | (T)+(D) byggstart.format="MM/DD/AAAA", nota i guiden |
| Kontrollansvarig | Kryss "Certifierad kontrollansvarig anmals" | Inget | ja | (D) kontrollansvarig_svar_default="ej_kryssad" |
| Bilagor | 35+ rubriker inkl. Prestandadeklaration, Produktbeskrivning, Kontrollplan | Grundprofil bred | ja | (D) bilagor.falt med de 8 relevanta |
| Prestandadeklaration | Eget falt | Grundprofil har | nej | - |
| Produktblad / monteringsanvisning | "Produktbeskrivning"-falt | Grundprofil konstruktionshandling i vid-behov | ja | (D) bilagor.falt[produktbeskrivning].dokument=[monteringsanvisning_*] |
| Filregler | Endast pdf, max 200 MB totalt | Grundprofil "kalla_saknas" | ja | (D) max_mb_totalt=200, filtyper=[pdf] |
| Sista knapp | "Ansok" | Guide saknar | ja | (T) Steg-text |

Kommentar: 0183 ar den forsta i trio 0183/0139/0187. Deklarationssidan ar identisk mellan alla tre (samma Sokigo Medborgarservice). Skiljer sig mest fran ovriga 4 i att ingen fasadfraga, inga eldstadsfalt, men LANG byggnadstyplista med under-kategorier.

## 0139 Upplands-Bro

E-tjanst: metjanster.upplands-bro.se (Sokigo Medborgarservice, SAMMA plattform som 0183). Deklarationssidan IDENTISK med 0183.

| Omrade | E-tjansten 2026-12-01 | Profil/guide idag | Avvikelse | Forslag |
|---|---|---|---|---|
| Profilen saknas | Inget | - | ja | (D) Lagga in 0139.json enligt forslag_0139.json |
| Plattform | Sokigo Medborgarservice (som 0183) | Grundprofil ingen | ja | (D) plattform=sokigo_medborgarservice |
| Anmalan avser / Byggnadstyp / Byggstart / Kontrollansvarig | IDENTISK med 0183 | Inget | ja | (D) Kopiera fran 0183 |
| Bilagor | Planritning (x2) / Fasadritning (x2) / Situationsplan / Markplaneringsritning / Konstruktionsritning / Sektionsritning / Forslag till kontrollplan / Prestandadeklaration / Teknisk beskrivning / Ovriga dokument (x2) | Grundprofil bred | ja | (D) Egen bilagelista (annorlunda an 0183) |
| Produktbeskrivning | SAKNAS | Grundprofil har plats | ja (D) | (D) Produktblad via Teknisk beskrivning-faltet eller Ovriga dokument |
| Kontrollplan | Kommunen kraver ALLTID korrekt kontrollplan | Grundprofil kravs | nej | - |
| Laddtid | 15-25 s mellan stegen | Guide saknar | ja | (T) Steg-text varnar kunden |
| Kontaktcenter | Blankett accepteras i Kungsangen/Bro | Guide saknar | ja (minor) | (T) nota |

Kommentar: 0139 ar aterkoppling av 0183-profilen med en annorlunda bilagelista. Deklarationssidan ar IDENTISK - kundguidens eldstadssteg kan ateranvanda samma logik som 0183.

## 0187 Vaxholm

E-tjanst: metjanster.vaxholm.se (Sokigo Medborgarservice, SAMMA plattform som 0183/0139). Deklarationssidan IDENTISK med 0183/0139.

| Omrade | E-tjansten 2026-12-01 | Profil/guide idag | Avvikelse | Forslag |
|---|---|---|---|---|
| Profilen saknas | Inget | - | ja | (D) Lagga in 0187.json enligt forslag_0187.json |
| Plattform | Sokigo Medborgarservice (som 0183) | Grundprofil ingen | ja | (D) plattform=sokigo_medborgarservice |
| Deklarationssida | IDENTISK med 0183/0139 | Inget | ja | (D) Kopiera |
| Bilagor | Fasadritning (x2) / Forslag till kontrollplan / Markplaneringsritning / Planritning (x2) / Prestandadeklaration / Sektionsritning (x2) / Situationsplan (x2) / Teknisk beskrivning / Ovrigt dokument (x2) | Grundprofil bred | ja | (D) Egen bilagelista (alfabetisk) |
| Personuppgifter sida | SISTA; Namn/Personnummer/Adress lasta; knapp "Ansok" = skicka in | Guide saknar | ja | (T) Steg-text |
| Kommunens dokument | "Hojdberakning" + "Kontrollplan eldstad" PDF pa vaxholm.se (ref 685) | Guide saknar lankar | ja | (T) Not i kundguide_noter |

Kommentar: 0187 ar enklaste "kopia av 0183-monstret". Bilagelistan skiljer sig mest fran 0139 i att saknar Konstruktionsritning. Kommunen har tva egna PDF-dokument pa sin webbplats som kunden kan referera till.

## 0114 Upplands Vasby

E-tjanst: ekontoret.upplandsvasby.se/UVK-BYGG-PBL (Sokigo ByggR). Steg: visas som "Steg N av 35". Testfastighet GRIMSTA 26:6.

| Omrade | E-tjansten 2026-12-01 | Profil/guide idag | Avvikelse | Forslag |
|---|---|---|---|---|
| Profilen saknas | Inget | - | ja | (D) Lagga in 0114.json enligt forslag_0114.json |
| Kommun saknas i register | Ingen rad i config/kommun_register.csv | - | ja | (D) Lagga till 0114 i kommun_register |
| Fasadfraga | "Paverkas fasad av installationen eller andringen? *" Ja/Nej | Inget | ja | (T)+(D) som Lidingo 0186 |
| Fritext | "Beskriv andring i fritext" (FRIVILLIG) | Inget | ja | (T) Standardbeskrivning |
| Eldstadsfalt | 6 FRIVILLIGA falt (samma sex som 0380/0184/0186) | Inget | ja | (N) Eldstadsfalt-tabell |
| Byggnadstyp | Enbostadshus / Flerbostadshus / Tvabostadshus / Annan byggnad | Inget | ja | (T)+(D) default "Enbostadshus" |
| Kartpunkt | FORVALD (koordinat visas, "Ta bort punkt") | Inget | ja | (D) kartpunkt_forvald=true; (T) ingen klickning behovs |
| Adresskryss | FORKRYSSAD (ingen kommentarsfraga) | Inget | ja | (D) adresskryss_forkryssad=true |
| Bilagor | Fasadritning / Planritning / Sektionsritning / Situationsplan / Forslag till kontrollplan / Prestandadeklaration / Ovrigt | Grundprofil bred | ja | (D) bilagor._ordning |
| Sektionsritning | OBLIGATORISK (kommunen begar plan-, fasad- OCH sektionsritning) | Grundprofil saknar | ja | (D)+(N) lage=kravs; vi saknar sektionsritningsgenerator |
| Gavelfasad | Ritning med GAVELFASAD som visar skorstenens hojd over taknock | Grundprofil "fasad" generiskt | ja | (T)+(D) Fortydliga krav i fasad_text |
| NY fraga | "Ovrig information": "Planerar ni att anlita certifierade byggbedomare i byggprocessen? *" Ja/Nej/Vet inte (TVINGANDE) | Inget | ja | (N)+(D) byggbedomare_fraga med default "Nej" |
| Byggstart | "Ange onskat datum for byggstart" (FRIVILLIG) | Inget | ja | (T) datumforslag |
| Fakturamottagare | "* Samma person..." etc (TVINGANDE) | Inget | ja | (T)+(D) |
| Medsokande | "* Ja/Nej" (TVINGANDE) | Inget | ja | (T)+(D) |
| Mobil | "Mobil" finns men ej *; "E-post *" och "Telefon *" | Guide saknar | ja (minor) | (T) "E-post + Telefon tvingande" |
| Sista knapp | "Slutfor" | Guide saknar | ja | (T) Steg-text |

Kommentar: 0114 ar den SVARASTE av fas B eftersom kommunen begar sektionsritning + gavelfasad med skorstenens hojd och det NYA obligatoriska byggbedomare-faltet. Kommunen saknas dessutom i kommun_register.csv. Steg visas som "Steg N av 35" - lange forran sammanfattning.

---

## Slutsats / vagval till 2026-12-02 (dagchatten)

### Prioritet 1 - enbart (D), laggs in direkt i profilen
- 0184.json (Solna): samma monster som 0186 Lidingo (bara sex FRIVILLIGA falt + Fakturamottagare/Medsokande).
- 0380.json (Uppsala): bara byggstart tvingande och annan fasadformulering.
- 0187.json (Vaxholm) + 0139.json (Upplands-Bro) + 0183.json (Sundbyberg): nya plattform=sokigo_medborgarservice, med anmalan_avser och under_enbostadshus. Deklarationssidan IDENTISK - kundguide kan ta en gemensam logik.

### Prioritet 2 - (D)+(N), kraver kodandring
- 0191.json (Sigtuna): Open ePlatform som 2580 men mycket enklare. Kraver eldstad_eller_rokkanal-val, kontrollansvarig_fraga, "Ga till signering" + "Signera och skicka in" som TVA steg.
- 0114.json (Upplands Vasby): kraver byggbedomare_fraga obligatorisk; sektionsritning + gavelfasad hojd (vi saknar sektionsritningsgenerator); 0114 i kommun_register.

### Slutsats av fas B
Dagchattens genomforande (motsvarande 716 -> 717) kommer i stort sett att vara (D)-arbete: skapa de 7 profilfilerna och eventuellt lagga till nya plattform-greningar i innehall.py for Sokigo Medborgarservice. Den enda stora (N)-posten ar sektionsritningsgeneratorn for 0114. Byggbedomare-fragan ar en liten (N) som loses med ett nytt falt i profil-JSON och en ny rad i kundguide-tabellen.
