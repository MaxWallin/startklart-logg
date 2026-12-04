# Kort granskning session 760

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-12-03T10:10:25Z exit=1 ls /Users/max/StartKlart/output/utkast_fasB/

## SVITEN
(inga)

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BNU — indata
Status: OK
## BNV — regelmotor
Status: OK
## BNW — exempelpaket_760
Status: OK
## BNX — titelfalt
Status: OK

## FORSLAG
- Spara `scripts/paket_lahall_760.py` som variant av `paket_lahall_615c.py` med `sym = bredd/4`-placering som referens för fler exempelpaket (BFS-rimliga skorstenshöjder vid asymmetrisk placering).
- Komplettera `output/utskick_2026-11-23/lahall/sammanfattning.json` med ett fält `cc_skorsten_nock_m` så framtida sessioner slipper leta måttet i PDF-texten.
- Lägg till ett regressionstest som matar två placement-värden (nära nock + mitt mellan nock och långsida) och bekräftar att `Skorsten över takbeläggning` höjs när takytan sjunker — skulle fånga om regelmotorn någon gång slutar räkna om skorstenshöjden efter flytt.
