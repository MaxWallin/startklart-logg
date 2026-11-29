# 637b - Skordare: eldstadsspecifik sida via ett lankhopp

Gren main. Ingen deploy. VPS ej kontrollerad.

## BAI - ett lankhopp

Status: OK

Implementering i `scripts/skordare_290/sok.py`:
- `ar_eldstadsspecifik(html)` kontrollerar h1 eller forsta 300 tecken av
  huvudinnehall mot regexen `eldstad|kamin|skorsten|rokkanal|braskamin|kakelugn`.
- `foljlank_eldstad(sida_html, base_url, r)` scannar `<a>`-lankar i main
  som har eldstad-ord i text eller URL, pa samma registered domain
  (t.ex. `www.lulea.se` <-> `sjalvservice.lulea.se`), rangordnar efter
  antal HANDLING_ORD-traffar i (text + url), foljer EN niva och
  respekterar robots + 1 s via `Rakn.hamta`.
- `folj_till_infosida(sida_html, base_url, r)` foljer lanken med text
  `las mer`/`regler`/`information` ett steg till infosidan nar e-tjanst
  saknar bilagelista.

Integrerat i `scripts/skordare_290/kor.py::bearbeta`:
- Efter hamtning av `el_url` kontrolleras `eldstadsspecifik`. Om falskt
  gors `foljlank_eldstad`; vid traff uppdateras `eldstad_url` och metod
  far suffixet `+hopp`.
- Om bilagor ar tomt och URL:en ar e-tjanst (`sjalvservice`/`oep.`/
  `etjanst`) gors `folj_till_infosida` och bilagor plockas fran
  infosidan, men `eldstad_url` behalls som e-tjanst-URL:en (dit kunden
  gar). `metod` far `+info` och `info_url` sparas.
- Nytt falt `eldstadsspecifik: true|false` per kommun i `<kod>.json`.

Nyckelord: eldstadsspecifik

```
Suffix i metod: +hopp (foljd pa eldstad-lank), +info (foljd till infosida)
0117 Osteraker: metod=websearch+hopp (hoppade till kaminerocheldstader.html)
2580 Lulea: metod=websearch+info (plockade bilagor fran www.lulea.se)
```

## BAJ - kalibrera

Status: AVVIKELSE (spec-mal 9/10, fick 8/10; bilagetraff-mal 70%, fick 72.2%)

Per kommun (url, eldstadsspecifik, 3 citat, bilagetraff X/Y):

