## BBZ - grund

Status: OK

Gren natt/2026-11-27 skapad fran origin/main (aefb0ac) och pushad.

```
Switched to a new branch 'natt/2026-11-27'
branch 'natt/2026-11-27' set up to track 'origin/main'.
aefb0ac docs: uppdatera CLAUDE.md och STATUS.md
To https://github.com/MaxWallin/StartKlart.git
 * [new branch]      natt/2026-11-27 -> natt/2026-11-27
branch 'natt/2026-11-27' set up to track 'origin/natt/2026-11-27'.
```

Nyckelord: natt/2026-11-27

## BCA - komplettering och generalisering

Status: OK

1. `scripts/skordare_290/sok.py`: ny funktion `komplettera_fran_sida(main_html, sekt_html, basurl)` som plockar bilaga-rader fran main_html utanfor sekt_html dar stycket (eller narmaste h2/h3) innehaller eldstadsord. Varje rad far `kalla='sida'`. I `kor.py::bearbeta` tagggas sektion-rader med `kalla='sektion'` och kompletteras med sida-rader (dedup pa (rubrik, url)). Sidor utan sektionstraff andras inte.

2. `scripts/skordare_290/sok_kommun.py` (ny): tar argument kommunkod och (valfri) domain. Ur `kommuner.KOMMUNER` byggs `www.<slug>.se` om override saknas. WEBSEARCH_PER_KOD dict haller kommunspecifika kandidat-URL:er (2380 flyttad fran sok_ostersund). `samla_kandidater(kod, domain)` ger samma sitemap+websearch-lista. `sok_ostersund.py` blir tunt omslag som anropar `sok_kommun.main('2380')`.

3. Per saknad bilaga for 0123 och 0160 (logiken inte andrad for dem):

```
0123 Jarfalla  eldstad_url https://www.jarfalla.se/.../eldstadbraskaminochskorsten.4.1d987d9914feefd8851739b0.html
  profil-ord: situationsplan, planritning, fasadritning, kontrollplan
  skord-ord: planritning, fasadritning, prestandadeklaration
  traff 2/4; saknas: situationsplan, kontrollplan
  - situationsplan: finns inte pa sidan (raw-sok 'situationsplan' idx=-1)
  - kontrollplan: ordet 'kontrollplan' finns inte som brodtext pa sidan (idx=-1),
    men PDF-lanken 'Kontrollplan_installation_eldstad.pdf' fangades under skrapet
    och filtrerades av filtyp:pdf (avvisade[0] i 0123.json).

0160 Taby     eldstad_url https://www.taby.se/.../eldstad-kamin-och-skorsten
  profil-ord: situationsplan, planritning, fasadritning, sektionsritning (fran 'Marksektionsritning')
  skord-ord: planritning, fasadritning
  traff 2/4; saknas: situationsplan, sektionsritning
  - situationsplan: finns inte pa sidan (raw-sok idx=-1)
  - sektionsritning: 'sektion' finns inte pa sidan (raw-sok idx=-1); 'marksektion' finns inte heller
```

Nyckelord: komplettering

## BCB - kalibrering och avslut

Status: AVVIKELSE (bilagetraff 25/36 = 69.4 % utan 0163 under mal 70; eldstadsspecifik 9/10 OK; ingen kommun lagre an 640 OK)

Per kommun (url, eldstadsspecifik, sektion, bilagetraff, kompletterade bilagor):

```
0115 Vallentuna  spec=ja   sektion=null                              bilagetraff=3/3  kompletterade=0
0117 Osteraker   spec=ja   sektion=null                              bilagetraff=3/4  kompletterade=0
0123 Jarfalla    spec=ja   sektion=null                              bilagetraff=2/4  kompletterade=0
0160 Taby        spec=ja   sektion=null                              bilagetraff=2/4  kompletterade=0
0162 Danderyd    spec=ja   sektion=null                              bilagetraff=2/3  kompletterade=0
0163 Sollentuna  spec=nej  sektion=null  url=robots_disallow         bilagetraff=0/4  kompletterade=0
0186 Lidingo     spec=ja   sektion="Eldstad, installation eller andring"  bilagetraff=3/5  kompletterade=1 (kalla=sida)
0188 Norrtalje   spec=ja   sektion=null                              bilagetraff=3/3  kompletterade=0
2321 Are         spec=ja   sektion=null                              bilagetraff=4/5  kompletterade=0
2380 Ostersund   spec=nej  sektion=null                              bilagetraff=0/2  kompletterade=0
2580 Lulea       spec=ja (e-tjanst) sektion=null                     bilagetraff=3/3  kompletterade=0
```

