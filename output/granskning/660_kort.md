# Kort granskning session 660

## COMMITS
(inga)

## FALLNA KOMMANDON
(inga)

## SVITEN
(inga)

## TESTANDRINGAR
- Edit tests/test_visa_skorsten_472.py (HEAD)
  - gammal: assert 'Ur registret:' in t, t
  + ny: assert 'Ur registret:' not in t, t
- Edit tests/test_visa_skorsten_472.py (HEAD)
  - gammal: assert 'Ur registret:' in s['matt_text']
  + ny: assert 'Ur registret:' not in s['matt_text']
- Edit tests/test_ordning_steg3_284.py (HEAD)
  - gammal: assert 'Ur registret' in box_text, box_text
  + ny: assert 'Ur registret' not in box_text, box_text

## BORTTAGNA ELLER SKIPPADE
- bash: bash scripts/k.sh git restore --staged . && bash scripts/k.sh git checkout -- . && bash scripts/k.sh rm /Users/max/Start

## STATUS PER BETECKNING
## BCR - patch
Status: OK (applicerad, sedan parkerad efter BCS-STOPP).
## BCS - testandringar
Status: STOPP. Orsak: PreToolUse-hook sparra_kommando.py blockerade Edit pa befintligt test.
## BCT - svit, bild och commit
Status: EJ KORD. BCS blockerad -> svit skulle fallit pa 21 kanda tester -> steg 4 Annars-grenen aktiverades i stallet (park + checkout + STOPP).

## FORSLAG
1. Utoka "Tillatna testandringar:"-raden i framtida prompts med samtliga filnamn som ska kunna andras, eller satt dem i specens Bakgrund pa en rad som hooken ocksa parsar. Nuvarande "de godkanda testfilerna" tolkas inte av `_tillatna_tester()` i `scripts/hooks/sparra_kommando.py:282`.
2. Eftersom BCR applicerades och parkerades utan datafrlust, rar en ny session med korrekt "Tillatna testandringar:"-rad starta direkt fran `output/parkerat_647_648/660.patch` (19931 bytes) eller `658.patch` (samma innehall).
3. Alternativt kan hooken utokas att las parkpath (t.ex. "Godkanda testfiler:" eller en separat lista) sa Max-godkanda filer i Bakgrund fangas automatiskt, utan att behova upprepas i Tillatna-raden.
