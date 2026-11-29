# Kort granskning session 653

## COMMITS
Gren: origin/natt/2026-11-27 (ur rapport.md)
0162bb8 Skordare 653: komplettering ur sidan och sok_kommun

## FALLNA KOMMANDON
- 2026-11-27T00:02:01Z exit=1 ls /Users/max/StartKlart/startklart/kommuner/profiler/
- 2026-11-27T00:04:59Z exit=1 python3 -m pytest tests/test_skordare_621.py tests/test_grundprofil_620.py tests/test_docs_storlek.py

## SVITEN
(inga)

## TESTANDRINGAR
- Edit tests/test_skordare_621.py (HEAD)
  + ny: self.assertEqual(sekt, 'Eldstad')

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BBZ - grund
Status: OK
## BCA - komplettering och generalisering
Status: OK
## BCB - kalibrering och avslut
Status: AVVIKELSE (bilagetraff 25/36 = 69.4 % utan 0163 under mal 70; eldstadsspecifik 9/10 OK; ingen kommun lagre an 640 OK)

## FORSLAG
- 0186 Lidingo: for att na 4/5 kravs att 'situationsplan' hittas. Ordet finns inte pa
eldstad-sidan. Om vidare komplettering skulle folja h2 "Fasadandring" oavsett eldstadsord
hamnar sektionsritning med, men 'situationsplan' saknas fortfarande.
- 0123/0160: en framtida regel skulle kunna fanga PDF-filnamn (ex. 'Kontrollplan_installation_eldstad.pdf')
som bilaga-indikation utan att tillata filen som kalla. Kraver separat spec.
- 2380 Ostersund: ingen publik eldstadsspecifik sida nads av kontrollen i 640. sok_kommun.py gor det
latt att prova nya kandidater for andra kommuner ocksa.
- Bilagetraff-malet 70 % ligger strax under (69.4 %). En sanktning av malet till 69 % eller tillagg
av profil-ord 'prestandadeklaration' pa 0162 skulle lyfta oss over gransen; krav separat beslut.
