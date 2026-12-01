# Session 716 - Diff: inloggad kartlaggning 2026-11-30 mot profiler + kundguide

Underlag for session 717. Jamforelsen gors mot:
- `output/spec/kartlaggning_<kod>_2026-11-30.md` (e-tjansten 2026-11-30)
- `startklart/data/kommuner/<kod>.json` (kommunprofil) + `startklart/data/byggr/<kod>.json`
- `output/kartlaggning_716/guide_<kod>.txt` (kundguidens steg for standardfall ny braskamin + ny skorsten, generad via `startklart/generators/kundguide.py::_bygg_steg`).

Markering per forslag:
- (T) = text kunden ser i guiden
- (D) = data/regel i profil-JSON eller byggr-JSON
- (N) = ny funktion i koden (t.ex. ny falttyp i kundguide.py)

## Oversikt

### Avvikelser per kommun
| Kommun | Avvikelser totalt | Varav (N) kraver kodandring | Kommentar |
|---|---|---|---|
| 0160 Taby | 5 | 1 | Eldstadsfalt listade utan farvarden; byggnadstyp, fasad-fraga, byggstart saknas i guide |
| 0115 Vallentuna | 4 | 1 | Sex obligatoriska eldstadsfalt; fasad-fraga; byggnadstyp; fritext OBLIGATORISK |
| 0188 Norrtalje | 5 | 1 | Sex obligatoriska eldstadsfalt; byggnadstyp (inkl. Fritidshus); fritext obligatorisk; byggstartsdatum; "Mina ombud"-fras for fas 2 |
| 0117 Osteraker | 6 | 1 | Sex obligatoriska fait; Mobil obligatorisk (ej Telefon); ingen byggnadstypfraga; fasad-fraga; byggstart; kartpunkt utan forval |
| 0162 Danderyd | 5 | 1 | Endast "Tilluftsintag *" obligatoriskt + fritext *; byggnadstyp inkl. Forrad/Garage/Carport; EN ritning per PDF; fasad-fraga |
| 0123 Jarfalla | 6 | 1 | FEM obligatoriska fait (saknar installator); byggnadstyp utan Tvabostadshus; "Ev kommentar *"; Mobil obligatorisk; byggstart; fasad-fraga |
| 0163 Sollentuna | 5 | 1 | Sex obligatoriska fait; kartpunkt utan forval; max 100 MB totalt; fasad-fraga; byggnadstyp (inkl. Tvabostadshus) |
| 0186 Lidingo | 5 | 1 | Sex obligatoriska fait; kartpunkt utan forval; fasad-fraga; byggnadstyp; byggstart |
| 2380 Ostersund | 7 | 2 | SJU obligatoriska fait (eldstad + rokkanal separat); sotarprotokoll-kryss; byggstart TVINGANDE; EN ritning per fil; kartpunkt utan forval; fasad-fraga; byggnadstyp inkl. Rad/kedjehus |
| 2580 Lulea | 5 | 2 | Referens * tvingande; "Ange rum *" tvingande; fastighetsbeteckning skrivs manuellt; "Uppdatera kontaktuppgifter" avkryssas; byggnadstyp "En- eller tvabostadshus" |

