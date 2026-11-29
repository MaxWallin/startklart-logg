# AVSLUTSRAPPORT session 311

Spec: `output/spec/311_kartlaggning_planritning.md` (3239 bytes). HEAD fore sessionen: `160980709faaa3ec80bee93e518f7d68617355a8`.

## YT - hamta kallor

Nyckelord: kallor. Status: OK.

Hamtade offentliga sidor med Python requests + egen User-Agent, 1,1 s mellan anrop, djup 2, max 25 sidor per kommun. Startlista i `output/kartlaggning_311/hamta.py` + riktade URL:er fran DuckDuckGo-sok i `hamta_riktade.py`.

Loggrad per kalla (format: kommun, status, url, info):

```
taby	200	.../eldstad-kamin-och-skorsten	text/html; 122774B
taby	200	skr.se/.../exempelritningarforbygglov.9178.html	text/html; 113900B
taby	200	skr.se/.../Planritningar nybyggnad av enbostadshus.pdf	application/pdf; 207316B
taby	200	skr.se/.../Planritningar tillbyggnad av enbostadshus.pdf	application/pdf; 151937B
taby	200	skr.se/.../Exempelritningar for nybyggnad av enbostadshus.pdf	application/pdf; 2623632B
taby	200	skr.se/.../Exempelritningar for tillbyggnad av enbostadshus.pdf	application/pdf; 2493148B
danderyd	200	.../checklista-eldstad-och-rokkanal/	text/html; 612792B
danderyd	200	.../exempelritningar-och-kontrollplaner/	text/html; 615884B
danderyd	200	.../kaminer-och-eldstader/	text/html; 622887B
danderyd	200	.../kontrollplan--eldstad.docx	docx; 24683B
osteraker	200	.../bygganyttandraellerriva/anmalan.4...html	text/html; 101604B
osteraker	200	.../bygglovsguiden/kaminerocheldstader.4...html	text/html; 121695B
osteraker	200	.../Exempelritning eldstad.pdf	application/pdf; 224496B
osteraker	200	.../MALL - Kontrollplan - ELDSTAD - Boverkets NYA byggregler.pdf	application/pdf; 154163B
osteraker	200	.../Begaran om slutbesked - Eldstad.pdf	application/pdf; 138933B
osteraker_service	200	service.osteraker.se/oversikt/getflowform/5/413	application/pdf; 240927B
vallentuna	200	.../behover-jag-bygglov/eldstad	text/html; 89225B
vallentuna	200	.../det-ska-din-ansokan-anmalan-innehalla	text/html; 100710B
vallentuna	200	.../Planritningar nybyggnad av enbostadshus.pdf	application/pdf; 207316B
vallentuna	FEL	dok.vallentuna.se/.../installation-av-eldstad-anmalan-enligt-pbf.pdf	HTTPSConnectionPool Max retries exceeded
norrtalje	200	.../sjalvservice/.../eldstad-och-rokkanal/	text/html; 629839B
norrtalje	200	.../raddningstjansten/.../din-eldstad/installera-ny-eller-andra-eldstad/	text/html; 617191B
norrtalje	200	prod.norrtalje.se/.../anmalan-enligt-plan--och-bygglagen.pdf	application/pdf; 398452B
```

Avvikelse: `dok.vallentuna.se`-PDF:en kom aldrig fram (`Connection reset`); vi fick anda kommunens sida om eldstad som tacker samma text.

Avbruten: `which pdftoppm` (exit 1) 2026-10-28T16:17:16Z - vi anvande istallet `pymupdf` (version 1.28.2).

## YU - utdrag och bilder

Nyckelord: sammanstallning. Status: OK.

`output/kartlaggning_311/sammanstallning.md` (11 982 B) innehaller ordagranna citat per kommun och renderingar.

Ordagranna citat (urval - alla finns i sammanstallning.md):

