# Session 756 - Diff: inloggad kartlaggning 2026-12-02 mot profiler + kundguide (fas C, 7 kommuner i Stockholms lan)

Jamforelsen gors mot:
- output/spec/kartlaggning_<kod>_2026-12-02.md (e-tjansten 2026-12-02)
- startklart/data/kommuner/<kod>.json om den finns, annars _grund.json + skordad niva output/kartlaggning_706/samlat/<kod>.json
- output/kartlaggning_756/guide_<kod>.txt (kundguidens steg for standardfall ny braskamin + ny invandig skorsten, genererad via startklart/generators/kundguide._bygg_steg)

Markering per forslag:
- (T) = text kunden ser i guiden
- (D) = data/regel i profil-JSON eller byggr-JSON
- (N) = ny funktion i koden (t.ex. ny falttyp i kundguide.py)

## VIKTIGT: ingen av de 7 fas C-kommunerna har en profil

Katalogen startklart/data/kommuner/ saknar filer for 0126, 0182, 0136, 0120, 0127, 0138, 0125. las_profil(kod) kastar ProfilFel och kundguiden faller tillbaka pa en nastan tom generisk guide (tre generiska steg, inga bilagor, inga noter) - exakt samma utgangslage som fas B innan 749.

Standardfallet i guide-generatorn ger idag:

    1. Oppna e-tjansten och logga in
    2. Sokanderoll
    3. Granska och skicka in

plus tre generiska noter. Ingen bilagelista, inga eldstadsfalt, ingen kommunspecifik text. Hela kundguiden ar en avvikelse jamfort med pilotkommunerna, och allt nedan ar forslag.

## Oversikt

### Avvikelser per kommun

| Kommun | Plattform | Avvikelser totalt | Varav (N) kraver kodandring | Kommentar |
|---|---|---|---|---|
| 0126 Huddinge | Sokigo ByggR | hela profilen saknas | 1 (auto-beslut-val) | Inga eldstadsfalt; bara 3 bilagefalt (Fasadritning/Planritning/Ovriga filtyper); NYTT auto-beslut-val vid fasad=Nej (inget Ovriga filtyper d\u00e5); E-post*+Mobil* obligatoriska; inget "Ombud for privatperson"; inget Medsokande-falt |
| 0182 Nacka | Sokigo ByggR | hela profilen saknas | 2 (sokanderoll-steg forst; 3 bilaga-intyg) | AUTOMATISKT BESLUT (robot 2-5 min); Steg 1 sokanderoll (f\u00f6rst, inkl Ombud-privatperson); Forvald kartpunkt; TRE OBLIGATORISKA bilagor med intyg (Planritning/Fasadritning/Kontrollplan); format JPEG/PDF/WORD; ingen fasadfraga, inga eldstadsfalt; ingen byggstart; intyg om skorsten >=1m over taktackning + over nock |
| 0136 Haninge | Sokigo Medborgarservice | hela profilen saknas | 0 (samma plattform som 0183/0139/0187) | Deklarationssida IDENTISK med 0183; egen bilagelista (8 fält: Situationsplan/Forslag till kontrollplan/Planritning/Fasadritning/Sektionsritning/Markplaneringsritning/Ritning 1+2); DoP/produktblad i Ritning 1/2; sidbyten 10-20 s; sektionsritning krävs (samma luck som 0114) |
| 0120 V\u00e4rmd\u00f6 | NY plattform (egen e-tjanst Sokigo-motor) | hela profilen saknas | 3 (ny plattform; obligatorisk byggstart; intygan-steg) | EGEN e-tjanst service.varmdo.se/ELDSTAD; "En eldstad per \u00e4rende"; AUTO-BESLUT inom ett dygn utom utanpaliggande; 5 OBLIGATORISKA bilagetyper vid ny eldstad+ny invandig skorsten; INGEN komplettering i efterhand; en PDF per kategori, max 45 MB totalt; obligatorisk byggstartsdatum; Intygan-steg med 3 kryss; avgift 4215 kr (anges i text) |
| 0127 Botkyrka | Sokigo ByggR | hela profilen saknas | 0 (samma monster som 0184 Solna) | Mycket nara 0184 Solna; 6 FRIVILLIGA eldstadsfalt; fasadfraga; 7 bilagerubriker (inkl Fotografi, Produktbeskrivning); produktbladsregel (inget separat DoP-f\u00e4lt); Telefon* (inte Mobil*); kommunen kraver mattsatt skorstenshojd+bredd pa fasadritning |
| 0138 Tyres\u00f6 | Sokigo ByggR | hela profilen saknas | 0 (samma monster som 0184 Solna) | Mycket nara 0184; forvald kartpunkt; 6 FRIVILLIGA eldstadsfalt; 8 bilagerubriker inkl Sektionsritning (ej tvingande i e-tjansten, men kommunen kraver); DoP i Produktinformation; Adress/Postnr/Ort EJ forifyllda; samma kanda lucka som 0114 (del b ritmotor) |
| 0125 Ekerö | Sokigo ByggR | hela profilen saknas | 1 (Intygan-steg) | Mycket nara 0184; 6 FRIVILLIGA eldstadsfalt; 6 bilagerubriker (Situationsplan/Planritning/Fasadritning/Kontrollplan/Fullmakt/Ovriga filtyper); DoP i Ovriga filtyper; byggnadstyp "Annat" (inte "Annan byggnad"); INGEN byggstart; NYTT Intygan-steg med 2 obligatoriska kryss (kostnad + betalningsansvar); Telefon* |

### Avvikelser per omrade

