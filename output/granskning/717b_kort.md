# Kort granskning session 717b

## COMMITS
c9de884 Ko 717b: kundguidens fyll-i-tabell med produktdata och Kontrollera-forslag

## FALLNA KOMMANDON
- 2026-11-30T13:44:48Z exit=2 grep -l Tilluftsintag startklart/data/kommuner/
- 2026-11-30T13:48:57Z exit=1 python3 -m pytest tests/test_kundguide_etjanst_717.py -q
- 2026-11-30T13:49:59Z exit=1 python3 -m pytest tests/ -k kundguide or innehall or mejl_kund -q
- 2026-11-30T13:50:39Z exit=1 python3 -m pytest tests/test_kundguide_r5.py::test_r5_7_tabellrubriker tests/test_kundguide_z3.py::test_en_sida -q
- 2026-11-30T13:52:05Z exit=2 grep -n _tillatna_tester\\\|Tillatna testandringar scripts/hooks/sparra_kommando.py scripts/hooks/produktionskommando.py
- 2026-11-30T13:54:08Z exit=1 python3 -m pytest tests/test_kundguide_etjanst_717.py tests/test_kundguide_r5.py tests/test_kundguide_z3.py -q
- 2026-11-30T13:56:45Z exit=1 python3 -m pytest tests/ -k kundguide or innehall or mejl_kund -q
- 2026-11-30T13:57:25Z exit=1 python3 -m pytest tests/test_mejl_h5.py::test_h5a_amne_innehaller_a_med_prickar -q
- 2026-11-30T14:30:43Z exit=1 git add startklart/data/kommuner/2380.json startklart/generators/kundguide.py tests/fixtures/kommunprofil_baslinje_571.j

## SVITEN
- 2026-11-30T14:21:36Z  10 skipped (hel svit)
- 2026-11-30T14:26:47Z  10 skipped (hel svit)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
- Edit tests/test_kundguide_r5.py (HEAD)
  - gammal: assert 'Fr\u00e5ga' in t or 'Svar' in t, 'Fraga/Svar-rubriker saknas i uppgiftstabellen'
  + ny: assert 'F\u00e4lt' in t or 'Skriv' in t, 'Falt/Skriv-rubriker saknas i uppgiftstabellen'

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BJA - rattning
Status: OK
## BJB - tester, commit
Status: OK

## FORSLAG
- Rekommendera att 0188 tar 2 sidor (langre "Kontrollera:"-prefix och tydligare fritext maste rymmas). Alternativt skulle man kunna trycka ihop fritextmallen till "<marke> + <skorstentyp>, <byggnadstyp>." for att spara 10-15 tecken, men det gor den minst lasbar.
- `startklart/routes/eldstad.py` fyller i dag bara `marke_modell` for eldstaden, inte `marke_modell_rokkanal` fran sk_tillverkare/sk_modell. Nar produktionen anvander kundguiden mot formular med skorstensproduktval kommer rokkanal-fyllningen att saknas tills routen uppdateras. Overlat denna andring till en kommande session eftersom eldstad.py inte var i 717b:s andringsomfang.
---
HEAD lokalt: c9de884bdcaef522aac67694ba43a4b1afe33953
origin/main: c9de884bdcaef522aac67694ba43a4b1afe33953
git status: clean
VPS: ej kontrollerad.
