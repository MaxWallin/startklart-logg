# Kort granskning session 722

## COMMITS
Gren: origin/natt/2026-12-01 (ur rapport.md)
f8172fb Skordare 722: skarpare vinnarvillkor i andra passet

## FALLNA KOMMANDON
- 2026-12-01T00:13:19Z exit=127 python -m pytest tests/test_skordare_621.py -x

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BJT - skarpare villkor
Status: OK
## BJU - omprovning, samling, kalibrering och avslut
Status: AVVIKELSE

## FORSLAG
- 0885 Borgholm: sidan listar ingreppstyper utan att skriva ut ordet "anmalan" i narheten. En mojlig fortsattning ar att komplettera `innehall_ar_eldstad_anmalan` med fler signalord ("installera en ny eldstad kraver", "lamna in"), men sedan ocksa losa trosklar sa inte kundtexter urholkas.
- 2560 Alvsbyn: sidan satter `<main>` runt google-translate-script; huvudinnehall plockar JS-stump. Framtida forbattring: om `huvudinnehall` plockar HTML dar >50 % ar javascript, fall tillbaka till body-minus-nav/header/footer eller nasta `<main>`-block.
- 2023 Malung-Salen: narheten slar pa hublurrubrik ("Bygglov, ..., anmalan om eldstad m.m."). En stramare pass2-kontroll vore att kravera minst ett HANDLING_ORD i huvudinnehall (planritning/situationsplan/kontrollplan/prestandadeklaration) for att skilja hubben fran en specifik eldstadssida. Kraver ny spec; inte infort nu.
