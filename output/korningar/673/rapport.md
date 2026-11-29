## BEN - grund

Status: OK

Gren natt/2026-11-28 skapad fran origin/main (80f71c6) och pushad.

```
Switched to a new branch 'natt/2026-11-28'
branch 'natt/2026-11-28' set up to track 'origin/main'.
* [new branch]      natt/2026-11-28 -> natt/2026-11-28
branch 'natt/2026-11-28' set up to track 'origin/natt/2026-11-28'.
80f71c6 docs: uppdatera CLAUDE.md och STATUS.md
```

Nyckelord: natt/2026-11-28

## BEO - PDF-filnamn och 2380

Status: OK

### PDF-filnamn som bilageindikation

`scripts/skordare_290/sok.py`: nya funktioner `pdf_bilagor_fran_sektion(sekt_html, basurl)` och `pdf_bilagor_fran_sida(main_html, sekt_html, basurl)`. PDF-lankar (href som slutar `.pdf` med ev. query) matchas mot `HANDLING_ORD` via normaliserat filnamn OCH lanktext (lowercase, `_`/`-`/`%20` till mellanslag, aao-varianter). Traff ger rad `kalla='pdf'`, `url` absolut via `urljoin`. PDF laddas aldrig ner. Sektionslankar gatas av sektionen; sidolankar kraver eldstadsord i narmaste h2/h3 eller stycket. `scripts/skordare_290/kor.py`: integrerat efter `rad['bilagor']` fylls fran sektion/sida/komplettering; gating `if spec:` sa icke-eldstadsspecifika sidor ej ger PDF-traff. Dedup pa url mot befintliga rader.

```
diff --stat
 scripts/skordare_290/kor.py        | 16 +-
 scripts/skordare_290/sok.py        | 88 ++++++++++++++++
 scripts/skordare_290/sok_kommun.py | 56 ++++++++---
 tests/test_skordare_621.py         | 49 +++++++++
 4 files changed, 195 insertions(+), 14 deletions(-)
```

Nyckelord: pdf-indikation

### 2380 via sok_kommun.py

`sok_kommun.py` uppdaterad: `prov(u)` returnerar nu dict med `spec`, `sekt`, `poang`, `citat`. Vid `INGEN_KANDIDAT` skrivs `BAST`-raden med hogst poang samt `CITAT` ur bastas eldstadsrelaterade stycke. `uppdatera_kandidater` kallas bara pa TRAFF, sa 2380 i `output/kartlaggning_621/kandidater.json` lamnas oforandrad.

Kor:
```
kandidater (filtrerade): 5
PROV https://www.ostersund.se/bygga-bo-klimat-och-miljo/bygga/bygga-nytt-andra-eller-riva/anmala-byggatgard/guide-for-att-anmala-byggatgard.html spec=False poang=5 sekt=None skal=
PROV https://www.ostersund.se/bygga-bo-klimat-och-miljo/bygga/bygga-nytt-andra-eller-riva/bygglov/bygglovsguiden.html spec=False poang=7 sekt=None skal=
PROV https://www.ostersund.se/bygga-bo-klimat-och-miljo/bygga/bygga-nytt-andra-eller-riva/bygglov/bygglovsbefriade-atgarder.html spec=False poang=2 sekt=None skal=
PROV https://www.ostersund.se/bygga-bo-klimat-och-miljo/bygga/bygga-nytt-andra-eller-riva/bygglov/ritningar-och-handlingar.html spec=False poang=2 sekt=None skal=
PROV https://www.ostersund.se/bygga-bo-klimat-och-miljo/bygga/bygga-nytt-andra-eller-riva/anmala-byggatgard.html spec=False poang=1 sekt=None skal=
INGEN_KANDIDAT 2380
BAST https://www.ostersund.se/bygga-bo-klimat-och-miljo/bygga/bygga-nytt-andra-eller-riva/bygglov/bygglovsguiden.html poang=7
CITAT ara minst 50% genomsiktligt och vara högst 1,2 meter högt." Eldstad Läs mer här: Guide för att anmäla byggåtgärd. Skyltar och ljusanordningar Om du ska sätta upp, flytta eller på annat sätt ändra en s
```

Ingen kandidat ar eldstadsspecifik; 2380 oforandrad i data.

## BEP - kalibrering och avslut

Status: AVVIKELSE (bilagetraff 25/36 = 69.4 % utan 0163 - under mal 70 %; andra malen OK)

### Per-kommun-tabell

```
0115 vallentuna  spec=True  metod=sitemap           bilagor=10  bilagetraff=3/3  pdf=0
0117 osteraker   spec=True  metod=websearch+hopp    bilagor=13  bilagetraff=3/4  pdf=2
0123 jarfalla    spec=True  metod=sitemap           bilagor=6   bilagetraff=2/4  pdf=0
0160 taby        spec=True  metod=sitemap           bilagor=4   bilagetraff=2/4  pdf=0
0162 danderyd    spec=True  metod=sitemap           bilagor=2   bilagetraff=2/3  pdf=0
0163 sollentuna  spec=False metod=robots            bilagor=0   bilagetraff=0/4  pdf=0
0186 lidingo     spec=True  metod=websearch         bilagor=5   bilagetraff=3/5  pdf=0
0188 norrtalje   spec=True  metod=sitemap           bilagor=4   bilagetraff=3/3  pdf=0
2321 are         spec=True  metod=websearch         bilagor=6   bilagetraff=4/5  pdf=0
2380 ostersund   spec=False metod=websearch         bilagor=1   bilagetraff=0/2  pdf=0
2580 lulea       spec=True  metod=websearch+info    bilagor=15  bilagetraff=3/3  pdf=0
```

