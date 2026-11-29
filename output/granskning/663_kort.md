# Kort granskning session 663

## COMMITS
d74fe11 Ko 663: Skydd C2a konstruktionshandling pa servern

## FALLNA KOMMANDON
- 2026-11-27T09:20:06Z exit=1 git apply --3way output/parkerat_651/661/661.patch
- 2026-11-27T09:20:59Z exit=2 grep -n konstruktionshandling startklart/rules/konstruktionshandling.py
- 2026-11-27T10:00:58Z exit=1 python3 output/korningar/663/skarmbild.py

## SVITEN
- 2026-11-27T10:00:23Z  4425 passed, 10 skipped, 51 warnings in 1541.26s (0:25:41)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BDA - orsak
Status: OK
## BDB - rattning
Status: OK
## BDC - svit, bild och commit
Status: OK

## FORSLAG
1. 661.patch (output/parkerat_651/661/661.patch) sparades som delta mot 659 istallet for fulltotal mot origin. Forslag: nar nasta session parkerar efter misslyckad svit, savas en "full patch mot origin/main" (ex. `git diff origin/main > N.patch`) sa att en enda `git apply` racker. Eller: inkludera kedjan explicit i specen (applicera 659.patch + 661.patch).
2. Testinstabilitet i test_c_hjalptext_syns_i_steg3_iphone_kf1 (tests/test_sidnamn_532.py) berodde pa att hjalptext-elementet hann inte fa layout nar getBoundingClientRect anropades under hog last. En wait_for_function med w>0 && h>0 (timeout 5s) satter rimlig vantan. Overvag en projektbred helper (_vanta_pa_layout) som andra tester som matter bounding boxes kan aterbruka.
3. Spec BDA sa "git apply --3way output/parkerat_651/661/661.patch" men den patchen innehaller inte C2a-arbetet - bara en bump + 2 testrader. Markera i specen vilken bas-patch som ska appliceras forst om det handlar om en kedja.