| Omrade | Berorda kommuner | Typ | Kommentar |
|---|---|---|---|
| Profilen saknas helt | Alla 7 | (D) | Ingen av 0126, 0182, 0136, 0120, 0127, 0138, 0125 har JSON i startklart/data/kommuner/ -> las_profil kastar ProfilFel och kundguiden faller tillbaka pa tre generiska steg. Allt nedan forutsatter att profilen laggs in |
| Ny plattform | 0120 V\u00e4rmd\u00f6 | (D)+(N) | service.varmdo.se/ELDSTAD - EGEN e-tj\u00e4nst pa Sokigo-motor, med egna f\u00e4lt (typ av eldstad, typ av kanal, byggnadstyp per del, obligatorisk byggstart, Intygan-steg). Kraver nytt plattform-v\u00e4rde sokigo_varmdo_eldstad och ny grening i startklart/mejl/innehall.py::steg_lista |
| Automatiskt beslut | 0126 Huddinge (val vid fasad=Nej); 0182 Nacka (robot 2-5 min obligatoriskt); 0120 V\u00e4rmd\u00f6 (inom ett dygn utom utanpaliggande) | (T)+(D)+(N) | Tre olika modeller. 0126 har VAL (kunden kan v\u00e4lja). 0182 ger auto-beslut OM paketet \u00e4r komplett. 0120 ger auto-beslut OM rokkanalen \u00e4r inv\u00e4ndig. Guiden m\u00e5ste kommunicera konsekvenserna (0126: ingen Ovriga filtyper/upplysningar vid auto-beslut; 0120: ingen komplettering i efterhand) |
| Obligatoriska bilagor med intyg | 0182 Nacka (Planritning*+Fasadritning*+Kontrollplan* med intygstext) | (T)+(D) | Nytt m\u00f6nster: bilagan kommer tillsammans med ett intyg som kunden m\u00e5ste kryssa. Intyget om fasadritning kr\u00e4ver skorsten \u00f6ver nock OCH minst 1 m \u00f6ver takt\u00e4ckning - samma k\u00e4nda lucka som 0114 (del b ritmotor) |
| Obligatorisk byggstart | 0120 V\u00e4rmd\u00f6 ("Ange datum da arbetet beraknas starta *") | (T)+(D) | 0120 ar enda i fas C som tvingar. Ovriga 6: frivillig eller saknas |
| Ingen byggstart | 0125 Eker\u00f6; 0182 Nacka; 0136 Haninge (dolt vid Installation -> Eldstad + R\u00f6kkanal) | (T)+(D) | Guiden ska inte f\u00f6resl\u00e5 byggstartsdatum f\u00f6r dessa kommuner |
| Intygan-steg | 0125 Eker\u00f6 (2 kryss: kostnadsmedvetenhet + betalningsansvar); 0120 V\u00e4rmd\u00f6 (3 kryss inkl PBL/PBF-foerenligt + 4215 kr) | (T)+(D)+(N) | 0125 och 0120 har egna sista-steg Intygan. Guiden m\u00e5ste beskriva kryssen. 0120 n\u00e4mner avgiften i intyget |
| Sokanderoll placering | 0182 Nacka (Steg 1, f\u00f6rst, inkl "Ombud som privatperson till annan privatperson"); 0126 Huddinge (saknar "Ombud for privatperson"); 0120 V\u00e4rmd\u00f6 (Steg 1 "Jag vill anv\u00e4nda tj\u00e4nsten som *" + kryss "Ombud anv\u00e4nds") | (T)+(D) | Fas A/B hade sokanderoll efter eldstad. 0182 har den f\u00f6rst - kundguiden m\u00e5ste byta ordning. 0126 saknar ombud-rollen (anv\u00e4nder kryss ist\u00e4llet). 0120 har egen variant |
| Inga eldstadsfalt | 0126 Huddinge; 0182 Nacka; 0136 Haninge | (T) | Kundguiden ska inte be om m\u00e4rke/vikt m.m. f\u00f6r dessa. Guiden anv\u00e4nder d\u00e5 bara fritext och bilagor. Not: 0120 har EGNA f\u00e4lt (typ av eldstad, typ av kanal) ist\u00e4llet |
| Sex FRIVILLIGA eldstadsfalt | 0127 Botkyrka; 0138 Tyres\u00f6; 0125 Eker\u00f6 | (D)+(N) | Samma sex falt som 0184 Solna. Ingen *, men guiden bor \u00e4nd\u00e5 fylla dem fran DoP/orderdata |
| Fasadfraga | 0126/0127/0138/0125 "P\u00e5verkas fasad av installationen eller \u00e4ndringen? *"; 0120 "Kommer ny r\u00f6kkanal (skorsten) att installeras utanp\u00e5 byggnadens fasad? *" (villkorad); 0182/0136 saknar fasadfraga | (T)+(D) | Tre varianter. 0120 ar speciell - fragan visas bara vid ny rokkanal, och styr auto-beslut-rutt |
| Byggnadstyp | 0126 (7 alt. inkl Parhus+Radhus); 0182 (9 alt. inkl F\u00f6rr\u00e5d+Garage+Industrilokal); 0136 (13 alt. + Aganderatt/Hyresratt/Bostadsratt-underval, samma som 0183); 0120 (2 separata byggnadsfr\u00e5gor: en f\u00f6r eldstad, en f\u00f6r r\u00f6kkanal; stavfel "Komplentbyggnad"); 0127 (7 alt. inkl Komplementbyggnad/Lokal); 0138 (5 alt.); 0125 (4 alt. inkl "Annat") | (T)+(D) | Sju olika listor. 0120 ar unikt med TV\u00c5 byggnadsfragor (en per del) |
| Bilagor: produktbladsregel | 0126 (inget DoP-falt - Ovriga filtyper, forsvinner vid auto-beslut); 0182 (inget DoP-falt - Ovriga bilagor); 0136 (inget DoP-falt - Ritning 1/2); 0127 (DoP i Produktbeskrivning); 0138 (DoP i Produktinformation); 0125 (DoP i Ovriga filtyper) | (D) | Sex varianter av produktbladsregeln. 0120 \u00e4r enda som har EGNA f\u00e4lt f\u00f6r Prestandadeklaration f\u00f6r eldstad respektive r\u00f6kkanal |
| Kontrollplan-rubrik | 0126 SAKNAS (-> Ovriga filtyper, forsvinner vid auto-beslut); 0182 "Kontrollplan" (med intyg, OBLIGATORISK); 0136 "F\u00f6rslag till kontrollplan" (kommunen kr\u00e4ver); 0120 "F\u00f6rslag till kontrollplan" (OBLIGATORISK, kommunens mall); 0127 "Kontrollplan"; 0138 "F\u00f6rslag till kontrollplan"; 0125 "Kontrollplan" | (D) | 0126 \u00e4r unikt som SAKNAR eget kontrollplansf\u00e4lt. Vid auto-beslut i 0126 finns inget stalle att l\u00e4gga kontrollplanen |
| Sektionsritning | 0136 Haninge (f\u00e4lt finns + kommunen kr\u00e4ver vid ny r\u00f6kkanal); 0138 Tyres\u00f6 (f\u00e4lt finns, kommunen kr\u00e4ver pa sin sida); 0120 V\u00e4rmd\u00f6 (f\u00e4lt finns men ej tvingande) | (D)+(N) | 0136 och 0138 har SAMMA k\u00e4nda lucka som 0114 (del b ritmotor: sektionsritning saknas i generatorn) |
| Max filstorlek | 0120 (45 MB TOTALT, strikt); 0136 (200 MB totalt); 0127/0138/0125/0126 (ingen uppgift); 0182 (ingen uppgift) | (D) | 0120 ar strikt (45 MB totalt - mindre \u00e4n StartKlart-paket kan vara). Guiden b\u00f6r varna |
| Filformat | 0120 (endast PDF); 0136 (endast pdf); 0182 (JPEG/PDF/WORD, inga zip); 0126/0127/0138/0125 (pdf, gif, jpeg, jpg, png, tif, tiff, doc, docx) | (D) | 0120 och 0136 \u00e4r pdf-strikta |
| Kartpunkt | 0182 Nacka FORVALD; 0138 Tyres\u00f6 FORVALD; 0126 ej f\u00f6rvald; 0127 ej f\u00f6rvald; 0125 ej f\u00f6rvald; 0136 ingen karta (sokigo medborgarservice); 0120 ingen karta | (T)+(D) | 0182 och 0138 har FORVALD - samma monster som 0114 |
| Adress/postnr/ort forifyllning | 0138 Tyres\u00f6 EJ forifyllda; ovriga 6 forifyllda | (T) | 0138 kraever att kunden fyller i dessa falt sj\u00e4lv - noteras i guiden |
| Kontaktfalt obligatoriska | 0126 E-post*+Mobil*; 0182 E-post*+Mobil*; 0127 E-post*+Telefon* (Mobil frivillig); 0138 E-post*+Telefon* (Mobil frivillig); 0125 E-post*+Telefon* (Mobil frivillig); 0120 E-post*+Telefon*; 0136 inga * (Telefon+E-postadress frivilliga) | (D) | Mobil vs Telefon skiljer mellan Sokigo ByggR-kommuner |
| Bilaga-rubrik (icke-standard) | 0127 Fotografi+Produktbeskrivning; 0138 Produktinformation+Ovrigt+Forslag till kontrollplan; 0125 Fullmakt; 0136 Ritning 1+Ritning 2; 0120 Firmatecknare+Prestandadeklaration f\u00f6r eldstad+Prestandadeklaration f\u00f6r r\u00f6kkanal | (D) | Varje kommun har sin egen bilagerubrik-palett |

