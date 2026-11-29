# Kort granskning session 673

## COMMITS
Gren: origin/natt/2026-11-28 (ur rapport.md)
4f4bf8c Skordare 673: PDF-filnamn som bilageindikation

## FALLNA KOMMANDON
- 2026-11-28T00:05:35Z exit=1 python3 -m pytest tests/test_skordare_621.py -x -q
- 2026-11-28T00:06:02Z exit=1 python3 -m pytest tests/test_skordare_621.py -x -q
- 2026-11-28T00:06:42Z exit=1 python3 -m pytest tests/test_skordare_621.py tests/test_grundprofil_620.py tests/test_docs_storlek.py -q
- 2026-11-28T00:07:07Z exit=1 python3 scripts/skordare_290/sok_kommun.py 2380
- 2026-11-28T00:11:12Z exit=2 grep -l \"kalla\": \"pdf\" /Users/max/StartKlart/output/kartlaggning_621/
- 2026-11-28T00:17:35Z exit=1 git add scripts/skordare_290/sok.py scripts/skordare_290/kor.py scripts/skordare_290/sok_kommun.py tests/test_skordare_6

## SVITEN
(inga)

## TESTANDRINGAR
- Edit tests/test_skordare_621.py (HEAD)
  - gammal: self.assertEqual(pdf_count, 1)
  + ny: self.assertTrue(any(r.get('url', '').endswith('Kontrollplan.pdf')

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BEN - grund
Status: OK
## BEO - PDF-filnamn och 2380
Status: OK
### PDF-filnamn som bilageindikation
## BEP - kalibrering och avslut
Status: AVVIKELSE (bilagetraff 25/36 = 69.4 % utan 0163 - under mal 70 %; andra malen OK)
### PDF-indikationens effekt

## FORSLAG
- 0123/0160: PDF-filnamn med handlingsord ligger pa startsidans/bygglovssidans HTML, inte pa den slutliga eldstad-sidan. `pdf_bilagor_fran_*` kors bara mot slutsidan. Ett tillagg: logga PDF-lankar som matchar HANDLING_ORD aven under mellansteg (startsida, bygg-lank, sitemap-prov) och lata dem foljas som "indikation" nar slut-sidans bilagetraff ligger under profilen. Kraver separat spec.
- 0117 sektionsritning: profilen begar `Fasad- och sektionsritning` men text pa osteraker-sidan har bara `fasadritning`. Om `fasad` ocksa matchade `sektionsritning` i `kalibrera.py::skord_ord` skulle traffet bli 4/4. Kraver regelbeslut (jamfor med andra kommuner som redovisar bagge separat).
- 2380 Ostersund: ingen eldstadsspecifik publik sida nads av de 5 kandidaterna; bast ar `bygglovsguiden.html` med poang 7 men saknar handling-tackning. Citatet namner att "Eldstad" finns som "Las mer har" - lanken ligger alltsa en niva djupare men respekteras inte av nuvarande kandidatlistor. Framtida WebSearch kan prova att identifiera den djupare eldstad-sidan.
- Malet 70 %: ett tillagg av `fasad -> sektionsritning` eller en policyfraga om 0163 Sollentuna (robots_disallow) ska draas ut helt vore vagar framat. Kraver beslut.
