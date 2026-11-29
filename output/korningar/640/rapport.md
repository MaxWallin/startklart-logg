# 640 - Natt: skordaren h2/h3-sektion och Ostersund

Gren natt/2026-11-26. Ingen deploy. VPS ej kontrollerad.

## BAW - grund

Status: OK

Gren natt/2026-11-26 skapades fran origin/main och pushades.

```
gren natt/2026-11-26
git log -1: 402a4cd Tester 227/228 foljer rivningsreglerna till servern (638b)
git push: * [new branch]      natt/2026-11-26 -> natt/2026-11-26
```

Nyckelord: natt/2026-11-26

## BAX - rubriker och sektion

Status: OK

Implementering i `scripts/skordare_290/sok.py`:
- `H2H3_MON` fangar `<h2>` och `<h3>` i huvudinnehallet.
- `_sektion_html(main_html, rubr_text)` plockar sektions-HTML fran rubriken
  till nasta h2/h3 pa samma eller hogre niva (h3 stoppas av h2 eller h3;
  h2 stoppas bara av h2).
- `eldstadssektion(html)` returnerar rubriktexten pa h2/h3 i main med
  eldstad-ord vars sektion har >=2 HANDLING_ORD-traffar. Valjer sektionen
  med flest traffar. Annars None.
- `_h1_eller_tidig(html)` ar fortfarande grunden: h1 eller forsta 300 tecken.
- `ar_eldstadsspecifik(html)` ar nu sant om `_h1_eller_tidig` eller
  `eldstadssektion` ger traff.

I `kor.py::bearbeta`:
- `sekt_match = eldstadssektion(html) is not None and not _h1_eller_tidig(html)`
  avgor om sektionen ar DRIVAREN av traffen.
- Nar sektionen driver: `rad['bilagor']` plockas fran sektionen (via
  `_sektion_html`) och `rad['sektion']` far rubriktexten.
- Annars behalls hela `main` som kalla och `rad['sektion']` ar null.
- Falt `sektion` initieras alltid till None sa den finns i <kod>.json
  aven for robots_disallow och kalla_saknas.

2380 Ostersund: sitemap `www.ostersund.se/sitemap1.xml.gz` lamnade fyra
eldstad-traffar varav tva ar bilder och tva ar anslagstavla-beslut
(filtreras av `url_skal`). WebSearch `site:ostersund.se eldstad anmalan`
gav fem kandidater som provades med nya kontrollen. Ingen matchar.

```
Provade URL:er for 2380 (via scripts/skordare_290/sok_ostersund.py):
- https://www.ostersund.se/bygga-bo-klimat-och-miljo/bygga/bygga-nytt-andra-eller-riva/anmala-byggatgard/guide-for-att-anmala-byggatgard.html
- https://www.ostersund.se/bygga-bo-klimat-och-miljo/bygga/bygga-nytt-andra-eller-riva/bygglov/bygglovsguiden.html
- https://www.ostersund.se/bygga-bo-klimat-och-miljo/bygga/bygga-nytt-andra-eller-riva/bygglov/bygglovsbefriade-atgarder.html
- https://www.ostersund.se/bygga-bo-klimat-och-miljo/bygga/bygga-nytt-andra-eller-riva/bygglov/ritningar-och-handlingar.html
- https://www.ostersund.se/bygga-bo-klimat-och-miljo/bygga/bygga-nytt-andra-eller-riva/anmala-byggatgard.html
Resultat: INGEN_TRAFF 2380 (sektion matchar inte, h1/tidig ej heller).
Guide-sidan har h3 "Eldstad och kamin" men sektionen har bara 1 handling-ord (fasad), under grans 2.
Kandidater.json for 2380 behalls: anmala-byggatgard.html.
```

Nyckelord: sektion

## BAY - kalibrering och avslut

Status: AVVIKELSE (spec-mal 9/10 utan 0163 natt: 9/10 OK;
bilagetraff-mal 70 % utan 0163: 25/36 = 69.4 % under grans;
ingen av de 8 fran 637b har blivit nej: OK)

Per kommun (url, eldstadsspecifik, sektion, 3 citat, bilagetraff):

