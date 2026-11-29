# Kort granskning session 411

## COMMITS
619bba1 docs: uppdatera CLAUDE.md och STATUS.md

## FALLNA KOMMANDON
- 2026-11-05T21:14:13Z exit=1 python3 -m pytest tests/test_genomforing_410.py tests/test_skala_ritningar_409.py tests/test_fasad_nvi3000_408.py -q
- 2026-11-05T21:15:11Z exit=1 python3 -m pytest tests/test_genomforing_410.py tests/test_skala_ritningar_409.py tests/test_fasad_nvi3000_408.py -q
- 2026-11-05T21:15:37Z exit=1 python3 -m pytest tests/test_genomforing_410.py::test_pdf_text_innehaller_a_punkt_vid_sneddragning -q
- 2026-11-05T21:24:37Z exit=1 python3 -m pytest tests/test_rattning_411.py -q
- 2026-11-05T21:31:07Z exit=1 python3 -m pytest tests/test_fasadritning_y4.py::test_y3a_sadeltak_lutning_27 tests/test_fasadritning_y4.py::test_y4d_pd
- 2026-11-05T21:33:20Z exit=1 python3 -m pytest tests/test_rattning_411.py tests/test_genomforing_410.py tests/test_skala_ritningar_409.py tests/test_
- 2026-11-05T21:36:50Z exit=1 python3 -m pytest tests/test_fasad_takbelaggning_326.py::test_pdf_text_innehaller_over_takbelaggning -q
- 2026-11-05T21:38:39Z exit=1 python3 -m pytest tests/test_rattning_411.py tests/test_genomforing_410.py tests/test_skala_ritningar_409.py tests/test_

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_rattning_411.py (ny)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## LZ — baslinje (BASLINJE)
Status: OK
## MA — rättning (overlapp)
Status: OK
## MB — tester (cc)
Status: OK
## MC — bilder och avslut (granska)
Status: OK

## FORSLAG
- Gavelvyn ritas i dag som sadeltakstriangel även för valmat (`_rita_tak_gavel` använder sadeltak-formeln för valmat). En egen valmat-gavelprofil med käränning skulle minska visuell inkonsistens när skorstenen står i valmningen och dess bottenkant hamnar betydligt under den ritade apexen.
- Textblockets wrap-bredd räknas i dag från en grov heuristik (1,5 mm per tecken vid fontsize 7). En riktig bbox-mätning efter första ritningen + omrit med rätt bredd skulle vara exaktare, särskilt för långa NVI-texter på smala papper.
- Fasadsteg-screenshoten (F5) kräver full UI-flödesautomation. Ett eget skript i `scripts/screenshot_fasadsteg.py` som fyller mock-data via `fetch`-mock eller via API-anrop till `/api/eldstad/fasad_forhandsvisning` + `page.evaluate('eldWizStep(4)')` skulle låta framtida sessioner verifiera UI-raderna i steg 4 utan att behöva söka fastighet och klicka på kartan.
