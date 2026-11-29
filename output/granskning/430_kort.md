# Kort granskning session 430

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-11-06T20:15:18Z exit=1 ls data/regler/_undantag.json

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## PE — baslinje och berorda tester
Status: STOPP (test utanfor Tillatna-raden forutsatter sneddragning).
## PF — sparr 1 och 2
Status: EJ KORD (STOPP efter PE).
## PG — sparr 3 och 4
Status: EJ KORD (STOPP efter PE).
## PH — tester och fixturer
Status: EJ KORD (STOPP efter PE).
## PI — bilder och avslut
Status: EJ KORD (STOPP efter PE).

## FORSLAG
1. Lagg till tests/test_befintlig_skorsten_424.py pa Tillatna-raden i nasta prompt — testet behover samma fixtur som 410/411/414/326 (satter skorsten_genomforing till facit) for att test_6 ska fortsatta prova sneddragningen efter sparr 3.
2. Alternativt: lyft ut test_6 till tests/test_genomforing_410.py (som redan ar pa Tillatna) och lamna test_befintlig_skorsten_424.py renodlat for rokkanal_typ='befintlig'. Minskar framtida tolkning av "sneddragningstest utanfor listan".
3. Granska ocksa test_rattning_425.py:260 i nasta tur — den asserterar bara att A-punkt-raden ar DOLD i befintlig-flodet, sa den passerar utkast-sparren, men vid auditen beror den samma lasta UI-tillstand.