### Kraver kodandring i kundguide.py / nya falt (MATRIS)

Utover Fas A/B-gjort m\u00e5ste foljande hanteras for fas C:

1. Ny plattform sokigo_varmdo_eldstad (0120 V\u00e4rmd\u00f6): EGEN e-tj\u00e4nst service.varmdo.se/ELDSTAD. Kraver ny grening i steg_lista. Nya f\u00e4lt: typ av eldstad, typ av kanal, byggnadstyp per del. Obligatorisk byggstart. Intygan-steg med 3 kryss. "En eldstad per \u00e4rende" - konflikt med flertal ritningar.
2. Nytt falt etjanst_svar.auto_beslut_val (0126 Huddinge): villkorat p\u00e5 fasadfraga_svar == Nej, med alternativ "handl\u00e4ggare" eller "automatiskt beslut". Vid auto-beslut \u00f6ppnas Fasadritning*+Planritning* som tvingande och Ovriga filtyper/Ovriga upplysningar F\u00d6RSVINNER. Beslut Max 756: rekommenderar guiden auto-beslut eller inte?
3. Nytt falt etjanst_svar.auto_beslut (0182 Nacka): typ=robot, tid 2-5 min. Villkorat p\u00e5 komplett paket. Guiden informerar om vad roboten kr\u00e4ver.
4. Nytt falt etjanst_svar.bilaga_intyg (0182 Nacka): lista med {bilaga, text, tvingande}. Guiden ska visa intygstexten vid respektive bilaga och be kunden kryssa. Samma 1-m-over-tacktaktning-intyg som 0114 (del b lucka).
5. Nytt falt etjanst_svar.intygan_steg (0120 V\u00e4rmd\u00f6; 0125 Eker\u00f6): lista med kryss som kunden m\u00e5ste kryssa p\u00e5 sista steget. 0120 har 3 kryss (korrekthet + PBL/PBF + avgift 4215 kr); 0125 har 2 kryss (kostnadsmedvetenhet + betalningsansvar).
6. Nytt falt etjanst_svar.sokanderoll_steg (0182 Nacka; 0120 V\u00e4rmd\u00f6): placering="forst", alternativ (inkl 'Ombud som privatperson till annan privatperson' f\u00f6r 0182). Fas A/B hade sokanderoll efter eldstadssidan.
7. Nytt falt etjanst_svar.fasadfraga_villkor (0120 V\u00e4rmd\u00f6): "vid ny r\u00f6kkanal". Fasadfr\u00e5gan visas bara vid ny r\u00f6kkanal och styr fasadritning-tvingande + auto-beslut-rutt.
8. Nytt falt etjanst_svar.en_pdf_per_kategori (0120 V\u00e4rmd\u00f6): bool. Kundguiden m\u00e5ste informera om att varje kategori bara accepterar en PDF.
9. Byggnadstyp per del (0120 V\u00e4rmd\u00f6): etjanst_svar.falt inkluderar b\u00e5de "Vilken typ av byggnad ska eldstaden placeras i?" och "Vilken typ av byggnad ska r\u00f6kkanalen installeras i?" - 0120 har tv\u00e5 svar, inte ett.
10. Eldstadsfalt-tabellen (fran 716 punkt 1) ska anvandas f\u00f6r 0127/0138/0125 (falt FRIVILLIGA men hj\u00e4lpsamt).
11. Sektionsritning som bilagfalt i 0136/0138/0120 - kommunen kraver i 0136 vid ny r\u00f6kkanal och i 0138 enligt kommunens sida; samma k\u00e4nda lucka som 0114 (del b ritmotor).

