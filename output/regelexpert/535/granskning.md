# Granskningsnotat 535 — regelexpert

Datum: 2026-11-14
Utforare: regelexpert (via underagent, 433)

## Filer lasta (lokalt)
- /Users/max/StartKlart/output/spec/535_regelexpert_ss32271.md
- /Users/max/StartKlart/output/spec/kommunmejl_v3_2026-11-14.md
- /Users/max/StartKlart/docs/regler/kallor/kallor_metadata.json
- /Users/max/StartKlart/docs/regler/kallor/vallentuna_eldstad.html + .txt (rad 63–78)
- /Users/max/StartKlart/docs/regler/kallor/osteraker_eldstad.html + .txt (rad 142–168)
- /Users/max/StartKlart/docs/regler/kallor/danderyd_eldstad.html + .txt (rad 820–844)
- /Users/max/StartKlart/docs/regler/kallor/taby_eldstad.html + .txt (rad 80–128)
- /Users/max/StartKlart/docs/regler/kallor/norrtalje_bygga.html + .txt
- /Users/max/StartKlart/docs/regler/kallor/boverket_pbl_anmalningsplikt_anmalan.txt (bara navigering, ingen substans om formkrav)
- /Users/max/StartKlart/docs/regler/kallor/boverket_pbl_skorsten.txt (likadant)
- /Users/max/StartKlart/docs/regler/kallor/boverket_eldstad.txt (likadant)
- Listning av data/regler/*.json och docs/regler/*.md (inget i det befintliga regelbiblioteket behandlar ritningshuvud/skalstock/norrpil/moblering)

## Bilder lasta
- /Users/max/StartKlart/output/exempel_523/Planritning_exempel_Lahall_12_9_sida1.png
- /Users/max/StartKlart/output/exempel_532/Planritning_exempel_innervagg_Lahall_12_9.png
- /Users/max/StartKlart/output/exempel_523/Fasadritning_exempel_Lahall_12_9_sida1.png
- /Users/max/StartKlart/output/exempel_523/Fasadritning_exempel_Lahall_12_9_sida2.png

Observationer ur bilderna:
- Planritning sida 1 (variant utan innervagg): titel "Planritning – Eldstad (skala 1:100)" + "Taby Lahall 12:9" + "Skala 1:100 (A4)" langst ned. Teckenforklaring (Yttervaggens insida, Brandavstand 500 mm). Tva matt 0,7 m. Ingen namnruta, inget ritningsnummer, ingen norrpil, ingen skalstock, inga byggnadsmatt, ingen moblering, inget rumsnamn.
- Planritning variant 2 (innervagg): samma stil men innervaggsmatt 0,60 m och rumsnamn "VARDAGSRUM" finns. Fortfarande ingen namnruta, norrpil, skalstock.
- Fasad blad 1 (vaster, langsida, 1:50 (A3)): formellt namnruta (StartKlart, Lahall 12:9, Taby kommun, 1:50 (A3), 2026-11-13, F-01, 1/2, For anmalan). Skalstock 0–5 m. Nyckelplan + vyriktning A. Anmarkningar om NVI 3000 i hoger kolumn — liten text. Mattsattning: nock 4,92; taktjocklek 2,70; bredd 12,4 m; skorstenstopp 4,70 m; Skorsten under nock 0,22 m (via Not 1).
- Fasad blad 2 (norr, gavel, 1:50 (A3)): namnruta, nyckelplan, taklutning 27\u00b0, nock 4,92, bredd 6,7 m. Samma anmarkningar.

## Kallor hamtade via WebFetch idag (2026-11-14)
- https://www.norrtalje.se/sjalvservice/bygga-bo-miljo/eldstad-och-rokkanal/ — fick konkreta krav: situationsplan 1:400/1:500/1:1000, planritning 1:100, fasad 1:100, skorsten 1 m over takbelaggning och over nock.
- https://www.skr.se/byggandeochbostaderplanering/exempelritningarforbygglov.9178.html — fick enda relevanta uppgift: "Exempelritningarna utgor daremot ingen standard eller miniminiva for ritningar".

## Kallor som INTE kunde nas/verifieras
- SIS om SS 32271:2016 — 0 traffar pa sis.se for "SS 32271", "ritningar bygglov", "bygglov" (webfetch 2026-11-14 kl ca 14:00). Standarden kunde varken verifieras existerande med den beteckningen eller citeras; markerad som "ej verifierat".
- Boverkets 2026-rapport "En gemensam vag for PBL-arenden" — hittades inte pa boverket.se publikationslistning via webfetch; markerad som "ej verifierat".
- Boverket PBL kunskapsbank handlaggning/ritningar — specifik undersida gav 404; den vagledning Boverket har om anmalan (sparad i docs/regler/kallor/boverket_pbl_anmalningsplikt_anmalan.{html,txt}) innehaller inga formkrav pa ritningar vid anmalan av eldstad.
- Google-sokning efter "SS 32271" — 302 till consent.google.com; foljde ej vidare.

## Vad jag inte kunde verifiera och varfor
- Att SS 32271:2016 faktiskt finns med den beteckningen (0 traffar pa sis.se).
- Innehallet i SS 32271 (standarden ar betald; inga publika utdrag hittades pa sis.se).
- Boverkets 2026-rapport om PBL-arenden (titel/URL hittades inte).
- 9 kap. 15 \u00a7 PBL andring per 2025-12-01 som pastas i mejltexten v3 fraga 12 Vallentuna — prop 2024/25:169 finns hamtad men jag kontrollerade inte paragrafen i detta pass.
- Om Taby/Danderyd formellt kraver moblering, norrpil eller skalstock pa planritning vid anmalan av eldstad — deras webbsidor sager inget specifikt.

## Vad som ar stabilt
- Vallentunas krav (1:100, mm, norrpil pa situationsplan, ritningsnummer, datum, moblerad planritning, funktionsmatt) ar explicita och hamtade fran kommunsida.
- Danderyds checklista (fasad: alla fasader som paverkas, markera skorsten, mattsatt bredd + hojd; plan: redovisa alla berorda plan) ar explicit.
- Osterakers lista (planritning, fasadritning, prestandadeklaration for eldstad OCH skorsten/rokkanal/rokror, kontrollplan) ar explicit.
- Tabys formulering (planritning for samtliga plan + fasadritning + produktblad) ar latt och refererar SKR:s exempelritningar.
- Norrtaljes (situationsplan + planritning 1:100 + fasad 1:100 + 1 m over tak och nock) ar explicit.

## Vad som bor kompletteras i kallbiblioteket
- SS 32271:2016 — bekrafta beteckning (ev. SS 25270, SS-ISO 7519, SS-EN ISO 7437 eller annan — har ej verifierats); om standarden skall citeras: kop den och spara utdrag i docs/regler/kallor/.
- Boverket 2026-rapport "En gemensam vag for PBL-arenden" — ratt URL + hamta om den finns.
- Norrtaljes eldstadssida — spara lokalt under docs/regler/kallor/norrtalje_eldstad.{html,txt} (idag finns bara norrtalje_bygga och norrtalje_lovbefriade).
- SKR exempelritningar — spara ned PDF-exemplen, eftersom flera kommuner (Taby) hanvisar dit.
- BFS 2024:7, 2024:8, BBR 2011:6, EKS BFS 2019:1 — star i metadata som "ej hamtad" (Blazor-problem); ingen av dessa ar dock avgorande for ritningsformkrav i eldstadsflodet.

## Status kallalder
Alla kommunsidor (taby_eldstad, vallentuna_eldstad, osteraker_eldstad, danderyd_eldstad, norrtalje_bygga, norrtalje_lovbefriade, boverket_eldstad, boverket_pbl_*) hamtade 2026-11-06, dvs 8 dygn gamla — inom 183-dygnsgransen. Lagkallor pbl_2010_900, pbf_2011_338, lso_2003_778, fso_2003_789 hamtade 2026-11-06 — samma.
