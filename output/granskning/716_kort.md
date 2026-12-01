# Kort granskning session 716

## COMMITS
(inga)

## FALLNA KOMMANDON
(inga)

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BIV - jamforelse
Status: OK
## BIW - avslut
Status: OK

## FORSLAG
- Nasta session (717) bor fokusera pa spar 1 i diff.md: lagg till en ny tabell "Eldstadsfalt i e-tjansten" i kundguide.py som listar marke/vikt/konstruktion/installator/forbranningsluft/tilluftsintag med fardiga svar fran DoP + orderdata + standardtexter. Loser 7/10 kommuner och ar den enda andring som kraver kod (N). Resterande (T)/(D) kan goras som enkla profiluppdateringar + steg-texter i `startklart/mejl/innehall.py`.
- 2380 behover separat `marke_rokkanal`-falt (sju falt totalt) - overvag om detta ska in i kundguide.py samtidigt eller i en separat omgang.
- 2580 behover eldstadstyp-radio, vaningsval, "Ange rum", "Referens" - stort nog for egen session (kanske session efter 717).
- `profil.bilagelagen.fasadritning.lage_vid_ny_skorsten = "kravs"` for 2580 (ar valfri idag, men e-tjansten kraver den vid Ny skorsten) kan atgardas som bugg.