### Ordning for genomforande

1. Steg 1 - enbart (D), direkt i profilen (minsta risk):
   - 0127.json (Botkyrka): nara 0184 Solna, bara sex FRIVILLIGA f\u00e4lt + Fotografi/Produktbeskrivning + Telefon* i st\u00e4llet f\u00f6r Mobil*. Ingen kodandring.
   - 0138.json (Tyres\u00f6): nara 0184, l\u00e4gg till kartpunkt_forvald=true, Adress/Postnr/Ort ej forifyllda. Ingen kodandring.
2. Steg 2 - (D)+(T)+(N) begransat:
   - 0125.json (Eker\u00f6): nara 0184 men NYTT Intygan-steg med 2 kryss.
   - 0126.json (Huddinge): inga eldstadsf\u00e4lt, tre bilagef\u00e4lt, NYTT auto-beslut-val - kraver Beslut Max om guiden ska rekommendera auto-beslut.
   - 0136.json (Haninge): plattform=sokigo_medborgarservice (fas B-arbetet redan gjort), bara egen bilagelista.
3. Steg 3 - (D)+(N), st\u00f6rre:
   - 0182.json (Nacka): sokanderoll-steg FORST, 3 obligatoriska bilagor med intyg, 1-m-over-tacktaktning-intyg (0114 del b-lucka).
   - 0120.json (V\u00e4rmd\u00f6): NY plattform, nya f\u00e4lt per del, obligatorisk byggstart, Intygan-steg, en PDF per kategori (45 MB totalt - risk att StartKlart-paket \u00f6verskrider).

### Valbara utan ritmotor del b

- Direkt valbara (ingen sektionsritning/gavelfasad kr\u00e4vs av kommunen): 0127 Botkyrka, 0125 Eker\u00f6, 0126 Huddinge (inget sektionsritningsf\u00e4lt alls).
- Ej valbara förrän ritmotor del b (sektion/gavelfasad): 0136 Haninge, 0138 Tyresö (båda kräver sektionsritning), 0182 Nacka (intyg om skorsten över nock + >=1 m över taktäckning), 0120 Värmdö (obligatorisk prestandadeklaration men ingen sektionsritning - kan vara valbar utan del b om fasad=invändig).

---

## 0126 Huddinge

E-tjanst: bygg.huddinge.se/HUD-BYGG-PBL (Sokigo ByggR, samma motor som Solna 0184). Steg: 1 Typ ansokan - 2 Valj fastighet - 3 Fastighetsinfo - 4 Vad - 5 Eldstad - 6 Bilagor - 7 Sokanderoll - 8 Kontakt - 9 Ovrig info - 10 Sammanfattning. Sista knapp: Slutfor.

| Omrade | E-tjansten 2026-12-02 | Profil/guide idag | Avvikelse | Forslag |
|---|---|---|---|---|
| Profilen saknas | Inget | - | ja | (D) Lagga in startklart/data/kommuner/0126.json enligt forslag_0126.json |
| Inga eldstadsfalt | - | Inget | nej (fas B visade att 0183/0139/0187 ocks\u00e5 saknar) | - |
| Fasadfraga | "Paverkas fasad av installationen eller andringen? *" Ja/Nej | Inget | ja | (T)+(D) som 0184 |
| Automatiskt beslut-val (NY) | Vid fasad=Nej: val "automatiskt beslut" eller "handlaggare". Auto-beslut tvingar Fasadritning*+Planritning* och tar bort Ovriga filtyper/Ovriga upplysningar | Inget | ja | (T)+(N)+(D) nytt auto_beslut_val med villkor fasadfraga_svar=Nej. Beslut Max 756: rekommenderar guiden auto eller inte? |
| Byggnadstyp | Enbostadshus/Tvabostadshus/Parhus/Fritidshus/Radhus/Flerbostadshus/Annan byggnad | Inget | ja | (T)+(D) default "Enbostadshus" |
| Bilagor | Fasadritning/Planritning/Ovriga filtyper (bara 3 falt); vid auto-beslut: Fasadritning*+Planritning*, inga Ovriga | Grundprofil bred | ja | (D) bilagor._ordning kort; (T) steg-text f\u00f6rklarar varianterna |
| Inget separat Kontrollplan-falt | - | Grundprofil har | ja | (D) kontrollplan i \u00f6vriga.dokument; (T) nota att kontrollplan laggs d\u00e4r (och inte alls vid auto-beslut) |
| Inget separat DoP-falt | - | Grundprofil har | ja | (D) DoP i ovriga.dokument; (T) nota |
| Inget separat Situationsplan-falt | - | Grundprofil har | ja | (D) Situationsplan i \u00f6vriga.dokument (eller utel\u00e4mnad vid auto-beslut) |
| Filtyper | pdf, gif, jpeg, jpg, png, tif, tiff, doc, docx | Grundprofil bred | nej | - |
| Ingen "Ombud for privatperson" | bara Privatperson/Foretag | Grundprofil har tre alt. | ja | (T)+(D) ombud_kryssfraga=true (anvand kryss "Vill du ange ett ombud for ditt arende?") |
| Inget Medsokande-falt | - | Grundprofil har | ja | (D) medsokande_tvingande=false |
| E-post + Mobil obligatoriska | bada * | Grundprofil valfria | ja | (T)+(D) epost_tvingande+mobil_tvingande |
| Fakturamottagare | Samma person/Annan privat/Annan foretag * | Inget | ja | (T)+(D) default "Samma person" |
| Byggstart | Frivillig | Inget | ja | (T) datumforslag, ej tvingande |
| Sista knapp | "Slutfor" | Guide saknar | ja | (T) Steg-text |

