# Kort granskning session 751

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-12-02T21:01:08Z exit=2 grep -l $'ostersund\\|�\226stersund\\|2321' /Users/max/StartKlart/output/korningar/730/
- 2026-12-02T21:03:45Z exit=1 which pdftotext
- 2026-12-02T21:03:48Z exit=1 bash -c brew list poppler 2\>\&1 \| head -5\; which pdftotext
- 2026-12-02T21:05:44Z exit=2 grep -l bygglov@\\\|kontaktcenter@\\\|kundcenter@\\\|servicecenter@\\\|@solna\\\|@uppsala\\\|@sundbyberg\\\|@upplands-br

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BMT - paket (nyckelord: paket)
Status: OK
## BMU - mejltext (nyckelord: mejltext)
Status: OK

## FORSLAG
- Lagg till faelt "allman_epost_bygglov" i startklart/data/kommuner/<kod>.json - nytta: automatisk mottagaradress; risk: ingen (frivilligt falt). 7 Fas B-kommuner och 11 Fas A-kommuner saknar detta.
- Producera gavelfasad och sektionsritning till 0114 Upplands Vasby - nytta: stanger kand_lucka i scripts/pilotklart.py:335; risk: nya layouter behover testas.
- Flagga `profil_fastighet_pa_mock` i /api/generate/eldstad - nytta: exempelpaket per kommun utan LM live; risk: oka testytan i routen.
