# Kort granskning session 746

## COMMITS
6b87438 Ko 746: pilotkontrollen omfattar Fas B

## FALLNA KOMMANDON
- 2026-12-02T14:21:58Z exit=2 grep -l etjanst_falt /Users/max/StartKlart/startklart/data/kommuner/
- 2026-12-02T14:43:42Z exit=1 ps -p 78604 -o pid\,etime\,cmd

## SVITEN
- 2026-12-02T14:57:05Z  21 skipped (hel svit)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
- Write tests/test_pilotklart_fasB_746.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BMF - MATRIS (Status: OK)
## BMG - korning (Status: OK)
## BMH - tester, commit (Status: OK)

## FORSLAG
- Nar bolaget bildas och OMBUDSMODELL=startklart aktiveras, satt `pilot=True` i de sex Fas B-profilerna (0184, 0380, 0183, 0139, 0187, 0191). Pilotkontrollen kommer da att gora riktiga /api/generate/eldstad-anrop; `kand_lucka` kan tas bort for dessa sex. MATRIS-entryn har exakta vardena fran kartlaggningen redan pa plats.
- 0114 forblir kand_lucka tills sektionsritning och gavelfasad genereras (ritmotor-utvidgning, stor andring).
- Overvag en separat spec som gor pilotkommun-switchen (pilot flip + regressionstillegg); da kommer MATRIS-korningen direkt validera profilerna mot API-svaret.