Kommentar: 0126 är ett komplext fall: enkelt flöde men NYTT auto-beslut-val med villkor. Vid auto-beslut kan kunden inte skicka med kontrollplan, DoP eller situationsplan. Eftersom StartKlart levererar alla dessa som egna PDF:er måste guiden rekommendera "handläggare" om kunden vill ha med det fulla paketet. Beslut Max 756 behövs.

## 0182 Nacka

E-tjanst: stadsbyggnad.nacka.se/SB-PBL (Sokigo ByggR). Steg: 1 Sokanderoll (FORST) - 2 Valj fastighet - 3 Fastighetsinfo (FORVALD kartpunkt) - 4 Vad - 5 Eldstad - 6 Bilagor (med intyg) - 7 Kontakt - 8 Ovrig info - 9 Sammanfattning. Sista knapp: Slutfor + BankID-signering.

| Omrade | E-tjansten 2026-12-02 | Profil/guide idag | Avvikelse | Forslag |
|---|---|---|---|---|
| Profilen saknas | Inget | - | ja | (D) Lagga in 0182.json enligt forslag_0182.json |
| AUTOMATISKT BESLUT | "en robot granskar anmalan och skickar ett beslut inom fem minuter" (Steg 5 "inom tva minuter") | Inget | ja | (T)+(D) auto_beslut.typ=robot, tid 2-5 min |
| Sokanderoll placering (NY) | Steg 1 (FORST, fore fastighet): Privatperson/Ombud som privatperson till annan privatperson/Foretag | Fas A/B hade sokanderoll efter eldstad | ja | (T)+(N) sokanderoll_steg.placering=forst, alternativ inkl Ombud-privatperson |
| Forvald kartpunkt | Ja (koordinat visas, Ta bort punkt / Ga till punkt i kartan) | Inget | ja | (D) kartpunkt_forvald=true |
| Atgard | "Eldstad och rokkanal" (ej bara "Eldstad") | Grundprofil "Eldstad" | ja | (D) atgard.val="Eldstad och rokkanal" |
| Ingen fasadfraga | - | Inget | nej | - |
| Inga eldstadsfalt | - | Inget | nej | - |
| Byggnadstyp | Enbostadshus/Flerbostadshus/Fritidshus/Forrad/Garage/Rad-kedjehus/Industrilokal/Tvabostadshus/Annan byggnad | Inget | ja | (T)+(D) default "Enbostadshus" |
| Bilagor med intyg (NY) | Planritning* (intyg: markerat ut eldstadens placering) + Fasadritning* (intyg: skorstenens placering utsatt, over nock och minst 1 m over taktackning) + Kontrollplan* (intyg: anpassad till atgarden) + Ovriga bilagor (frivilligt) | Grundprofil bred | ja | (T)+(N)+(D) bilaga_intyg-lista. Intyget om >=1 m over taktackning = samma kanda lucka som 0114 (del b ritmotor) |
| Format | JPEG, PDF, WORD (inga zip-filer) | Grundprofil bred | ja | (D) filtyper=[pdf, jpeg, doc, docx] |
| Inget DoP-falt | DoP -> Ovriga bilagor | Grundprofil har | ja | (D) dokument-listor per falt |
| Ingen Situationsplan-falt | Situationsplan -> Ovriga bilagor | Grundprofil har | ja | (D) dokument-listor per falt |
| Ingen byggstart | - | Inget | nej | - |
| Fakturamottagare + Medsokande | Bada tvingande | Inget | ja | (T)+(D) som 0184 |
| Kontakt | Mobil* (inte Telefon) + E-post* | Inget | ja | (D) mobil_tvingande |
| Sista knapp | "Slutfor" + BankID-signering pa nasta sida | Guide saknar | ja | (T) Steg-text f\u00f6rklarar bada stegen |

Kommentar: 0182 har AUTOMATISKT BESLUT som default. Tre bilagor med intyg ersätter uppladdningsformuläret. Intyget om skorsten >=1 m över taktäckning + över nock är samma 0114-lucka (del b ritmotor). Sökanderoll-steget är först - kundguiden måste byta ordning i guiden. BankID-signering efter Slutför ger två sista steg.

## 0136 Haninge

E-tjanst: metjanster.haninge.se (Sokigo Medborgarservice, SAMMA plattform som 0183/0139/0187). Deklarationssidan IDENTISK med 0183. Steg: 1 Sok fastighet - 2 Anmalan - 3 Begarda handlingar - 4 Personuppgifter. Sista knapp: Ansok. Sidbyten 10-20 s.

