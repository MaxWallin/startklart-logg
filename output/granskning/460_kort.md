# Kort granskning session 460

## COMMITS
855d71d docs: kontroll av produktion (session 460)

## FALLNA KOMMANDON
- 2026-11-09T09:28:09Z exit=1 python3 output/e2e_prod_460/kor.py --bas https://startklart.ai --kommun 0160 --ut output/e2e_prod_460/0160 --rokkanal in
- 2026-11-09T09:40:29Z exit=1 python3 /Users/max/StartKlart/output/e2e_prod_460/skript_eldstad_ui.py
- 2026-11-09T09:42:22Z exit=1 python3 /Users/max/StartKlart/output/e2e_prod_460/skript_eldstad_ui.py

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## TH — forkontroll
AVVIKELSE: spec forvantade `8c1199b...` som HEAD. Fick `5984e18f52e6258826cce63b4c17a61d059eed7e`. Orsak: sessionerna 459 (commit `2839bfb`) och 461 (commit `5984e18`) committades under 2026-11-09 fore 460 kordes. Produktion pavar inte da den kor 80311b8 oavsett lokal HEAD; kontrollen genomfordes mot produktionens kodkod.
## TI — kontroll i produktion
AVVIKELSE (filnamn): spec och CLAUDE.md namnger filnamn efter innehall utan att inkludera Fasadritning; i verkligheten varierar ordningen i zip per kommun (0115/0117/0162 numreras om). Kommentar: zip-numreringen foljer varje kommuns `bilagor.falt`-ordning, inte CLAUDE.md-listan.
## TJ — avslut

## FORSLAG
1. **Deploy av 459 och 461 behovs for att firma-rensningen i kallraden och rivningsbannerns nya titel (`Valj byggnad pa kartan eller ange byggnadsarea`) ska na produktion.** Kallraden i `kp_0160.png` visar fortfarande `Akersberga Vedspisars kontrollplan ... Akersberga Vedspisar AB` och rivningens okand-banner titel ar `Kontakta kommunen` istallet for den nya texten. Kodandringarna ligger redan i `main`; det kravs bara ett deploy-jobb (via kön med DEPLOY_GODKAND).
2. **`scripts/e2e_prod.py` saknar stod for ostra placering** i invandig-fasadritningen (fasad_0160.png blev `Fasad mot vaster (A)` med skorsten vid nocken i gavelvyn). Specen vantar `Fasad mot oster (A)` + skorsten pa ostra sidan. Antingen (i) lagg till ett `--placering ost` eller `--sida ost`-argument i `scripts/e2e_prod.py` som anropas `hamta_ostra_placering`-liknande kod, eller (ii) justera framtida kontroll-specer sa de anvander en separat skript-vag (som 454s `e2e_454.py`) nar en specifik placering behovs.
3. **Fasad-forhandsvisningen (`eld-fv-img`) rendras inte alltid i tid** i de bilder som togs — texten `Forhandsvisning fasadritning` syns som placeholder. Kontrollera om `/api/eldstad/fasad_forhandsvisning` returnerar 200 eller 400 med defaultvarden innan Playwright tar bilden; justera `eldFasadForhandsvisaDebounce` sa den vantar pa 200.
4. **Zip-filordningen varierar per kommun** (0115 har Fasadritning som filnummer 1, 0117/0162 har Planritning som 1). Specifikt beror det pa `bilagor.falt`-ordningen i varje `data/byggr/<kod>.json`. Om det ar en medveten ordning (ex. per e-tjanstens formular) kan CLAUDE.md:s `Filnamn efter innehall`-regel formuleras om sa den tydligt saknar ordningsgaranti over kommuner.
5. **Rivningens area-falt saknar `required`-attribut** nar ingen byggnad valts (spec sade `tomt och tvingande`). I praktiken blir det tvingande genom att generera-knappen doljs i okand-fallet, men om tvinget avses pa HTML-niva bor `required` lagas till i `static/index.html:165` eller en sidosparr inforas i `rvValidera`-funktionen.