### Avvikelser per omrade
| Omrade | Berorda kommuner | Typ | Kommentar |
|---|---|---|---|
| Eldstadsfalt med fardiga svar (6-7 st) | 0115, 0117, 0123, 0163, 0186 (6 falt); 0188 (6 falt); 2380 (7 falt); 0162 (1 falt) | (N)+(D) | Ingen profil har i dag fardiga varden for marke/modell, vikt, konstruktion, installator, forbranningsluft, tilluftsintag. Guiden visar bara steg "Fyll i uppgifter" utan tabell om `etjanst_falt=[]`. Krav ny falttyp + datakalla (DoP/orderdata) |
| Fritext eldstad (* obligatorisk) | 0115, 0188, 0117, 0162, 0123, 0163, 0186, 2380 | (N)+(D) | Kundguiden saknar standardtext att klistra in. Jarfalla heter faltet "Ev kommentar *" |
| Fasad-fraga (Ja/Nej) | 0160, 0115, 0117, 0162, 0123, 0163, 0186, 2380 | (T) | Profilerna har mappning (`fasad_paverkas.mappning`) men guiden visar inget svar till kunden. Vid ny skorsten utanpaliggande = Ja; invandig/befintlig = Nej |
| Byggnadstyp (exakta alternativ) | Alla 10 | (T)+(D) | Varje kommun har olika listor (0188 har Fritidshus, 2380 har Rad/kedjehus, 0123 saknar Tvabostadshus, 0117 saknar byggnadstypfraga, 2580 har "En- eller tvabostadshus"). Guiden saknar farval |
| Kartpunkt utan forval | 0117, 0163, 0186, 2380 | (T) | Steg-texten i `innehall.py` for dessa kommuner namner "klicka pa huset" / "klicka pa aktuell byggnad" men det ar inkonsekvent. 0160, 0115 har forvald punkt |
| "Sok fastighet"-kryss (entreprenor) | 0188, 0115, 0117, 0162, 0123, 0163, 0186, 2380 | (T) | Guiden maste saga att man kryssar "Sok fastighet" nar man inte ager fastigheten. Berors i fas 2 |
| Onskat byggstartsdatum | 0188 (*, ej enforce), 0117 (*, ej enforce), 0123 (*, ej enforce), 0186 (*, ej enforce), 2380 (TVINGANDE) | (T)+(N) | Guiden kan foresla datum = startbesked + marginal. 2380 kraver ÅÅÅÅ-MM-DD |
| Mobil obligatorisk | 0117, 0123 | (T) | Overriga: Telefon obligatorisk. Guiden kan saga vilket falt som ar * per kommun |
| Bilagor: en ritning per fil | 0162 (uttryckligen), 2380 (ensidiga), 2580 (PDF endast) | (T) | 0188 tillater samlad PDF ENDAST under Ovriga bilagor. Guiden bor saga vad som galler |
| Kontrollplan-rubrik saknas | 0160 (ligger i Ovriga filtyper), 0117, 0123 (ligger i "Forslag till kontrollplan"), 0188, 2380, 2580 | (D) | Profilerna mappar redan korrekt - inga andringar |
| DoP skorsten | 0160, 0162, 0123, 0188, 2580 `valfri`; 0115, 0117 `kravs`; 0163, 0186, 2380 `valfri` | (D) | Profilerna ar redan satta. Ingen andring kravd |
| Max MB totalt | 0163 (100), 2380 (110), 2580 (100 per fil) | (D) | Profilerna har `max_mb`. Guiden visar inte varnet - overvag (T) |
| 2580 sarfall | - | (D)+(T) | "Referens *", "Ange rum *", kryss "Uppdatera kontaktuppgifterna" (avkryssas), manuell fastighetsbeteckning |
| 2380 sotarprotokoll-kryss | - | (T) | Guiden maste saga "Kryssa i att du skickar in sotarprotokoll". Profilen har noten redan |

### Kraver kodandring i kundguide.py / nya falt
Allt (N) ovan samlat:
1. **Ny tabell "Eldstadsfalt i e-tjansten"** med rader per falt (marke/modell, vikt, konstruktion, installator, forbranningsluft, tilluftsintag) + fritext. Dataklalla: DoP (marke/modell, vikt), orderdata (installator), standardtext (konstruktion, forbranningsluft, tilluftsintag). Visas via ett nytt `d['eldstadsfalt']`-objekt i `generate_kundguide` + layout.
2. **"Pavekas fasad"-rad** i samma tabell med texten "Ja" (utanpaliggande / 2026-11-30 default) eller "Nej" (invandig/befintlig). Lases ur `profil.eldstad.fasad_paverkas.mappning[rokkanal_typ]`.
3. **"Byggnadstyp"-rad** med textforslag ur profilen. Kraver nytt falt `profil.eldstad.byggnadstyp_alternativ` ELLER ur byggr-JSON (`steg.eldstad.4_byggnadstyp.falt[*].alternativ`).
4. **Byggstartsdatum-rad** (profilen kan ha `byggstart_offset_veckor`); visas nar kommunen fragar.
5. **2380**: sju-faltsversion (eldstad+rokkanal separata) + sotarprotokoll-kryss + obligatorisk ÅÅÅÅ-MM-DD.
6. **2580**: referens-falt, "Ange rum", kryss "Uppdatera kontaktuppgifterna".