| Omrade | E-tjansten 2026-12-02 | Profil/guide idag | Avvikelse | Forslag |
|---|---|---|---|---|
| Profilen saknas | Inget | - | ja | (D) Lagga in 0136.json enligt forslag_0136.json |
| Plattform | sokigo_medborgarservice (som 0183) | Grundprofil ingen | ja | (D) plattform=sokigo_medborgarservice |
| Deklarationssida | IDENTISK med 0183/0139/0187: Anmalan avser Installation->Eldstad+Rokkanal, Typ av byggnad Enbostadshus->Aganderatt | Inget | ja | (D) Kopiera fran 0183 |
| Byggstart | INGET byggstartsfalt syntes (vid Installation->Eldstad+Rokkanal) | Inget | ja | (D) byggstart=null |
| Bilagor | Situationsplan/Forslag till kontrollplan/Planritning/Fasadritning/Sektionsritning/Markplaneringsritning/Ritning 1/Ritning 2 (8 falt) | Grundprofil bred | ja | (D) Egen bilagelista |
| Sektionsritning | Falt finns; kommunens sida KRAVER vid ny rokkanal (skorstenens hojd over tacktaktning+nock) | Grundprofil saknar | ja | (D)+(N) lage=kravs_om_ny_rokkanal; samma kanda lucka som 0114 (del b ritmotor) |
| Prestandadeklaration | SAKNAS som eget falt | Grundprofil har | ja (D) | (D) DoP i Ritning 1/2 (nota i guiden) |
| Produktblad | SAKNAS som eget falt | Grundprofil har plats | ja (D) | (D) Produktblad via Ritning 1/2 |
| Filregler | Endast pdf, 200 MB totalt | Grundprofil "kalla_saknas" | ja | (D) max_mb_totalt=200, filtyper=[pdf] |
| Laddtid | 10-20 s mellan stegen (visa gang hangde en bred sokning) | Guide saknar | ja | (T) Steg-text varnar kunden "vanta pa nasta sida, klicka inte om" |
| Testadress | Smadalarovagen-trafarna vid bred sokning; adressokning rekommenderas; en fastighet hang (DALARO 7:18 fungerade) | - | - | (T) nota "sok pa exakt adress" |
| Fakturamottagare | Kryss "Samma som sokande" | Inget | ja | (T) Standard |
| Medsokande | Kryss "Lagg till medsokande" | Inget | ja | (T) Standard nej |
| Kontaktfalt | Telefon och E-postadress fria (inga *) | Grundprofil | ja (minor) | (T) nota |
| Sista knapp | "Ansok" (efter Personuppgifter) | Inget | ja | (T) Steg-text |

Kommentar: 0136 är "kopia av 0183-monstret" med egen bilagelista (8 fält). Skiljer sig mest från 0183 i att har Sektionsritning + Markplaneringsritning. Kommunen kräver sektionsritning för rökkanalens dragning + skorstenens höjd - samma 0114-lucka (del b ritmotor). Sidbyten är långsamma.

## 0120 Värmdö

E-tjanst: service.varmdo.se/ELDSTAD - EGEN e-tjanst "Anmalan av ny eller andring i eldstad/rokkanal" (Sokigo-motor). Steg: 1 Typ av sokande - 2 Dina uppgifter - 3 Valj fastighet - 4 Fastighetsinfo - 5 Typ av anmalan - 6 Installera ny eldstad - 7 Installera ny rokkanal - 8 Bilagor - 9 Intygan - 10 Sammanfattning. Sista knapp: Slutfor.

| Omrade | E-tjansten 2026-12-02 | Profil/guide idag | Avvikelse | Forslag |
|---|---|---|---|---|
| Profilen saknas | Inget | - | ja | (D) Lagga in 0120.json enligt forslag_0120.json |
| NY plattform (sokigo_varmdo_eldstad) | EGEN e-tjanst service.varmdo.se/ELDSTAD med egna f\u00e4lt | Grundprofil anger ingen plattform | ja | (D)+(N) ny plattform + ny grening i steg_lista |
| "En eldstad per \u00e4rende" | "Observera att du endast kan anm\u00e4la en eldstad per \u00e4rende." | Grundprofil tillater flera | ja | (T)+(D) nota; en_eldstad_per_arende=true |
| AUTO-BESLUT | Inom ett dygn utom vid utanpaliggande rokkanal | Inget | ja | (T)+(D) auto_beslut |
| Ingen komplettering i efterhand | Paketet MASTE vara komplett | Grundprofil antar komplettering | ja | (T)+(D) ingen_komplettering=true; (T) extra tydligt i guiden |
| 5 obligatoriska bilagetyper (vid ny eldstad+ny invandig rokkanal) | Forslag till kontrollplan, Planritning, Prestandadeklaration f\u00f6r eldstad, Prestandadeklaration f\u00f6r rokkanal, Situationsplan (validering: "Det saknas filtyper...") | Grundprofil bred | ja | (D) bilagor.falt med lage=kravs; (T) varning |
| Fasadritning villkorad | "Kommer ny rokkanal (skorsten) att installeras utanp\u00e5 byggnadens fasad? *" styr; fasadritning kraevs INTE naar rokkanalen inte \u00e4r utanpa fasaden | Grundprofil "kravs_om_ny_skorsten" | ja | (D) fasadritning.lage=kravs_om_utanpa_fasad |
| Byggstartsdatum (OBLIGATORISKT) | "Ange datum da arbetet beraknas starta *" (datumvaljare) | Inget | ja | (T)+(D) byggstart.tvingande=true |
| Intygan-steg (NY) | 3 kryss *: uppgifter korrekta; atgarden forenlig med PBL 8 kap 4 S/PBF 3 kap 8 S; medveten om avgift 4215 kr | Inget | ja | (T)+(N)+(D) intygan_steg med 3 kryss |
| Egna byggnadsfragor (NY) | TVA byggnadsfragor: 1) typ av byggnad f\u00f6r eldstad 2) typ av byggnad f\u00f6r rokkanal (stavfel "Komplentbyggnad"); typ av eldstad; typ av kanal | Fas B hade EN byggnadsfraga | ja | (N)+(D) falt med flera byggnadsfragor |
| Max filstorlek (strikt) | 45 MB TOTALT, endast PDF, en PDF per kategori, varje ritning separat | Grundprofil bred | ja | (D) max_mb_totalt=45, filtyper=[pdf], en_pdf_per_kategori=true |
| Avgift i produkten | 4215 kr (bekraftat i intygan-steg) | - | - | (D) avgift_kr=4215 - citeras bara dar den stod i kartlaggningen |
| Fakturamottagare | Samma som sokande/Annan | Inget | ja | (T)+(D) default |
| Inget Medsokande-falt | - | Grundprofil har | ja | (D) medsokande_tvingande=false |
| Kontakt | Telefon* + E-postadress* obligatoriska | Grundprofil | ja | (T)+(D) telefon_tvingande+epost_tvingande |
| Fastighetssokning | INGEN autocomplete, exakt beteckning (t.ex. Oesby 1:90) eller adress | - | - | (T) nota "sok exakt" |
| Sista knapp | "Slutfor" | Guide saknar | ja | (T) Steg-text |