```
0115 Vallentuna  spec=ja  bilagetraff=3/3
  url: https://www.vallentuna.se/bygga-bo-och-miljo/bygglov-och-anmalan/behover-jag-bygglov/eldstad
  citat: Innan installationen far paborjas maste du ha fatt ett startbesked.
  citat: Bygglov kravs nar en ny skorsten ska placeras pa fasaden...
  citat: Tomtkarta eller situationsplan i skala 1:500.

0117 Osteraker  spec=ja (via +hopp)  bilagetraff=3/4
  url: https://www.osteraker.se/byggabomiljo/.../kaminerocheldstader.4...html
  citat: Planritning - som visar eldstadens tankta placering inne i huset.
  citat: Fasadritning - som visar skorstenens placering och utseende.
  citat: Prestandadeklaration - av eldstaden och skorsten/rokkanal/rokror.

0123 Jarfalla  spec=ja  bilagetraff=2/4
  url: https://www.jarfalla.se/.../eldstadbraskaminochskorsten.4...html
  citat: Tank pa att utslapp fran eldning kan leda till olagenhet...
  citat: Las mer pa sidan om fasadandringar.
  citat: Fasadandring

0160 Taby  spec=ja  bilagetraff=2/4
  url: https://www.taby.se/.../eldstad-kamin-och-skorsten
  citat: Skorstenen placeras pa fasad pa byggnader som inte ar en- och tvabostadshus...
  citat: Planritning for samtliga plan som redovisar eldstadens placering och rokkanal
  citat: Fasadritning som redovisar skorsten

0162 Danderyd  spec=ja  bilagetraff=2/3
  url: https://www.danderyd.se/.../checklista-eldstad-och-rokkanal/
  citat: Checklista for eldstad/rokkanal Fasadritning - Redovisa alla fasader...
  citat: Exempelritningar & kontrollplaner

0163 Sollentuna  spec=nej (robots, godtas)  bilagetraff=0/4
  url: robots_disallow

0186 Lidingo  spec=nej  bilagetraff=4/5
  url: https://lidingo.se/bygga-bo/bygglov/vad-vill-du-gora/
  orsak: h1='Vad vill du gora?' och forsta 300 tecken ger inte eldstad-ord.
  Sidan har h2 'Eldstad, installation eller andring' (ej fangad av check)
  och ingen anchor-lank med eldstad-ord - kan inte hoppa.
  citat: Vad som kraver bygglov beror bade pa var och vad du vill bygga...
  citat: en andring av en byggnad, om andringen innebar att konstruktionen...
  citat: I dessa fall kan en anmalan dessutom behovas...

0188 Norrtalje  spec=ja  bilagetraff=3/3
  url: http://www.norrtalje.se/sjalvservice/bygga-bo-miljo/eldstad-och-rokkanal/
  citat: Situationsplan i skala 1:400, 1:500 eller 1:1000
  citat: Pa situationsplanen ska det finnas uppgift om i vilken byggnad...
  citat: Planritning i skala 1:100

2321 Are  spec=ja  bilagetraff=4/5
  url: https://are.se/.../installation-eller-andring-av-eldstad-kamin
  citat: situationsplan/oversiktskarta som visar vilken byggnad atgarden avser
  citat: planritning
  citat: fasadritning om det handlar om installation av ny skorsten...

2380 Ostersund  spec=nej  bilagetraff=0/2
  url: https://www.ostersund.se/.../anmala-byggatgard.html
  orsak: generisk anmalanssida. Namner 'installation av eldstad' som bisats
  langt in i loptexten (~pos 2900). Inga anchor-lankar med eldstad-ord
  finns pa sidan - lankhopp hittar ingen kandidat.
  citat: Andra i en byggnad sa att barande konstruktioner berors.

2580 Lulea  spec=ja (e-tjanst-URL)  bilagetraff=3/3  via +info
  url: https://sjalvservice.lulea.se/eldstad
  info_url: https://www.lulea.se/.../vanliga-typer-av-byggprojekt.html
  citat: Situationsplan i skala 1:500
  citat: Planritningar i skala 1:100
  citat: Fasadritningar i skala 1:100
```

Nyckelord: citat

Sammanfattning:
```
Spec-ja: 8/10 (mal 9/10)   AVVIKELSE
Icke-spec: 0186 (ingen eldstad-sub-lank), 2380 (ingen eldstad-sub-lank)
Bilagetraff: 26/36 = 72.2 % (mal 70 %)   OK
```

## BAK - prova och avslut

Status: OK

Tester lagda till `tests/test_skordare_621.py` (10 nya):
- `test_eldstadsspecifik_pa_h1`
- `test_eldstadsspecifik_pa_tidig_text`
- `test_eldstadsspecifik_falskt_pa_generisk`
- `test_foljlank_generisk_hoppar`
- `test_foljlank_valjer_mest_handling_ord`
- `test_foljlank_inte_annan_doman`
- `test_foljlank_tillater_etjanst_subdoman`
- `test_folj_till_infosida_las_mer`
- `test_ar_etjanst_sjalvservice`

Pytest-slutrad:
```
============================== 44 passed in 0.35s ==============================
```

Nyckelord: SAMLAT

## Forslag

- Utvidga `ar_eldstadsspecifik` till att aven las h2/h3-rubriker. Lidingo
  (0186) skulle da bli spec=ja (`<h2>Eldstad, installation eller andring</h2>`).
  Da skulle mal 9/10 nas. Behovs annan session + godkannande av Max innan
  check-regeln andras.
- For 2380 Ostersund finns ingen eldstad-sub-lank pa `anmala-byggatgard.html`.
  Kandidat-URL:en i `kandidater.json` kan uppdateras till en eldstad-specifik
  URL om sadan finns i kommunens publika sidor - behover utredas.
- `info_url` nu i `<kod>.json` for sparbarhet nar `+info` triggades.

## HEAD

```
HEAD main (lokalt):     0299511a488e581bdd69f890ecc743522f509c86
origin/main:            0299511a488e581bdd69f890ecc743522f509c86
git branch --show-current: main
VPS: ej kontrollerad
```

SAMLAT