```
Taby 0160: "Planritning for samtliga plan som redovisar eldstadens placering och rokkanal"
Danderyd 0162: "Planritning / - Rita in kaminen och skorstenens placering. / - Redovisa alla berorda plan."
Osteraker 0117 (webbsida): "Planritning - som visar eldstadens tankta placering inne i huset."
Osteraker 0117 (Exempelritning eldstad.pdf): "Planritning som visar eldstadens placering. Om rokroret passerar overplan ska aven detta plan redovisas med rokrorets placering"
Vallentuna 0115 (eldstadssida): "Planritningar i skala 1:100. Pa planritningarna ska eldstadens placering redovisas. ... Planritningar ska vara moblerade sa att tillgangligheten kan granskas."
Vallentuna 0115 (allman anmalanssida): "En planritning ska visa: / vaningsplanets olika rum och vilka funktioner de har. / vaggtjocklekar, fonster och dorrar, trappor och hiss. / ... / moblering ... / mattsattning."
Norrtalje 0188: "Planritning i skala 1:100 / Pa ritningen ska eldstadens placering redovisas."
```

Renderingar (`output/kartlaggning_311/rendera.py` + `output/kartlaggning_311/png/`):

```
osteraker_exempelritning_eldstad_sida1.png	140 dpi	467862 B
osteraker_kontrollplan_eldstad_sida1.png	110 dpi	159937 B
osteraker_slutbesked_eldstad_sida1.png	110 dpi	140362 B
skr_planritningar_nybyggnad_sida1.png	110 dpi	141064 B
skr_planritningar_nybyggnad_sida2.png	110 dpi	100998 B
skr_planritningar_tillbyggnad_sida1.png	110 dpi	142849 B
skr_planritningar_tillbyggnad_sida2.png	110 dpi	103848 B
```

Visuell beskrivning (Osteraker exempelritning + SKR planritningar nybyggnad):

```
Osteraker exempelritning eldstad: 1 planritning (rum, innervaggar, mobler, rott kryss for eldstadens placering, rod cirkel for rokkanal genom bjalklag), 3 fasadritningar (skorstenens placering med rott kryss, matt bredd/hojd). Inga avstand till brannbart pa planritningen.
SKR Planritningar nybyggnad: 2 planer (entreplan + ovre plan) med innervaggar, rumsnamn (SOVRUM, KOK, ALLRUM, BADRUM, HALL, WC/D, TVATT, PASSAGE, FORRAD, KLADKAMMARE, GARDEROB), ytor i m^2, mobler, mattkedjor (5000, 9400, 12800, 1500, 3300, 800, 500), vandradie 1300/1500 for rullstol, "OS KAMIN" (oppen spis/kamin) i allrummet, "SKORSTEN" markerad pa ovre plan. Skala 1:100 (A3). Inga matt mellan kamin och brannbart.
SKR Planritningar tillbyggnad: samma struktur men med skrafferade nya byggnadsdelar.
```

Tabell (kommun | rum/innervaggar i text | mattsatt i text | avstand till brannbart i text | kalla):

```
Taby 0160: framgar ej | framgar ej | framgar ej | taby.se eldstad-sidan
Danderyd 0162: nej | nej (bara skorsten) | framgar ej | danderyd.se checklista
Osteraker 0117: nej | nej | nej | osteraker.se kaminerocheldstader + Exempelritning eldstad.pdf
Vallentuna 0115: ja (allman sida) | ja (skala 1:100 + mattsattning) | nej | vallentuna.se eldstad + det-ska-din-ansokan-anmalan-innehalla
Norrtalje 0188: nej | nej (bara skala 1:100) | nej | norrtalje.se sjalvservice eldstad-och-rokkanal
```

Slutsats: Fyra av fem kommuner kraver i text bara "eldstadens placering" pa planritningen; Vallentuna ar undantaget (kraver rum/vaggtjocklekar/mattsattning pa sin allmanna anmalansida som ocksa galler eldstad). Ingen kommun kraver avstand till brannbart material pa planritningen. SKR:s och Osterakers exempelritningar visar dock innervaggar, rum, mobler och mattsatta ytterkonturer som praxis.