Kommentar: 0120 är den SVÅRASTE av fas C. En helt ny plattform (EGEN e-tjänst Värmdö), strikt 45 MB totalt (StartKlart-paket kan överskrida), ingen komplettering i efterhand, obligatorisk byggstart, Intygan-steg med 3 kryss, två byggnadsfrågor (en per del), villkorad fasadfråga som styr auto-beslutsrutt. Beslut Max 756: hur reder guiden ut "en eldstad per ärende"?

## 0127 Botkyrka

E-tjanst: service.botkyrka.se/BYGGPBL (Sokigo ByggR, samma motor som Solna 0184/Huddinge 0126). Steg: 1 Typ ansokan - 2 Valj fastighet - 3 Fastighetsinfo - 4 Vad - 5 Eldstad - 6 Bilagor - 7 Sokanderoll - 8 Kontakt - 9 Ovrig info - 10 Sammanfattning. Sista knapp: Slutfor.

| Omrade | E-tjansten 2026-12-02 | Profil/guide idag | Avvikelse | Forslag |
|---|---|---|---|---|
| Profilen saknas | Inget | - | ja | (D) Lagga in 0127.json enligt forslag_0127.json |
| Fasadfraga | "Paverkas fasad av installationen eller andringen? *" Ja/Nej | Inget | ja | (T)+(D) som 0184 |
| Fritext | "Beskriv andring i fritext" (FRIVILLIG) | Inget | ja | (T) Standardbeskrivning |
| Eldstadsfalt | 6 FRIVILLIGA (samma sex som 0184) | Inget | ja | (N) Eldstadsfalt-tabell |
| Byggnadstyp | Enbostadshus/Tvabostadshus/Flerbostadshus/Fritidshus/Komplementbyggnad/Lokal/Annan byggnad | Inget | ja | (T)+(D) default "Enbostadshus" |
| Bilagor | Situationsplan/Kontrollplan/Planritning/Fasadritning/Fotografi/Produktbeskrivning/Ovriga filtyper | Grundprofil bred | ja | (D) bilagor._ordning + falt-definitioner |
| Produktbladsregel | Inget DoP-falt; DoP eldstad+skorsten i Produktbeskrivning | Grundprofil har | ja | (D) bilagor.falt[produktbeskrivning].dokument=[dop_eldstad, dop_skorsten, ...] |
| Fotografi | Eget bilagfalt (ej obligatoriskt) | Grundprofil saknar | ja | (D) nytt bilagfalt |
| Mattsatt skorstenshojd (kommun) | Kommunens sida kraever mattsatt skorstenens bredd och hojd pa fasadritningen | Grundprofil "fasad" generiskt | ja | (T)+(D) fasad_text fortydligas; samma lucka som 0114 fast mindre krav |
| Fakturamottagare | Samma person/Annan privatperson/Annan foretag * | Inget | ja | (T)+(D) default "Samma person" |
| Medsokande | Ja/Nej * | Inget | ja | (T)+(D) default "Nej" |
| Byggstart | Frivillig | Inget | ja | (T) datumforslag |
| Kontakt | E-post* + Telefon* (Mobil frivillig; MOtSATT 0184) | Inget | ja | (D) telefon_tvingande=true |
| Sista knapp | "Slutfor" | Guide saknar | ja | (T) Steg-text |

Kommentar: 0127 är enklast i fas C - samma monster som 0184 Solna. Enda skillnaderna: byggnadstyper har Komplementbyggnad+Lokal, egen bilagerubrik Fotografi, Telefon* (inte Mobil*), och DoP läggs under Produktbeskrivning (inte Produktinformation). Kommunen kräver måttsatt skorstenshöjd+bredd på fasadritning.

## 0138 Tyresö

E-tjanst: minut.tyreso.se/TYR-BYGG-PBL (Sokigo ByggR, samma motor som 0184/0127). Steg: 1 Typ ansokan - 2 Valj fastighet - 3 Fastighetsinfo (FORVALD kartpunkt) - 4 Vad - 5 Eldstad - 6 Bilagor - 7 Sokanderoll - 8 Kontakt - 9 Ovrig info - 10 Sammanfattning. Sista knapp: Slutfor.

| Omrade | E-tjansten 2026-12-02 | Profil/guide idag | Avvikelse | Forslag |
|---|---|---|---|---|
| Profilen saknas | Inget | - | ja | (D) Lagga in 0138.json enligt forslag_0138.json |
| Forvald kartpunkt | Ja | Inget | ja | (D) kartpunkt_forvald=true |
| Fasadfraga | "Paverkas fasad av installationen eller andringen? *" Ja/Nej | Inget | ja | (T)+(D) som 0184 |
| Eldstadsfalt | 6 FRIVILLIGA (samma sex) | Inget | ja | (N) Eldstadsfalt-tabell |
| Byggnadstyp | Enbostadshus/Tvabostadshus/Fritidshus/Flerbostadshus/Annan byggnad | Inget | ja | (T)+(D) default "Enbostadshus" |
| Bilagor | Situationsplan/Planritning/Sektionsritning/Fasadritning/Produktinformation/Ovrigt/Forslag till kontrollplan/Ovriga filtyper (8 falt) | Grundprofil bred | ja | (D) bilagor._ordning |
| Sektionsritning (kommunen kraver) | Falt finns (ej obligatoriskt i e-tjansten); kommunens sida kraver sektionsritning for rokkanalens strackning | Grundprofil saknar | ja | (D)+(N) lage=valfri (e-tjansten); kundguide_noter papekar att kommunen ber om det; samma 0114-lucka (del b ritmotor) |
| Produktbladsregel | Inget DoP-falt; DoP i Produktinformation | Grundprofil har | ja | (D) bilagor.falt[produktinformation].dokument |
| Adress/Postnummer/Ort | EJ forifyllda (bara Personnummer/Fornamn/Efternamn) | Grundprofil antar forifyllt | ja | (T)+(D) adress_forifylld=false; (T) nota |
| Kontakt | E-post* + Telefon* (Mobil frivillig) | Inget | ja | (D) telefon_tvingande=true |
| Fakturamottagare + Medsokande | Bada * | Inget | ja | (T)+(D) som 0184 |
| Byggstart | Frivillig | Inget | ja | (T) datumforslag |
| Sista knapp | "Slutfor" | Guide saknar | ja | (T) Steg-text |