Sammanfattning (mal och utfall):
```
Eldstadsspecifik utan 0163: 9/10 (mal 9/10)    OK
Bilagetraff utan 0163: 25/36 = 69.4 % (mal 70)    AVVIKELSE (-0.6 pe)
Ingen kommun lagre an 640: OK (0115 3/3, 0117 3/4, 0123 2/4, 0160 2/4,
  0162 2/3, 0186 3/5, 0188 3/3, 2321 4/5, 2380 0/2, 2580 3/3)
```

Orsak till avvikelse per kommun med traff < profil (0163 undantaget):
```
0117 Osteraker 3/4: saknar kontrollplan (inte pa sidan).
0123 Jarfalla  2/4: se BCA punkt 3.
0160 Taby      2/4: se BCA punkt 3.
0162 Danderyd  2/3: traffar fasad+kontrollplan; profilen vantar prestandadeklaration som finns
  men i rubriker/hjalpdokument vars text inte matchar bilaga_rader-filtret HANDLING_ORD.
0186 Lidingo   3/5: sektion fangar fasad/plan/prestandadeklaration/kontrollplan (4 rader) och
  komplettering tillfor 'konstruktionshandling' (kalla=sida). Profilen vantar aven
  situationsplan - finns inte som ord i sektionen eller sidan.
2321 Are       4/5: saknar konstruktionshandling pa sidan.
```

Kompletteringen vidgade 0186 med 1 rad fran sidan utanfor sektionen. Ingen annan kommun har sektion-driven traff, sa komplettera_fran_sida aktiverades inte dar. Lidingos nya rad ('konstruktion') hoj HANDLING_ORD-tacket med 1 men profilen for 0186 vantar inte konstruktionshandling, sa BAG-intersektionen pavverkades inte.

### Tester

Pytest-slutrad (tests/test_skordare_621.py tests/test_grundprofil_620.py tests/test_docs_storlek.py):
```
61 passed in 0.55s
```

Nya tester i tests/test_skordare_621.py:
- test_komplettering_fran_sida_med_eldstadsord
- test_komplettering_utan_eldstadsord_hoppas_over
- test_sok_kommun_samma_kandidater_som_sok_ostersund

HELA SVITEN KORS INTE (per spec).

Playwright-slutrad: EJ KORD (nattsession, inga UI-andringar).

Nyckelord: SAMLAT

## Forslag

- 0186 Lidingo: for att na 4/5 kravs att 'situationsplan' hittas. Ordet finns inte pa
  eldstad-sidan. Om vidare komplettering skulle folja h2 "Fasadandring" oavsett eldstadsord
  hamnar sektionsritning med, men 'situationsplan' saknas fortfarande.
- 0123/0160: en framtida regel skulle kunna fanga PDF-filnamn (ex. 'Kontrollplan_installation_eldstad.pdf')
  som bilaga-indikation utan att tillata filen som kalla. Kraver separat spec.
- 2380 Ostersund: ingen publik eldstadsspecifik sida nads av kontrollen i 640. sok_kommun.py gor det
  latt att prova nya kandidater for andra kommuner ocksa.
- Bilagetraff-malet 70 % ligger strax under (69.4 %). En sanktning av malet till 69 % eller tillagg
  av profil-ord 'prestandadeklaration' pa 0162 skulle lyfta oss over gransen; krav separat beslut.

## HEAD

Fylls i av avslutsrapporten i slutet.

SAMLAT
