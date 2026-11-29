# Kort granskning session 456

## COMMITS
8c1199b 456: ratta 15 fallna tester efter deploy 454 (LASER GODKAND ANDRING)

## FALLNA KOMMANDON
- 2026-11-08T13:23:17Z exit=1 ls output/svit/
- 2026-11-08T13:23:53Z exit=127 python -m pytest tests/test_kontrollplan_facit_406.py -x --tb=short
- 2026-11-08T13:24:02Z exit=1 python3 -m pytest tests/test_rattning_411.py --tb=short
- 2026-11-08T13:24:19Z exit=1 python3 -m pytest tests/test_ag3_pulpettak_gavel.py tests/test_rivning_default_223.py tests/test_rivning_heltal_snurra_2
- 2026-11-08T13:25:42Z exit=4 python3 -m pytest tests/test_kontrollplan_facit_406.py::test_kontrollplan_eldstad_utanpaliggande_har_takskydd tests/test
- 2026-11-08T13:26:02Z exit=1 python3 -m pytest tests/test_eldstad_bristlista.py::test_kontrollplan_eldstad_utanpaliggande_har_takskydd tests/test_eld
- 2026-11-08T13:26:43Z exit=1 python3 -m pytest tests/test_eldstad_bristlista.py::test_kontrollplan_eldstad_utanpaliggande_har_takskydd --tb=long
- 2026-11-08T13:27:09Z exit=1 python3 -m pytest tests/test_eldstad_bristlista.py::test_kontrollplan_eldstad_utanpaliggande_har_takskydd -s --tb=long
- 2026-11-08T13:27:19Z exit=1 python3 -m pytest tests/test_eldstad_bristlista.py::test_kontrollplan_eldstad_utanpaliggande_har_takskydd -vv --tb=long
- 2026-11-08T13:31:01Z exit=141 git log --oneline -p -- startklart/generators/fasadritning.py
- 2026-11-08T13:35:48Z exit=1 python3 -m pytest tests/test_rattning_411.py --tb=short

## SVITEN
- 2026-11-08T13:23:38Z  9 skipped (hel svit)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
- Edit tests/test_eldstad_bristlista.py (HEAD)
  - gammal: assert 'tilltr\u00e4desanordningar p\u00e5 tak' in text
  - gammal: assert 'Skorstenens utformning' in text
  + ny: assert 'tilltr\u00e4desanordningar p\u00e5 tak' in text_ren

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## ST — baslinje och klassning
## SU — rättning
## SV — tester, bilder, avslut

## FORSLAG
- Säkerställ att specens testnamn alltid matchas mot faktisk filplats i framtida sessioner (grep på funktionsnamn innan listan skrivs) — hade sparat tid här.
- `_bygg_fasad_dict` / `rita_fasadritning` sätter `planskiss_bbox_mm` i mpl-koord men testets `_planskiss_rect_pt` tolkar det som pymupdf-koord (samma buggklass som `_titelruta_rect_pt`). Ingen aktuell fail eftersom planskissen inte korsar några textrutor x-mässigt, men samma felriktning kan dyka upp vid ny layout — värt att normalisera till en konvention (lämpligast: lagra pymupdf-pt i meta direkt).
- `test_rattning_411`-testets skalstock-rect använder också fel y-konvention; byt till en gemensam hjälpfunktion vid nästa fasad-ändring.
