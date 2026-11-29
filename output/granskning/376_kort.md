# Kort granskning session 376

## COMMITS
13819c6 feat(session376): fem steg, steg 2 utan fastighet, inga granspunkter

## FALLNA KOMMANDON
- 2026-11-03T16:26:17Z exit=2 grep -ln eld-fastighet-summary /Users/max/StartKlart/startklart /Users/max/StartKlart/static /Users/max/StartKlart/scrip
- 2026-11-03T16:27:10Z exit=1 python3 -m pytest tests/test_justeringar_376.py::test_c_steg2_saknar_fastighetssektion tests/test_justeringar_376.py::te
- 2026-11-03T16:32:53Z exit=1 python3 output/e2e_376/ta_bilder.py
- 2026-11-03T16:33:54Z exit=1 python3 output/e2e_376/ta_bilder.py
- 2026-11-03T16:34:54Z exit=1 python3 -c $'\nfrom playwright.sync_api import sync_playwright\nwith sync_playwright() as pw:\n    br = pw.chromium.laun
- 2026-11-03T16:38:10Z exit=1 python3 output/e2e_376/ta_situationsplaner.py

## SVITEN
(inga)

## TESTANDRINGAR
- Edit tests/test_nummerfalt_347.py (HEAD)
  - gammal: assert 'LAH\u00c4LL' in txt.upper() and '12:9' in txt, txt
  - gammal: assert 'MENJA' in txt.upper() and '6' in txt, txt
  + ny: assert v['t'].upper() == 'LAH\u00c4LL', v
- Edit tests/test_stegmatare_rokkanal.py (HEAD)
  - gammal: assert s['step4_syns'] == s['fasad_aktiv'], (v, s)
  - gammal: assert s['line4_syns'] == s['fasad_aktiv'], (v, s)
  + ny: assert s['step4_syns'] is True, (v, s)
- Edit tests/test_fasad_forhandsvisning.py (HEAD)
  + ny: assert et in h, et
- Write tests/test_justeringar_376.py (ny)

## BORTTAGNA ELLER SKIPPADE
- tests/test_nummerfalt_347.py: pytest.skip('MENJA saknas i config/testfastigheter.csv')
- tests/test_nummerfalt_347.py: pytest.skip('MENJA saknas i config/testfastigheter.csv')

## STATUS PER BETECKNING
## HC — stegmataren fem steg (FEMSTEG)
## HD — sektionen Fastighet bort (FASTIGHET)
## HE — granspunkter bort (GRANSPUNKT)
## HF — tester, bilder, avslut (granska)

## FORSLAG
- Flytta `_granspunkter_c` + `lm.find_granspunkter`-anropen ur routes nu när datan inte används någonstans — ger kortare parallellrunda och minskar koppling till Lantmäteriets GPKG-läsning. Risk: fler tester som mockar `find_granspunkter` behöver uppdateras (`test_gra_karta_263.py` patchar `_granspunkter_c`), så kräver egen beteckning med utökade tillåtna teständringar.
- Session 376:s screenshot av steg 2 (iPhone) visar hela Entreprenör-sektionen (ORG.NR, KONTAKTPERSON, TELEFON, E-POST). Session 374:s produktionsbilder visar bara Företagsnamn eftersom `eldKundflodeApplyFalt` kördes efter `/api/actions/kommunkrav/0160`. Hjälpscriptet `output/e2e_376/ta_bilder.py` kallar `eldWizStep(2)` direkt och hoppar över det anropet — ingen produktionsrisk, men framtida scripts bör kalla `eldKundflodeApplyFalt('0160')` först för representativa KUNDFLODE=1-bilder.
HEAD lokalt: `13819c63edfe099a102a0865787afdf8809212e2`
origin/main: `13819c63edfe099a102a0865787afdf8809212e2`
VPS: ej kontrollerad
