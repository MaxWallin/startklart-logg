# Kort granskning session 470

## COMMITS
d6cb2b2 470: visa fastighetstyp och avstand fran LM som las-text i kundflodet

## FALLNA KOMMANDON
- 2026-11-09T15:19:24Z exit=2 grep -rn kundflode\\\|KUNDFLODE\\\|AKTIV_KUNDFLODE /Users/max/StartKlart/startklart/routes/mejl.py /Users/max/StartKlart
- 2026-11-09T15:19:27Z exit=2 grep -n KUNDFLODE /Users/max/StartKlart/startklart/mejl/config.py
- 2026-11-09T15:25:53Z exit=1 python3 /Users/max/StartKlart/output/e2e_470/skott.py

## SVITEN
(inga)

## TESTANDRINGAR
- Edit tests/test_fastighetstyp_tilluft_469.py (HEAD)
  - gammal: assert syn == 'dold', 'eld-fastighetstyp-wrap ska vara dolt i kundflode: ' + syn
  - gammal: assert syn == 'dold', 'eld-fastighetstyp-wrap ska vara dolt i kundflode: ' + syn
  + ny: assert syn == 'dold', 'eld-fastighetstyp-wrap (valjfalt) ska vara dolt: ' + syn
- Write tests/test_visa_hamtade_470.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## UT — baslinje
Status: OK
## UU — andringar (KUNDFLODE=1)
Status: OK
## UV — tester, bilder, avslut
Status: OK

## FORSLAG
- Overvag att i framtida sessioner lagga till `narmaste_bostad_m` i LM-datat for `off_property`-byggnader ocksa, sa att las-raden fungerar aven nar eldstaden hamnar i en komplementbyggnad som tar klivet fran huvudbyggnaden.
- `test_fastighetstyp_tilluft_469.py` innehaller nu bade 469:s original-tilluftstester och 470:s uppdaterade Playwright-tester. Nar 469 arkiverats kan de uppdaterade namnen (`test_fastighetstyp_laes_text_...`) flyttas till `test_visa_hamtade_470.py` for att samla alla kundflodes-Playwright i en fil.
