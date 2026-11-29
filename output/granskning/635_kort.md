# Kort granskning session 635

## COMMITS
1e23d79 635 AZC: datadrivet test for skillnadsprofiler
e6608cc 635 AZB: slimmade kommunprofiler + fore-fixture

## FALLNA KOMMANDON
- 2026-11-25T13:58:50Z exit=1 git -C /Users/max/StartKlart add startklart/data/kommuner/0115.json startklart/data/kommuner/0117.json startklart/data/k

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_skillnadsprofiler_635.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AZA - kartlagg
Status: OK
## AZB - skriv om
Status: OK
## AZC - datadrivna tester
Status: OK
## AZD - avslut
Status: OK

## FORSLAG
- Nasta steg i plan 290 (steg 3?): slimma yttrligare genom att identifiera gemensamma falt-mallar (t.ex. "situationsplan + skalor=[400,500,1000]") i grund och lata kommunens falt-array bara innehalla overrides via id-matchning (krver arraymerge i profil.py — stort ingrepp, berakna nyttan fore).
- Utoka `test_3_varje_avvikelse_har_kalla` till att inventera varje scalar-deviation separat (t.ex. koppla 'kundguide_noter' till en explicit kalla istallet for att _meta.kalla racker).
- Fore-fixturen `output/korningar/635/fore.json` ar nu en baslinje som speglar sammanslagen profil — vid framtida grund-andringar bor den regenereras och sparas tillsammans med rapport, eller flyttas in under `tests/fixtures/` om spec tillater.
SAMLAT
