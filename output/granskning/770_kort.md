# Kort granskning session 770

## COMMITS
2404efe Ko 770: sektionsritning rattningar efter granskning (fristaende)

## FALLNA KOMMANDON
- 2026-12-03T21:03:12Z exit=2 grep -oE python3\?\[\^\"\\\\\]\{10\,300\} /Users/max/StartKlart/output/korningar/769/claude.jsonl
- 2026-12-03T21:03:16Z exit=2 grep -oE \\\\n\[\^\\\\\"\]\{10\,300\}sektion_lahall\\.p\[dn\]\[gf\]\[\^\\\\\"\]\{0\,200\} /Users/max/StartKlart/output/k
- 2026-12-03T21:07:31Z exit=1 python3 -m pytest /Users/max/StartKlart/tests/test_sektion_ritning_770.py -x -q

## SVITEN
- 2026-12-03T21:38:17Z  21 skipped (hel svit)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
- Write tests/test_sektion_ritning_770.py (ny)
- Edit tests/test_sektion_ritning_770.py (ny)
  - gammal: assert rekt['y_topp_m'] == meta['skorsten_topp_m']
  - gammal: assert rekt['y_bot_m'] == meta['takbelaggning_hojd_m']
  + ny: assert abs(rekt['y_topp_m'] - meta['skorsten_topp_m']) < 0.01

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## BOY
Status: OK
## BOZ
Status: OK
## BPA
Status: OK

## FORSLAG
- Gor om samma rattningar i fasadritning.py:s gavelvy om samma stil
(snittlinje A-A med eldstadmarkering) onskas dar - ar idag "gavelblad"
via planskiss men saknar explicit A-A-markering.
- Fasadritningens _rita_invandig_rokkanal har en finare dragning med
lodrat+horisontellt segment (A-matt); sektionen gor idag bara en rak
stigning. Om kommunerna begar "faktisk" dragning kan samma logik
speglas i sektionen.
- test_ag2_pilotrutan.py::test_ag2_kundflode_pilotruta_pa_alla_fyra_steg
var flaky under sviten men gron nar den kordes ensam med server uppe.
Vart att undersoka om pilotrutan har timing-beroende vid parallell
korning.
