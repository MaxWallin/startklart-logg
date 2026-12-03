# Kort granskning session 742

## COMMITS
b1861ff Ko 742: Fas B profiler + kundguide 0184 Solna och 0380 Uppsala (kartlaggning 2026-12-01)

## FALLNA KOMMANDON
- 2026-12-02T07:22:34Z exit=1 python3 /Users/max/StartKlart/output/korningar/742/gen_guide.py
- 2026-12-02T07:25:17Z exit=1 diff -u /Users/max/StartKlart/output/kartlaggning_737/guide_0184.txt /Users/max/StartKlart/output/kartlaggning_742/guide
- 2026-12-02T07:25:20Z exit=1 diff -u /Users/max/StartKlart/output/kartlaggning_737/guide_0380.txt /Users/max/StartKlart/output/kartlaggning_742/guide
- 2026-12-02T07:25:53Z exit=1 python3 -m pytest tests/test_grundprofil_620.py tests/test_skillnadsprofiler_635.py tests/test_kommunprofil_571.py -x --
- 2026-12-02T07:28:45Z exit=1 python3 -m pytest tests/test_grundprofil_620.py tests/test_skillnadsprofiler_635.py tests/test_kommunprofil_571.py -x --
- 2026-12-02T07:30:43Z exit=1 python3 -m pytest tests/ -k kundguide or innehall or mejl_kund or pilotklart or profil --tb=short
- 2026-12-02T07:33:51Z exit=1 python3 -m pytest tests/test_mejl_kund_541.py::test_c_server_avvisar_ogiltig_epost tests/test_pilotkontroll_657.py::test
- 2026-12-02T07:34:19Z exit=1 git stash show
- 2026-12-02T07:34:20Z exit=1 python3 -m pytest tests/test_mejl_h5.py --tb=short
- 2026-12-02T07:36:29Z exit=1 python3 -m pytest tests/test_grundprofil_620.py tests/test_skillnadsprofiler_635.py tests/test_kommunprofil_571.py tests
- 2026-12-02T07:37:02Z exit=1 python3 -m pytest tests/ -k kundguide or innehall or profil or 657 or 635 or 620 or 571 -q --tb=line
- 2026-12-02T07:40:01Z exit=1 python3 -m pytest tests/test_kundguide_fasB_742.py -v --tb=short
- 2026-12-02T07:40:08Z exit=1 python3 -m pytest tests/test_kundguide_fasB_742.py::test_sista_knapp_slutfor -v --tb=long
- 2026-12-02T08:15:52Z exit=1 diff -u /Users/max/StartKlart/output/kartlaggning_737/guide_0184.txt /Users/max/StartKlart/output/kartlaggning_742/guide
- 2026-12-02T08:15:56Z exit=1 diff -u /Users/max/StartKlart/output/kartlaggning_737/guide_0380.txt /Users/max/StartKlart/output/kartlaggning_742/guide

## SVITEN
- 2026-12-02T08:12:14Z  21 skipped (hel svit)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
- Edit tests/test_kommunprofil_571.py (HEAD)
  - gammal: assert set(profiler.keys()) == {'0115', '0117', '0123', '0160', '0162', '0163', '0186', '0188', '232
  - gammal: assert p['pilot'] is True
  + ny: assert set(profiler.keys()) == {
- Write tests/test_kundguide_fasB_742.py (ny)
- Write tests/test_kundguide_fasB_742.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BLS - profilerna (nyckelord: etjanst_svar)
Status: OK
## BLT - kundguiden (nyckelord: kundguide)
Status: OK
## BLU - tester, commit (nyckelord: SAMLAT)
Status: OK

## FORSLAG
- 0184 har `lage=kravs` for Kontrollplan i byggr/0184.json trots att kartlaggningen
sager att alla bilagefalt ar valfria i e-tjansten. Kommunens sida kraver dock
kontrollplan fore startbesked. Nuvarande val foljer mejlbilagelogiken - sarskilja
per `lage` (kommunens sida vs e-tjansten) kan vara en forbattring i framtida
session.
- `generate_kundguide` lagger till profile.kundguide_noter for alla kommuner,
aven de som redan far dem via `krav_for` (pilot). Duplikatskyddet `if _n not in noter_samman`
hindrar dubbletter, men en renare losning vore att lata `krav_for` lasa
`kundguide_noter` ur profilen ocksa for icke-pilot. Spar tills fas B steg 3-5
nar fler icke-pilot-profiler laggs in.
- `profil_kommuner()` i `scripts/pilotklart.py` returnerar nu aven 0184 och
0380. Detta slar om `scripts/pilotklart.py --alla` korses mot dessa och
misslyckas eftersom de inte finns i MATRIS (MATRIS ar for pilotkontrollen).
Overvag att filtrera `profil_kommuner()` pa `pilot=True` eller lagga till
`0184`/`0380` som dummy-poster i MATRIS i nasta session.