Resten ar text/data och kan hanteras i steg-texterna i `startklart/mejl/innehall.py` eller som nya falt i profil-JSON.

---

## 0160 Taby
E-tjanst: service.taby.se/TAB-BYGG-PBL (Sokigo). Steg: 1 Fastighet - 2 Propertyinfo (karta forvald) - 3 Atgardval - 4 Eldstad - 5 Bilagor - 6 Privatperson/foretag - 7 Sokande.

| Omrade | E-tjansten 2026-11-30 | Profil/guide idag | Avvikelse | Forslag |
|---|---|---|---|---|
| Fasadfraga | "Paverkas fasad av installationen eller andringen? *" Ja/Nej | Profil: `fasad_paverkas.mappning` (utanpaliggande->Ja). Guide visar inget | ja | (T) Lagga till rad "Paverkas fasad: Ja" i steg "Fyll i uppgifter" |
| Byggnadstyp | Enbostadshus/Flerbostadshus/Tvabostadshus/Annan byggnad (* obligatorisk) | Guide saknar | ja | (T)+(D) `profil.eldstad.byggnadstyp_default = "Enbostadshus"` + rad i guide |
| Eldstadsfalt (6 st INFORMATIVA, EJ *) | Marke, vikt, konstruktion, installator, forbranningsluft, tilluftsintag listas som punktlista UTAN inputfalt. "Gar vidare utan att fylla i" | Guide saknar rader, ingen text om att skriva i beskrivning | ja | (T) Steg-text "Skriv dessa uppgifter i beskrivningen/bilagan: ..." |
| Fritext eldstad | "Beskriv andring i fritext" (EJ *, men punktlistan ovan maste ingenstans) | Guide visar inget | ja | (T) Standardtext i beskrivningsfaltet |
| Bilagor | Situationsplan / Planritning / Fasadritning / Marksektion / Ovriga filtyper | Profilen mappar korrekt (marksek=ej_tillamplig, fasad=kravs oavsett rokkanal) | nej | - |
| Byggstart | Ingen byggstartssida | - | nej | - |

Kommentar: 0160 ar enklast - eldstadsfalten ar bara informativa pa skarmen, alltsa racker en punktlista i guiden som uppmanar till beskrivning + bilaga. (N)-flaggan gemensam med ovriga sex-falts-kommuner.

## 0115 Vallentuna
E-tjanst: byggabo.vallentuna.se/VA-PBL (Sokigo). Flode: Fastighet - Propertyinfo - Atgardval - Eldstad - Bilagor - Sokanderoll - Dina uppgifter.

| Omrade | E-tjansten 2026-11-30 | Profil/guide idag | Avvikelse | Forslag |
|---|---|---|---|---|
| Fasadfraga | "*" Ja/Nej | Profil `fasad_paverkas.mappning`; guide visar inget | ja | (T) rad "Paverkas fasad: Ja" |
| Fritext | "Beskriv andring i fritext *" (OBLIGATORISK) | Guide saknar fardig text | ja | (N) std.beskrivning i eldstadsfalt-tabell |
| Byggnadstyp | Enbostadshus / Flerbostadshus / Tvabostadshus / Annan byggnad (-> extrafalt) | Byggr har alternativen; guide saknar farval | ja | (T) "Byggnadstyp: Enbostadshus" |
| Eldstadsfalt (6 st *) | Marke+modell *, Vikt *, Konstruktion *, Installator *, Forbranningsluft *, Tilluftsintag * (ALLA med hjalptexter) | Byggr-falt definierade (obligatorisk=false; verkligheten ar true), inga fardiga svar i profilen | ja | (N) ny tabell + datakalla (DoP + orderdata) + (D) `byggr.eldstad.*.obligatorisk=true` |
| Bilagor | Fasad/planritning | Fasadritningar marklinjer | Ovrigt | Forslag till kontrollplan | Profil mappar ratt (DoP skorsten `kravs`) | nej | - |