### Kalibrera-utdata

```
BAF-traff: 11/11 (mal 11/11)

| kod | profil (Y) | skord | traff X/Y | not |
| 0115 | 3 | 5 | 3/3 |  |
| 0117 | 4 | 4 | 3/4 |  |
| 0123 | 4 | 3 | 2/4 |  |
| 0160 | 4 | 2 | 2/4 |  |
| 0162 | 3 | 2 | 2/3 |  |
| 0163 | 4 | 0 | 0/4 | inga bilaga_rader pa sidan |
| 0186 | 5 | 4 | 3/5 |  |
| 0188 | 3 | 3 | 3/3 |  |
| 2321 | 5 | 6 | 4/5 |  |
| 2380 | 2 | 1 | 0/2 |  |
| 2580 | 3 | 7 | 3/3 |  |

BAG-traff totalt: 25/40 = 62.5 % (mal 70)
```

### Mal-jamforelse

```
Mal 1 Bilagetraff >= 70 % utan 0163:   AVVIKELSE  25/36 = 69.4 %  (forvantat 70; faktiskt 69.4)
Mal 2 Eldstadsspecifik >= 9/10 utan 0163:  OK  9/10 (alla utom 2380)
Mal 3 Ingen kommun lagre an 653:        OK  (alla kommuner oforandrade X/Y)
Mal 4 Ingen pdf-traff pa icke-spec sida: OK  (2380 spec=False har ingen kalla=pdf; 0163 ej natt)
```

### PDF-indikationens effekt

2 PDF-rader tillkom i 0117 Osteraker (`kalla=pdf`): tva Kontrollplan-blanketter via filnamnet `MALL%20-%20Kontrollplan%20-%20ELDSTAD...`. Profilen for 0117 saknar `kontrollplan`, sa raderna hojer skord_ord med 1 (fran 3 till 4) men profilen begar `{planritning, fasadritning, sektionsritning, prestandadeklaration}` dar `sektionsritning` fortfarande inte finns i sektionens text - traff forblir 3/4.

Ovriga 10 kommuner: inga PDF-lankar i sektionen/sidan vars filnamn/lanktext matchar HANDLING_ORD inom gatingen (spec=True + eldstadsord i narmaste h2/h3 eller stycket). Jarfalla (0123) `Kontrollplan_installation_eldstad.pdf` ligger inte pa den slutliga eldstad-sidans main; den fangas i tidigare `_godkanna`-filter (filtyp:pdf) under crawlen och natar aldrig `pdf_bilagor_fran_*`.

### Tester

Pytest-slutrad:
```
64 passed in 0.55s
```

Nya tester i `tests/test_skordare_621.py`:
- `test_pdf_lank_i_sektionen_ger_kalla_pdf`
- `test_pdf_lank_utan_eldstadsord_ger_ingen`
- `test_pdf_lank_dubblett_hoppas_over`

HELA SVITEN KORS INTE (per spec).

Playwright-slutrad: EJ KORD (nattsession, inga UI-andringar).

Nyckelord: SAMLAT

## Forslag

- 0123/0160: PDF-filnamn med handlingsord ligger pa startsidans/bygglovssidans HTML, inte pa den slutliga eldstad-sidan. `pdf_bilagor_fran_*` kors bara mot slutsidan. Ett tillagg: logga PDF-lankar som matchar HANDLING_ORD aven under mellansteg (startsida, bygg-lank, sitemap-prov) och lata dem foljas som "indikation" nar slut-sidans bilagetraff ligger under profilen. Kraver separat spec.
- 0117 sektionsritning: profilen begar `Fasad- och sektionsritning` men text pa osteraker-sidan har bara `fasadritning`. Om `fasad` ocksa matchade `sektionsritning` i `kalibrera.py::skord_ord` skulle traffet bli 4/4. Kraver regelbeslut (jamfor med andra kommuner som redovisar bagge separat).
- 2380 Ostersund: ingen eldstadsspecifik publik sida nads av de 5 kandidaterna; bast ar `bygglovsguiden.html` med poang 7 men saknar handling-tackning. Citatet namner att "Eldstad" finns som "Las mer har" - lanken ligger alltsa en niva djupare men respekteras inte av nuvarande kandidatlistor. Framtida WebSearch kan prova att identifiera den djupare eldstad-sidan.
- Malet 70 %: ett tillagg av `fasad -> sektionsritning` eller en policyfraga om 0163 Sollentuna (robots_disallow) ska draas ut helt vore vagar framat. Kraver beslut.

## HEAD

```
HEAD natt/2026-11-28:    4f4bf8c084c2a584edfecb4b5db99320cdad1e4e
origin/natt/2026-11-28:  4f4bf8c084c2a584edfecb4b5db99320cdad1e4e
origin/main:             80f71c61282234db569f67c91d1a2e0850d9f6e0
git branch --show-current: main
VPS: ej kontrollerad
```

SAMLAT
