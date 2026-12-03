# Kort granskning session 744

## COMMITS
ce7caf8 Ko 744: Fas B profil + kundguide 0191 Sigtuna; 743 bort ogrundad mening

## FALLNA KOMMANDON
- 2026-12-02T12:13:47Z exit=1 ls /Users/max/StartKlart/output/kartlaggning_744/
- 2026-12-02T12:14:14Z exit=2 grep -l 0191 /Users/max/StartKlart/tests/
- 2026-12-02T12:21:01Z exit=1 diff /Users/max/StartKlart/output/kartlaggning_743/guide_0183.txt /Users/max/StartKlart/output/kartlaggning_744/guide_01
- 2026-12-02T12:21:09Z exit=1 diff /Users/max/StartKlart/output/kartlaggning_743/guide_0139.txt /Users/max/StartKlart/output/kartlaggning_744/guide_01
- 2026-12-02T12:21:12Z exit=1 diff /Users/max/StartKlart/output/kartlaggning_743/guide_0187.txt /Users/max/StartKlart/output/kartlaggning_744/guide_01

## SVITEN
- 2026-12-02T12:53:43Z  4703 passed, 21 skipped, 51 warnings in 1621.28s (0:27:01)
- 2026-12-02T12:53:45Z  4703 passed, 21 skipped, 51 warnings in 1621.28s (0:27:01)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
- Write tests/test_kundguide_fasB_744.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BLZ - profilen (nyckelord: etjanst_svar)
Status: OK
## BMA - kundguiden (nyckelord: kundguide)
Status: OK
### BMA.2: rattning av 743-text (Du f\u00e5r en bekr\u00e4ftelse via e-post)
### BMA.3: oforandrade guider
## BMB - tester, commit (nyckelord: SAMLAT)
Status: OK

## FORSLAG
- Fall 'R\u00f6kkanal' (bara ny skorsten, utan ny eldstad) ej hanterad i etjanst_svar.eldstad_eller_rokkanal-mappningen. Om kundflodet n\u00e5gon g\u00e5ng ska stodja detta fall m\u00e5ste b\u00e5de profilen (ett tredje mappningsf\u00e4lt) och `_bygg_fyll_i_717` (en gren f\u00f6r `rokkanal_typ='rokkanal_endast'` eller liknande) ut\u00f6kas. Spar till en framtida session.
- Kontrollplan-filnamnet ar `4_Kontrollplan.pdf` i zip-filen (fast filnamnskonvention). Spec 744 n\u00e4mnde ett alternativt filnamn 'Forslag_till_kontrollplan.pdf', men \u00e4ndring av zip-filnamnet skulle p\u00e5verka ovriga kommuner och kundfl\u00f6det. L\u00f6sningen: texten i 'Ovriga upplysningar' och kundguidens noter n\u00e4mner att filen ligger i Prestandadeklaration-f\u00e4ltet, s\u00e5 kunden hittar den utan att namnet \u00e4ndras.
- `/api/actions/kommunkrav/{kod}` och `/api/eldstad/fasad_forhandsvisning` fungerar fortsatt mot befintliga regler/kommuner. 0191 ar nu i profilregistret men \u00e4r inte pilot - produktionen begransar fortsatt till PILOTKOMMUNER (ingen praktisk \u00e4ndring).
- Samma observation som 743: `profil_kommuner()` i `scripts/pilotklart.py` inkluderar nu ocks\u00e5 0191. Om `scripts/pilotklart.py --alla` sedan k\u00f6rs mot 0191 misslyckas scriptet eftersom koden inte finns i MATRIS. Spar till n\u00e4r Fas B \u00e4r klart - filtrera p\u00e5 `pilot=True` eller l\u00e4gg till dummy-poster.
- Guidens Fyll i-tabell for open_eplatform i Sigtuna fungerar bara via de nya n\u00f6stade nycklarna (`anmalan_avser` som str\u00e4ng, `eldstad_eller_rokkanal` dict, `ovriga_upplysningar` dict). F\u00f6r kommande Open ePlatform-kommuner som skiljer sig fr\u00e5n Sigtuna (t.ex. andra eldstadsflow-fr\u00e5gor) kan grenen beh\u00f6va expanderas - speca det i taget.
