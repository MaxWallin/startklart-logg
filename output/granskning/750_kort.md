# Kort granskning session 750

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-12-02T20:32:19Z exit=1 python3 /Users/max/StartKlart/output/korningar/750/resolver_check.py
- 2026-12-02T20:32:32Z exit=2 grep -l \"sektionsritning\" /Users/max/StartKlart/startklart/data/kommuner/

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BMR - nulage
Status: OK
## BMS - forslag
Status: OK

## FORSLAG
- Dela (a) och (b) i tva skilda sessioner. (a) ar liten och kan prioriteras dar 0114 vill se taktackningsmaterial skrivet pa ritningen redan nu. (b) kraver en regelrunda forst (BBR 5:4 + NVI 3000) sa sektion_rokkanal_brannbart kan bli facit innan den anvands i kundhandling.
- Formularfaltet `taktackningsmaterial` passar in i befintlig takform-grid (`static/js/eldstad.js:507`) som en foljdfraga - inget nytt formatblock behovs.
- Fasadritningens blad 2 ar redan "gavelfasad med skorsten over nock" - det kommunen formellt begar ar ALLTSA till 90 % redan uppfyllt. Enda som saknas ar textetiketten "Taktackning: &lt;val&gt;". Detta kan Max vilja visa Upplands Vasby direkt i nasta mejl.
- Overvag att behalla `startklart/generators/sektionsritning.py` som i dag (attefall-mall) men dopa den till `sektionsritning_attefall.py` i (b)-arbetet for att undvika att fel generator kallas for eldstad.
