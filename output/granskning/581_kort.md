# Kort granskning session 581

## COMMITS
3d23578 Stegmatare: fasadsteget som fore 580, tester sex steg (581)

## FALLNA KOMMANDON
- 2026-11-21T12:43:36Z exit=127 python scripts/vack_neon.py
- 2026-11-21T12:43:52Z exit=1 ps -E -o pid\,command
- 2026-11-21T12:44:01Z exit=1 python3 -m pytest tests/test_stegmatare_rokkanal.py tests/test_justeringar_376.py tests/test_genomforing_steg_577.py tes

## SVITEN
(inga)

## TESTANDRINGAR
- Edit tests/test_stegmatare_rokkanal.py (HEAD)
  - gammal: assert v['dot4_text'] == '5', v
  + ny: assert v['dot4_text'] == '6', v
- Edit tests/test_stegmatare_rokkanal.py (HEAD)
  - gammal: assert s['dot4_text'] == '5', (v, s)
  + ny: assert s['dot4_text'] == '6', (v, s)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## APP — andring (wizard.js)
Status: OK
## APQ — tester, avslut
Status: OK (fyra svit-filer korda; en avvikelse i test_genomforing_steg_577::test_h enligt spec).

## FORSLAG
- 582: justera `test_h_dotetiketter_unika_och_i_foljd_utan_fasad` till `[1,2,3,4,5,6]` (eller rakna bort fasad-dot) och eventuellt sankt font-storlek/bredd pa `.wp-label` sa etiketterna blir hela vid 375 px. `test_h2` (med fasad) passerar redan `[1,2,3,4,5,6]`.
- Overvag att skippa fasad-stegets dot-logic nar panelen saknas (klick leder till icke-aktiverad panel) — kan forvirra piloten.
