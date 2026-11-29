# Kort granskning session 658

## COMMITS
(inga)

## FALLNA KOMMANDON
- 2026-11-27T06:16:11Z exit=127 python /Users/max/StartKlart/output/korningar/658/skarmbild.py

## SVITEN
- 2026-11-27T06:45:25Z  10 skipped (hel svit)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
- Edit tests/test_visa_hamtade_470.py (HEAD)
  - gammal: assert 'narmaste_bostad_m' in js
  + ny: assert 'narmaste_bostad_m' in py
- Edit tests/test_visa_hamtade_470.py (HEAD)
  - gammal: assert s['ft_row'] == 'synlig', s
  - gammal: assert s['ft_text'] == 'Villa/sm\u00e5hus', s
  + ny: assert s['kalla'] == 'dold', s
- Edit tests/test_fastighetstyp_tilluft_469.py (HEAD)
  - gammal: assert las_syn == 'synlig', 'eld-sel-fastighetstyp (las-rad) ska vara synlig: ' + las_syn
  - gammal: assert las_text == 'Villa/sm\u00e5hus', 'las-text ska vara "Villa/smahus": ' + las_text
  + ny: assert las_syn == 'dold', 'eld-sel-fastighetstyp (las-rad) ska vara dold: ' + las_syn
- Edit tests/test_visa_skorsten_472.py (HEAD)
  - gammal: assert 'Ur registret:' in js
  + ny: assert 'Ur registret:' not in js

## BORTTAGNA ELLER SKIPPADE
- bash: bash scripts/k.sh git checkout -- static/index.html static/js/eldstad.js static/js/map.js tests/test_visa_hamtade_470.py

## STATUS PER BETECKNING
## BCK - patch
Status: OK
## BCL - testandringar
Status: OK
## BCM - svit och commit
Status: STOPP (21 failed i fas A - icke tillatna testfiler)

## FORSLAG
De 21 failures faller alla pa att tester (284, 387, kontrakt, 472:199/214, 282, 211, 297, 219, 466, 189) kontrollerar den gamla texten 'Ur registret' eller 'registret' som patchen 648 avskaffar. Specen for 658 ger inte mandat att andra dem. Forslag: ta fram en separat spec 659 som listar samtliga 21 testrader + text-asserts som behover uppdateras (fran 'Ur registret' till inget prefix, resp 'registret svarar inte' -> 'produktinformationen kan inte laddas'), och kor hela flytten dar. 658.patch ligger kvar som underlag. Fall sedan 658:s tva nya testfiler + den godkanda 469/470/472-delen in i den nya specens svit nar textbytet ar genomfort i alla tester.