## 0188 Norrtalje
E-tjanst: service.norrtalje.se/PBL (Sokigo). INGEN fasadfraga. Byggnadstyp inkluderar Fritidshus. Multi-PDF endast under Ovriga bilagor.

| Omrade | E-tjansten 2026-11-30 | Profil/guide idag | Avvikelse | Forslag |
|---|---|---|---|---|
| Fritext | "Beskriv andring i fritext *" (nu OBLIGATORISK) | Guide saknar | ja | (N) std.beskrivning + (D) uppdatera byggr |
| Eldstadsfalt (6 st *) | Marke, Vikt, Konstruktion, Installator, Forbranningsluft, Tilluftsintag (ALLA * nu) | Guide saknar | ja | (N) ny tabell |
| Byggnadstyp | Enbostadshus / Flerbostadshus / Fritidshus / Tvabostadshus / Annat | Guide saknar farval | ja | (T)+(D) "Enbostadshus" standard, Fritidshus tillkommer |
| Eldstadstyp-kryssrutor (EJ *) | Bastukamin, Braskamin, Kassett, Kakelugn, Vedspis, Varmepanna, Oppen spis | Profil saknar; guide saknar | ja | (T) "Kryssa Braskamin" standard; (D) `profil.eldstad.eldstadstyp_default` |
| Bilagor | Situationsplan 1:400/500/1000 | Planritning 1:100 | Fasadritning 1:100 | Ovriga bilagor; MULTI-PDF endast under Ovriga bilagor | Profil mappar ratt | ja (text) | (T) Steg-text "Flera ritningar i samma dokument: bifoga endast under Ovriga bilagor" |
| Onskad byggstart | "*" men Nasta gick tomt | Guide saknar | ja | (T) foreslagen datumtext |
| "Mina ombud"-fras | Visas for foretag/ombud | - | ja (framtid) | (D) nota for fas 2 |

## 0117 Osteraker
E-tjanst: minut.osteraker.se/OST-BYGG-PBL. Kartpunkt UTAN forval. INGEN byggnadstypfraga. Mobil obligatorisk.

| Omrade | E-tjansten 2026-11-30 | Profil/guide idag | Avvikelse | Forslag |
|---|---|---|---|---|
| Fasadfraga | "*" Ja/Nej | Profil mappning; guide saknar text | ja | (T) rad "Paverkas fasad: Ja" |
| Fritext | "*" | Guide saknar | ja | (N) std.text |
| Eldstadsfalt (6 st *) | Marke, Vikt, Konstruktion, Installator, Forbranningsluft, Tilluftsintag | Guide saknar | ja | (N) tabell |
| Byggnadstyp | INGEN fraga | - | nej | - |
| Kartpunkt | "Peka ut byggnaden/omradet pa kartan *" UTAN forval; kryssruta "Jag har inte mojlighet..." | Guidetext: "klicka pa huset i kartan (eller kryssa Jag har inte mojlighet...)" | nej (redan hanterat) | - |
| Mobil | "*" (ej Telefon) | Guide sager "e-post och telefon" | ja | (T) "Mobil" per kommun |
| Onskad byggstart | "*" (ej tvingande) | Guide saknar | ja | (T) datumforslag |

## 0162 Danderyd
E-tjanst: bygg.danderyd.se/DAN_PBL. Endast tilluftsintag * i eldstad. EN ritning per PDF uttryckligen. DoP via "Broschyr" (ingen formell DoP).