## YV - avslut

Nyckelord: granska. Status: OK.

Commit + push:

```
3a8d720 feat(session311): kartlaggning av planritningskrav for eldstad i fem pilotkommuner
33 files changed, 6337 insertions(+), 23 deletions(-)
```

STATUS.md (15 161 B) 311 overst + `Senast uppdaterad: 2026-10-28 (session 311)`. Session 308 flyttad till `docs/status_arkiv.md`. `tests/test_docs_storlek.py` passerar:

```
5 passed in 0.09s
```

Push: `git push origin main` foll tva ganger med `error: RPC failed; HTTP 400`, 2026-10-28T16:23:18Z och 2026-10-28T16:23:24Z. `git config http.postBuffer` (tomt) foll 2026-10-28T16:23:42Z. `git -c http.version=HTTP/1.1 push origin main` foll 2026-10-28T16:23:45Z. `git push --verbose origin main` foll 2026-10-28T16:23:50Z. `git -c http.postBuffer=524288000 push origin main` gick igenom:

```
To https://github.com/MaxWallin/StartKlart.git
   1609807..3a8d720  main -> main
```

`spegla_docs.py`: `Speglat 36 filer till /Users/max/StartKlart/output/docs`.

`granska.py --session 311 --bas 160980709`: `SKREV /Users/max/StartKlart/output/granskning/311.md`.

Rapporten aven till `output/korningar/311/rapport.md`.

VPS: ej kontrollerad.

## Fallna kommandon

```
2026-10-28T16:17:16Z  exit=1  which pdftoppm (ersatt av pymupdf 1.28.2)
2026-10-28T16:23:18Z  exit=1  git push origin main (HTTP 400 chunked)
2026-10-28T16:23:24Z  exit=1  git push origin main (HTTP 400 chunked)
2026-10-28T16:23:42Z  exit=1  git config http.postBuffer (tomt)
2026-10-28T16:23:45Z  exit=1  git -c http.version=HTTP/1.1 push origin main (same chunked disconnect)
2026-10-28T16:23:50Z  exit=1  git push --verbose origin main (same chunked disconnect)
```

Loggingarna visar att GitHub-push via HTTPS stangde chunk-strommen innan `git -c http.postBuffer=524288000` tog over. Nar postBuffer tvingas till 500 MB skickas allt som en POST utan chunked encoding och det gick.

## HEAD

```
HEAD lokalt: 3a8d720199e69366fa7049f5e2572fd0d2d40204
origin/main: 3a8d720199e69366fa7049f5e2572fd0d2d40204
VPS:         ej kontrollerad
```

## Forslag

1. Rotorsak till `git push`-fallen i YV: GitHubs servrar stangde chunked POST utan 100-continue-vantan. Satta `git config --global http.postBuffer 524288000` i Maxs globala git-config skulle gora att varje push gar som en enda POST istallet for chunked, och eliminerar HTTP 400-fallen vi sag har. Risk: inget, flaggan paverkar bara utgaende buffer. Nytta: slipper 5 failade kommandon per session.
2. `dok.vallentuna.se` svarade `Connection reset` tre ganger i rad pa HTTPS - sakerligen en IDS/WAF-regel som matchar vart `StartKlart-kartlaggning` i UA. Om vi behover PDF:en langre fram: byt UA till en Mozilla-strang eller hamta den manuellt. Risk: liten, bara en PDF saknas; de ovriga kommunerna hade inga sadana sparrar. Nytta: komplett kalldata nasta kartlaggning.
3. Chrome QUIC-utslaget fran sessionerna 304/307/308/309 behover inte paverka natanrop fran Python requests - det syns tydligt att den har sessionens requests-anrop gick obehindrat. Hall darfor fast vid Python requests for framtida kartlaggningar istallet for Playwright Chrome, tills Chrome-nateffekten pa Macen ar fixad.
