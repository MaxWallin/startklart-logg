# Kort granskning session 409

## COMMITS
27ec624 docs: uppdatera CLAUDE.md och STATUS.md

## FALLNA KOMMANDON
- 2026-11-05T17:56:37Z exit=1 python3 -m pytest tests/test_skala_ritningar_409.py -q

## SVITEN
(inga)

## TESTANDRINGAR
- Write tests/test_skala_ritningar_409.py (ny)
- Edit tests/test_skala_ritningar_409.py (ny)
  - gammal: assert abs(bredd_langsida - 124.0) < 0.3
  - gammal: assert gaveltreff, 'ingen gavel pa 87 mm: ' + repr(bredder[:5])
  + ny: assert langs_treff, 'ingen langsida pa 124 mm: ' + repr(bredder[:6])
- Edit tests/test_skala_ritningar_409.py (ny)
  - gammal: assert len(bred) >= 4, (
  + ny: assert len(stockar) >= 5, (

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## LP — baslinje
## LQ — mätning av alla ritningar (före)
## LR — rättning
## LS — tester
## LT — bilder och avslut

## FORSLAG
1. Infora en liten skalakontroll i existerande fasadtester (t.ex. `test_fasadritning_y4.py`) som sanity-checkar att vagg-linjen i PDF:en = `langd*10 ± 0,3`. Det hade fangat sessions 131–136:s skalbug innan den natt produktion. Nytta: forhindrar att samma bug smyger in igen. Risk: tester blir langsammare pa grund av PyMuPDF-renderingen.
2. Mata planritning_inomhus-skalan ocksa — matningsscriptet visade att storsta horisontella linjen i planritningen for 12,4 m hus ar 40,6 mm (ej 124). Kan vara en Matplotlib-aspect-equal-effekt men vart att folja upp. Nytta: upptacker potentiell dold skalbug. Risk: ingen.
3. Lagga till en avslutshook som kontrollerar att STATUS.md bytes-storleken inte vaxer ofodad under sessionen (just nu 18 686 / 20 000). Nytta: tidig varning innan test_docs_storlek faller. Risk: minimal.