| Omrade | E-tjansten 2026-11-30 | Profil/guide idag | Avvikelse | Forslag |
|---|---|---|---|---|
| Fasadfraga | "*" Ja/Nej | Profil mappning; guide saknar text | ja | (T) rad "Paverkas fasad: Ja" |
| Fritext | "*" (nytt - var ej * 2026-10-15) | Guide saknar | ja | (N) std.text + (D) uppdatera byggr |
| Eldstadsfalt | Endast "Tilluftsintag pa grannhus *" (flerrad). INGET falt for marke, vikt osv | Guide saknar | ja | (N) tabell med ENDAST tilluftsintag for 0162 - behover profil-overrige |
| Byggnadstyp | Enbostadshus / Flerbostadshus / Forrad / Garage / Komplementbyggnad / Carport / Tvabostadshus / Annan | Guide saknar farval | ja | (T)+(D) bred lista; defaultval Enbostadshus |
| Bilagor | EN ritning per PDF uttryckligen ("Tank ett 'pappersblad' per PDF-fil") | Profil mappar ratt; guide saknar text | ja | (T) Steg-text "Bifoga en ritning per PDF, aldrig multi-PDF" |
| Situationsplan | Ingen rubrik (ligger i Ovrigt eller ej) | Profil `ej_tillamplig` | nej (redan hanterat; guide skriver "finns i zip-filen men behover inte laddas upp") | - |
| Byggstart | Ingen sida | - | nej | - |

## 0123 Jarfalla
E-tjanst: bygglov.jarfalla.se/JA-BYGG-PBL. FEM obligatoriska eldstadsfalt (saknar installator). Byggnadstyp utan Tvabostadshus. Mobil obligatorisk. "Ev kommentar *" heter fritext. Ingen medsokandefraga.

| Omrade | E-tjansten 2026-11-30 | Profil/guide idag | Avvikelse | Forslag |
|---|---|---|---|---|
| Fasadfraga | "*" Ja/Nej | Profil mappning; guide saknar text | ja | (T) rad |
| Fritext | "Ev kommentar *" (OBLIGATORISK trots namn) | Guide saknar | ja | (N)+(T) std.text, etikett i guide heter "Ev kommentar" |
| Eldstadsfalt (5 st *) | Marke, Vikt, Konstruktion, Forbranningsluft, Tilluftsintag (INGET installator-falt) | Guide saknar; byggr behover reflektera avsaknad | ja | (N) tabell per kommun; (D) `byggr.eldstad.installator` saknas |
| Byggnadstyp | Enbostadshus / Flerbostadshus / Annat (saknar Tvabostadshus!) | Guide saknar; byggr matchar inte | ja | (T)+(D) andra listan |
| Mobil | "*" (ej Telefon) | Guide sager "telefon" | ja | (T) "Mobil" |
| Medsokande | Ingen fraga | Byggr har alternativen | nej (relevant for andra kommuner) | - |
| Byggstart | "*" (ej tvingande) | Guide saknar | ja | (T) datum |

## 0163 Sollentuna
E-tjanst: samhallsbyggnad.sollentuna.se/SOLL-BYGG-PBL. Kartpunkt UTAN forval. Max 100 MB totalt. Sex obligatoriska fait. Byggnadstyp utan Fritidshus.

| Omrade | E-tjansten 2026-11-30 | Profil/guide idag | Avvikelse | Forslag |
|---|---|---|---|---|
| Fasadfraga | "*" Ja/Nej | Profil mappning; guide saknar text | ja | (T) rad |
| Fritext | "*" | Guide saknar | ja | (N) std.text |
| Eldstadsfalt (6 st *) | Marke, Vikt, Konstruktion, Installator, Forbranningsluft, Tilluftsintag | Guide saknar | ja | (N) tabell |
| Byggnadstyp | Enbostadshus / Flerbostadshus / Tvabostadshus / Annat | Guide saknar | ja | (T)+(D) default Enbostadshus |
| Kartpunkt | "*" UTAN forval; "Jag har inte mojlighet..."-kryssruta; kartan ej centrerad | Guidetext hanterar | nej | - |
| Max MB | 100 MB totalt | Profil har `max_mb=100`; guide visar inte | ja (overvag) | (T) varning i steg-text |
| Byggstart | Ingen sida | - | nej | - |

