0184 har `lage=kravs` for Kontrollplan i byggr/0184.json trots att kartlaggningen
sager att alla bilagefalt ar valfria i e-tjansten. Kommunens sida kraver dock
kontrollplan fore startbesked. Nuvarande val foljer mejlbilagelogiken - sarskilja
per `lage` (kommunens sida vs e-tjansten) kan vara en forbattring i framtida
session.
`generate_kundguide` lagger till profile.kundguide_noter for alla kommuner,
aven de som redan far dem via `krav_for` (pilot). Duplikatskyddet `if _n not in noter_samman`
hindrar dubbletter, men en renare losning vore att lata `krav_for` lasa
`kundguide_noter` ur profilen ocksa for icke-pilot. Spar tills fas B steg 3-5
nar fler icke-pilot-profiler laggs in.
`profil_kommuner()` i `scripts/pilotklart.py` returnerar nu aven 0184 och
Detta slar om `scripts/pilotklart.py --alla` korses mot dessa och
misslyckas eftersom de inte finns i MATRIS (MATRIS ar for pilotkontrollen).
Overvag att filtrera `profil_kommuner()` pa `pilot=True` eller lagga till
`0184`/`0380` som dummy-poster i MATRIS i nasta session.