Kommentar: 0138 \u00e4r nast enklaste fallet - samma monster som 0184/0127. Skillnader: forvald kartpunkt (som 0114/0182), Adress/Postnr/Ort EJ forifyllda (kunden fyller sj\u00e4lv), DoP i Produktinformation (som 0184), extra bilagerubrik Ovrigt, Telefon* (inte Mobil*). Sektionsritning finns i e-tjansten men inget * - kommunen kraver den; samma 0114-lucka (del b ritmotor).

## 0125 Ekerö

E-tjanst: etjanster.ekero.se/EKE-BYGG-PBL (Sokigo ByggR, samma motor som 0184/0127). Steg: 1 Typ ansokan - 2 Valj fastighet - 3 Fastighetsinfo - 4 Vad - 5 Eldstad - 6 Bilagor - 7 Sokanderoll - 8 Kontakt - 9 Ovrig info (INGEN byggstart) - 10 Intygan - 11 Sammanfattning. Sista knapp: Slutfor.

| Omrade | E-tjansten 2026-12-02 | Profil/guide idag | Avvikelse | Forslag |
|---|---|---|---|---|
| Profilen saknas | Inget | - | ja | (D) Lagga in 0125.json enligt forslag_0125.json |
| Fasadfraga | "Paverkas fasad av installationen eller andringen? *" Ja/Nej | Inget | ja | (T)+(D) som 0184 |
| Eldstadsfalt | 6 FRIVILLIGA (samma sex) | Inget | ja | (N) Eldstadsfalt-tabell |
| Byggnadstyp | Enbostadshus/Flerbostadshus/Tvabostadshus/Annat (inget "Annan byggnad") | Inget | ja | (T)+(D) default "Enbostadshus"; notera "Annat" |
| Bilagor | Situationsplan/Planritning/Fasadritning/Kontrollplan/Fullmakt/Ovriga filtyper (6 falt) | Grundprofil bred | ja | (D) bilagor._ordning |
| Inget DoP/produktfalt | DoP+produktblad -> Ovriga filtyper | Grundprofil har plats | ja | (D) ovriga.dokument utokas |
| Fullmakt | Eget bilagfalt | Grundprofil saknar | ja | (D) nytt bilagfalt |
| INGEN byggstart | - | Inget | ja | (D) byggstart=null |
| Intygan-steg (NY) | Steg 10: 2 obligatoriska kryss - "Jag ar medveten om att min ansokan medfor en kostnad." och "Jag ar medveten om att det ar jag som ansoker som ansvarar for att fakturan betalas." | Inget | ja | (T)+(N)+(D) intygan_steg med 2 kryss |
| Fakturamottagare + Medsokande | Bada * | Inget | ja | (T)+(D) som 0184 |
| Kontakt | E-post* + Telefon* | Inget | ja | (D) telefon_tvingande=true |
| Sista knapp | "Slutfor" (efter Forhandsgranska) | Guide saknar | ja | (T) Steg-text |

Kommentar: 0125 \u00e4r nast enklaste fallet - samma monster som 0184/0127. Skillnader: byggnadstyp "Annat" (inte "Annan byggnad"), bara 6 bilagerubriker (inkl Fullmakt), DoP i Ovriga filtyper, INGEN byggstart, nytt Intygan-steg med 2 obligatoriska kryss, Telefon* (inte Mobil*).

---

## Slutsats / vagval till 2026-12-03 (dagchatten)

### Prioritet 1 - enbart (D), laggs in direkt i profilen

- 0127.json (Botkyrka): nara 0184 Solna. Enda extra: Fotografi-f\u00e4lt, Telefon*, Produktbeskrivning i st\u00e4llet f\u00f6r Produktinformation. Ingen kodandring.
- 0138.json (Tyres\u00f6): nara 0184. Enda extra: forvald kartpunkt, Adress ej forifylld, Ovrigt-f\u00e4lt. Ingen kodandring.
- 0136.json (Haninge): plattform=sokigo_medborgarservice (redan arbetad for 0183). Enda extra: egen bilagelista (8 f\u00e4lt). Ingen kodandring.

### Prioritet 2 - (D)+(T)+(N), begransat

- 0125.json (Ekero): NY Intygan-steg med 2 kryss. Kraever ny grening i kundguide + ny falt i profilen.
- 0126.json (Huddinge): NY auto_beslut_val med villkor; eventuell Beslut Max om guiden rekommenderar auto eller handlaggare.

### Prioritet 3 - (D)+(N), st\u00f6rre

- 0182.json (Nacka): sokanderoll_steg FORST (byter ordning i guiden), 3 bilaga-intyg (med 1-m-over-tacktaktning-lucka fran 0114). Lugnt s\u00e5 l\u00e4nge ritmotor del b inte \u00e4r klar: markera som ej valbar.
- 0120.json (V\u00e4rmd\u00f6): NY plattform (sokigo_varmdo_eldstad) med flera egna f\u00e4lt (typ av eldstad, typ av kanal, tv\u00e5 byggnadsfragor), obligatorisk byggstart, Intygan-steg, en PDF per kategori, 45 MB totalt. Beslut Max om "en eldstad per \u00e4rende".

### Slutsats av fas C

Dagchattens genomforande blir (D)-arbete fur 3 kommuner (0127, 0138, 0136), (D)+(N) begransat for 2 kommuner (0125, 0126 - plus Beslut Max for 0126), och (D)+(N) stort for 2 kommuner (0182, 0120). Samma 0114-lucka (del b ritmotor) blockerar 4 av 7 kommuner fran att bli valbara (0136 kraver sektion; 0138 kraver sektion; 0182 kraver intyg om hojd; 0120 kan bli valbar om fasad=inv\u00e4ndig). 0127, 0125 och 0126 (med handlaggarval) ar valbara direkt efter profilen.