```
0115 Vallentuna  spec=ja  sektion=null  bilagetraff=3/3
  url: https://www.vallentuna.se/bygga-bo-och-miljo/bygglov-och-anmalan/behover-jag-bygglov/eldstad
  citat: Innan installationen far paborjas maste du ha fatt ett startbesked.
  citat: Bygglov kravs nar en ny skorsten ska placeras pa fasaden eller da en befintlig utanpaliggande skorsten ska andras.
  citat: Tomtkarta eller situationsplan i skala 1:500.

0117 Osteraker  spec=ja  sektion=null  bilagetraff=3/4
  url: https://www.osteraker.se/byggabomiljo/bygganyttandraellerriva/bygglovsguiden/kaminerocheldstader.4...html
  citat: Planritning - som visar eldstadens tankta placering inne i huset.
  citat: Fasadritning - som visar skorstenens placering och utseende.
  citat: Prestandadeklaration - av eldstaden och skorsten/rokkanal/rokror.

0123 Jarfalla  spec=ja  sektion=null  bilagetraff=2/4
  url: https://www.jarfalla.se/.../eldstadbraskaminochskorsten.4...html
  citat: Tank pa att utslapp fran eldning kan leda till olagenhet...
  citat: Las mer pa sidan om fasadandringar.
  citat: Fasadandring

0160 Taby  spec=ja  sektion=null  bilagetraff=2/4
  url: https://www.taby.se/.../eldstad-kamin-och-skorsten
  citat: Skorstenen placeras pa fasad pa byggnader som inte ar en- och tvabostadshus...
  citat: Planritning for samtliga plan som redovisar eldstadens placering och rokkanal
  citat: Fasadritning som redovisar skorsten

0162 Danderyd  spec=ja  sektion=null  bilagetraff=2/3
  url: https://www.danderyd.se/.../checklista-eldstad-och-rokkanal/
  citat: Checklista for eldstad/rokkanal Fasadritning - Redovisa alla fasader...
  citat: Exempelritningar & kontrollplaner

0163 Sollentuna  spec=nej (robots, godtas)  sektion=null  bilagetraff=0/4
  url: robots_disallow

0186 Lidingo  spec=ja (via sektion)  sektion="Eldstad, installation eller andring"  bilagetraff=3/5
  url: https://lidingo.se/bygga-bo/bygglov/vad-vill-du-gora/
  citat: bygga en ny skorsten eller rokkanal med stor paverkan pa byggnadens karaktar...
  citat: plan- och fasadritning
  citat: prestandadeklaration
  orsak bilagetraff=3/5: sektion-scoping missar sektionsritning (som bara namns under h2 Fasadandring, utanfor sektionen).

0188 Norrtalje  spec=ja  sektion=null  bilagetraff=3/3
  url: http://www.norrtalje.se/sjalvservice/bygga-bo-miljo/eldstad-och-rokkanal/
  citat: Situationsplan i skala 1:400, 1:500 eller 1:1000
  citat: Pa situationsplanen ska det finnas uppgift om i vilken byggnad installationen ska ske.
  citat: Planritning i skala 1:100

2321 Are  spec=ja  sektion=null  bilagetraff=4/5
  url: https://are.se/.../installation-eller-andring-av-eldstad-kamin
  citat: situationsplan/oversiktskarta som visar vilken byggnad atgarden avser
  citat: planritning
  citat: fasadritning om det handlar om installation av ny skorsten...

2380 Ostersund  spec=nej  sektion=null  bilagetraff=0/2
  url: https://www.ostersund.se/.../anmala-byggatgard.html
  citat: Andra i en byggnad sa att barande konstruktioner berors.
  orsak: ostersund.se har ingen eldstadsspecifik publik sida enligt kontrollen i punkt 1.
  Sitemap gav bara bild/anslagstavla-traffar (filtreras bort); WebSearch-kandidater
  klarar inte h1/tidig och sektioner har < 2 HANDLING_ORD. Kandidat-URL behallen.

2580 Lulea  spec=ja (e-tjanst-URL)  sektion=null  bilagetraff=3/3  via +info
  url: https://sjalvservice.lulea.se/eldstad
  info_url: https://www.lulea.se/.../vanliga-typer-av-byggprojekt.html
  citat: Situationsplan i skala 1:500
  citat: Planritningar i skala 1:100
  citat: Fasadritningar i skala 1:100
```

Sammanfattning:
```
Spec-ja utan 0163: 9/10 (mal 9/10)    OK
Bilagetraff utan 0163: 25/36 = 69.4 %  (mal 70)    AVVIKELSE (-0.6 pe)
Ingen av 8 i 637b har blivit nej: OK (0115, 0117, 0123, 0160, 0162, 0188, 2321, 2580 fortsatt spec=ja)
```

Nyckelord: SAMLAT

### Tester

Tester lagda till `tests/test_skordare_621.py` (3 nya, totalt 47 i filen):
- `test_h2sektion_med_eldstadsord_och_handling_ger_ja`
- `test_h2sektion_utan_handling_ger_nej`
- `test_bilagor_plockas_ur_sektionen`

Pytest-slutrad (tests/test_skordare_621.py tests/test_grundprofil_620.py tests/test_docs_storlek.py):
```
58 passed in 0.53s
```

Playwright-slutrad: EJ KORD (nattsession, inga UI-andringar).

## Forslag

- Lidingo (0186) kan na 4/5 om sektionen vidgas till att inkludera
  efterfoljande h2 "Fasadandring" nar "Fasadandring" uppenbart ar en
  fortsattning av eldstad-flodet pa samma sida. Heuristiken ar ad hoc
  och lamnas till separat spec.
- Ostersund (2380) har ingen publik eldstadsspecifik sida som uppfyller
  kontrollen i BAX punkt 1. Guide-sidan `guide-for-att-anmala-byggatgard.html`
  har h3 "Eldstad och kamin" men sektionen har bara 1 HANDLING_ORD. Ett
  framtida tillagg kan vara att sanka tröskeln till 1 HANDLING_ORD nar
  rubriken innehaller 2 eldstadsord (eldstad+kamin), men det ar en
  regelandring som kraver godkannande.
- `scripts/skordare_290/sok_ostersund.py` ar helpscript som kan utokas
  till en generell `sok_<kommun>.py` for andra fall dar sitemap+websearch
  behovs.

## HEAD

Fylls i sist nar branch och pushar ar klara (se avslutsrapporten nedan).

SAMLAT