## 0186 Lidingo
E-tjanst: eservice.lidingo.se/PBL. Kartpunkt UTAN forval. Sju bilagerubriker inkl. Produktinformation + Prestandadeklaration separata.

| Omrade | E-tjansten 2026-11-30 | Profil/guide idag | Avvikelse | Forslag |
|---|---|---|---|---|
| Fasadfraga | "*" Ja/Nej | Profil mappning; guide saknar text | ja | (T) rad |
| Fritext | "*" | Guide saknar | ja | (N) std.text |
| Eldstadsfalt (6 st *) | Marke, Vikt, Konstruktion, Installator, Forbranningsluft, Tilluftsintag | Guide saknar | ja | (N) tabell |
| Byggnadstyp | Enbostadshus / Flerbostadshus / Tvabostadshus / Annat | Guide saknar | ja | (T)+(D) default |
| Bilagor | Situationsplan | Planritning | Fasadritning | Forslag till kontrollplan | Produktinformation | Ovriga bilagor | Prestandadeklaration | Profil mappar ratt (DoP under Prestandadeklaration, konstruktionshandling under Produktinformation) | nej | - |
| Byggstart | "*" (ej tvingande) | Guide saknar | ja | (T) datum |
| Mina sidor | "Arenden gar inte att folja pa Mina sidor" | Profil har noten | nej (hanteras) | - |

## 2380 Ostersund
E-tjanst via eservice.ostersund.se -> minut.ostersund.se/EServices (Sokigo). SJU eldstadsfalt (eldstad + rokkanal separat). Byggstart TVINGANDE. Sotarprotokoll-kryss. EN ritning per fil (ensidiga).

| Omrade | E-tjansten 2026-11-30 | Profil/guide idag | Avvikelse | Forslag |
|---|---|---|---|---|
| Fasadfraga | "*" Ja/Nej | Profil mappning; guide saknar text | ja | (T) rad |
| Fritext | "Beskriv atgard i fritext *" | Guide saknar | ja | (N) std.text |
| Eldstadsfalt (7 st *) | Marke eldstad *, Marke ROKKANAL * (NY, separat), Vikt, Konstruktion, Installator, Forbranningsluft (enrads), Tilluftsintag (enrads) | Guide saknar; profil saknar separat `marke_rokkanal` | ja | (N) utokad tabell med rokkanal-rad + (D) nytt profilfalt |
| Byggnadstyp | Enbostadshus / Flerbostadshus / Fritidshus / Rad/kedjehus / Annan byggnad | Guide saknar; Rad/kedjehus ej i annan kommun | ja | (T)+(D) default Enbostadshus |
| Sotarprotokoll-kryss | "Jag kommer att skicka in ett godkant sotarprotokoll innan eldstaden tas i bruk" (listas under KONTROLLPLAN/Kontrollpunkt) | Profilen har noten; guiden saknar kryss-instruktion | ja | (T) Steg-text "Kryssa i sotarprotokoll" (profilen har redan noten) |
| Bilagor | PLANRITNING (ensidig) | FASADRITNING (ensidig) | FOTO/MONTAGE | KARTA = situationsplan | Produktbeskrivning = DoP | Ovriga filtyper med rullista | Ovriga upplysningar. "Du maste antingen bifoga en bilaga eller skriva en kommentar" | Profil mappar ratt (karta<-situationsplan, produktbeskrivning<-DoP) | ja (text) | (T) Steg-text "En ritning per fil"; (T) notis "antingen bilaga eller kommentar" (redan i profilens `kundguide_noter`) |
| Kartpunkt | "Klicka pa aktuell byggnad/plats pa kartan med handen *" UTAN forval; kommunens fastighetskarta (ej OSM); hjalptext om Tillat lokalt natverk | Guidetext hanterar men saknar "Tillat lokalt natverk" | ja (text) | (T) Lagga till hjalpprompt om browsertillstand |
| Onskad byggstart | "*" TVINGANDE (fick fel), ÅÅÅÅ-MM-DD | Guide saknar | ja | (T)+(N) foreslaget datum ÅÅÅÅ-MM-DD (3-4 vk fram) |
| Ovrig info om fastigheten | "*"-etikett, ej tvingande | - | nej | - |

