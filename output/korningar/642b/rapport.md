# Rapport 642b — befintlig eldstad + schematisk rokkanal i fasadritning

## BBC — rattning (befintlig)
Status: OK

`startklart/generators/fasadritning.py`: `_rita_invandig_rokkanal` accepterar nu `label_typ` (`invandig`/`befintlig`) och valjer etiketten. Anropen i `_rita_vy_lang` (lang 1605-1620) och `_rita_vy_gavel` (lang 1712-1727) ritar nu aven nar `rokkanal_typ='befintlig'`, utan A-matt och utan sneddragning (eftersom eldstad_x==skorsten_x for befintlig). PNG-filerna:

```
/Users/max/StartKlart/output/korningar/642b/befintlig_F-01.png
/Users/max/StartKlart/output/korningar/642b/befintlig_F-02.png
/Users/max/StartKlart/output/korningar/642b/ny_invandig_F-01.png
/Users/max/StartKlart/output/korningar/642b/ny_invandig_F-02.png
```

Nyckelord: befintlig.

## BBD — tester (passed)
Status: OK

Ny fil `tests/test_fasad_befintlig_eldstad_642.py` (3 tester):

```
tests/test_fasad_befintlig_eldstad_642.py ...                            [100%]
3 passed, 5 warnings in 3.12s
```

Riktat set (nya + 449 + 562 + 501 + 424):

```
71 passed, 5 skipped, 6 warnings in 93.81s (0:01:33)
```

Hela sviten EN GANG via `bash scripts/svit.sh 642b`:

```
FAS A RESULTAT: passed=4370 failed=0 errors=0 skipped=10
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=4446 failed=0 errors=0 skipped=10
```

Inga instabila test behovde omkoras. Nyckelord: passed.

## BBE — avslut (SAMLAT)
Status: OK

Commit `da2caef` pa main med 642 i meddelandet, pushad till origin. git status ren. PNG-renderingarna ligger i `output/korningar/642b/`.

```
da2caeff00956083f3747d7703f513bb8525374a 642b: rita eldstad + streckad rokkanal aven vid befintlig skorsten
```

Nyckelord: SAMLAT.

## Forslag
- Session 642c kan samla kundtext i kundguiden/mejlet som forklarar att eldstadens och rokkanalens placering ar schematisk aven for befintlig skorsten (samma formulering som for invandig, men med ordet 'befintlig').

HEAD main (lokalt): da2caeff00956083f3747d7703f513bb8525374a
origin/main: da2caeff00956083f3747d7703f513bb8525374a
git status: nothing to commit, working tree clean
VPS ej kontrollerad.

SAMLAT