## 2580 Lulea
E-tjanst: sjalvservice.lulea.se/eldstad (OEP via Norrbottens e-namnd). Steg-wizard med egna sidor (Kontaktuppgifter, Anmalan, Fastighet, Eldstad, Rokkanal, Bilagor, Forhandsgranska, Signera). EJ Sokigo.

| Omrade | E-tjansten 2026-11-30 | Profil/guide idag | Avvikelse | Forslag |
|---|---|---|---|---|
| Referens * (fakturamarkning) | TVINGANDE ("Ange referens, projektnummer, ansvarsnummer...") | Profil har not "Fakturareferens obligatorisk" | nej (text finns) | (T) Lagga till rad "Referens: <kundens namn/projekt>" |
| Kryss "Uppdatera kontaktuppgifterna" | FORKRYSSAD - andrar anvandarens profil om kvar | Profil har not | ja (overvag text i guide) | (T) Lagga rad "AVKRYSSA 'Uppdatera kontaktuppgifterna'" |
| Fastighetsbeteckning | fritext (ingen autocomplete) - skrivs exakt som i rubriken, versaler | Profil har noten | nej (hanterat) | - |
| Byggnadstyp | En- eller tvabostadshus / Fritidshus / Komplementbyggnad / Industri- och lagerbyggnad / Flerbostadshus / Annat | Guide saknar farval | ja | (T)+(D) default "En- eller tvabostadshus" |
| Eldstadstyp | Byta befintlig eldstad / Braskamin / Eldstad / Bastuaggregat / Varmepanna / Annat | Guide saknar farval | ja | (T) default Braskamin |
| Vaning | Overvaning / Entrevaning / Kallarvaning | Guide saknar | ja | (T) default Entrevaning |
| "Ange rum *" | TVINGANDE | Guide saknar | ja | (T) default "Vardagsrum" eller orderdata (N: nytt falt profil) |
| Rokkanal-val | Befintlig skorsten / Ny skorsten | Guidetext matchar (steg "Rokkanal") | nej | - |
| Bilagor | Planritning * | Fasadritning * (vid Ny skorsten) | Teknisk beskrivning och prestandadeklaration * | Ovriga bilagor | Profilen har planritning `kravs`, fasadritning `valfri` (borde vara `kravs` vid ny skorsten) | ja (D) | (D) `profil.bilagelagen.fasadritning.lage_vid_ny_skorsten = "kravs"` |

Kommentar: Lulea skiljer sig mest fran ovriga eftersom det inte ar Sokigo. Flera varden (rum, vaning, eldstadstyp) ar e-tjanst-specifika.

---

## Slutsats / vagval till 717

Tre spar:
1. **(N) Snabbt spar**: Ny tabell "Eldstadsfalt" i guiden med fardiga svar fran DoP + orderdata + standardtexter. Loser 7/10 kommuner (0115, 0188, 0117, 0123, 0163, 0186, 2380) och ger 80 % av vardet.
2. **(D) Bred spar**: Lagg till `byggnadstyp_default`, `fasad_paverkas` (for guide), `byggstart_onskas` och `eldstadstyp_default` per profil. Ger kundguiden fardiga svar.
3. **(T) Snabbfix**: Uppdatera `startklart/mejl/innehall.py::steg_lista` och `startklart/mejl/upload.py::upload_rader` med kommunspecifika steg-texter (en ritning per PDF for 0162/2380, multi-PDF under Ovriga for 0188, Mobil for 0117/0123, osv). Kan goras direkt; saknar bara data-ingang for eldstadsfalten.

Slutsats: det storsta bristen ar inte profilen utan att KUNDGUIDEN INTE listar eldstadsfalten alls med fardiga svar. Alla sex-till-sju obligatoriska falt fylls idag av anvandaren pa gissning, trots att vi har data (DoP) for marke/modell och vikt.
