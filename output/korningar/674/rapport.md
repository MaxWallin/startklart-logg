# Rapport 674 - Natt: arkivera output/parkerat_*

Spec: output/spec/674_natt_stada_parkerat.md (1301 bytes, OK).
Ko/673: KLAR finns (ingen PAGAR utan KLAR/AVBRUTEN).

## BEQ - kontroll

Nyckelord: kontroll.

git branch --show-current:
```
main
```

git status (fore):
```
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

git ls-files (tracked check for parkerat-mappar):
```
(tomt - inga parkerat-mappar sparade i git)
```

Innehall:
```
parkerat_647_648/:
  647_648.patch              15371
  658.patch                  19931
  660.patch                  19931
  662.patch                  30921
  test_inget_register_648.py  2054
  test_vald_byggnad_647.py    2412

parkerat_651/:
  651.patch                      6179
  659/659.patch                 13682
  659/konstruktionshandling.py   1420
  659/konstruktionshandling_651.json 7093
  659/test_konstruktionshandling_651.py 3875
  661/661.patch                  2523
  661/konstruktionshandling.py   1420
  661/konstruktionshandling_651.json 7093
  661/test_konstruktionshandling_651.py 3875
  konstruktionshandling.py       1173
  konstruktionshandling_651.json 7093
  test_konstruktionshandling_651.py 2867

parkerat_666/:
  666.patch                     12724
  667.patch                     15194
  fasad_text.py                  2563
  fasad_text_666.json            9876
  test_fasad_text_666.py         2729
  test_js_regellogik.py           750
  test_not_under_nock_618_667.py 7824
  test_visa_skorsten_472_667.py  9107

parkerat_670/: (tom)
parkerat_671/: (tom)
```

Patch-tabell (bash scripts/k.sh git apply -R --check):

| mapp | fil | inne i main |
|------|-----|-------------|
| parkerat_647_648 | 647_648.patch | nej |
| parkerat_647_648 | 658.patch | nej |
| parkerat_647_648 | 660.patch | nej |
| parkerat_647_648 | 662.patch | nej |
| parkerat_647_648 | test_inget_register_648.py | ej patch |
| parkerat_647_648 | test_vald_byggnad_647.py | ej patch |
| parkerat_651 | 651.patch | nej |
| parkerat_651 | 659/659.patch | nej |
| parkerat_651 | 661/661.patch | nej |
| parkerat_651 | konstruktionshandling.py | ej patch |
| parkerat_651 | konstruktionshandling_651.json | ej patch |
| parkerat_651 | test_konstruktionshandling_651.py | ej patch |
| parkerat_651 | 659/konstruktionshandling.py | ej patch |
| parkerat_651 | 659/konstruktionshandling_651.json | ej patch |
| parkerat_651 | 659/test_konstruktionshandling_651.py | ej patch |
| parkerat_651 | 661/konstruktionshandling.py | ej patch |
| parkerat_651 | 661/konstruktionshandling_651.json | ej patch |
| parkerat_651 | 661/test_konstruktionshandling_651.py | ej patch |
| parkerat_666 | 666.patch | nej |
| parkerat_666 | 667.patch | nej |
| parkerat_666 | fasad_text.py | ej patch |
| parkerat_666 | fasad_text_666.json | ej patch |
| parkerat_666 | test_fasad_text_666.py | ej patch |
| parkerat_666 | test_js_regellogik.py | ej patch |
| parkerat_666 | test_not_under_nock_618_667.py | ej patch |
| parkerat_666 | test_visa_skorsten_472_667.py | ej patch |
| parkerat_670 | (ingen fil) | - |
| parkerat_671 | (ingen fil) | - |

Rad utdata exempel (git apply -R --check):
```
$ bash scripts/k.sh git apply -R --check output/parkerat_647_648/647_648.patch
error: patch failed: static/index.html:6
error: static/index.html: patch does not apply
exit=1
$ bash scripts/k.sh git apply -R --check output/parkerat_651/659/659.patch
error: patch failed: static/js/eldstad.js:4
error: static/js/eldstad.js: patch does not apply
error: patch failed: static/index.html:6
error: static/index.html: patch does not apply
error: patch failed: startklart/routes/eldstad.py:1627
error: startklart/routes/eldstad.py: patch does not apply
exit=1
```

Status: OK

## BER - flytt och avslut

Nyckelord: SAMLAT.

Regel: flytta med mv bara de mappar dar ALLA patchar ar 'ja' och mappen inte ar sparad i git.

Resultat per mapp:
- parkerat_647_648: ligger kvar. Skal: 4 patcher reverse-apply:ar inte rent mot main (inne i main = nej).
- parkerat_651: ligger kvar. Skal: 3 patcher (651, 659, 661) reverse-apply:ar inte rent mot main.
- parkerat_666: ligger kvar. Skal: 2 patcher (666, 667) reverse-apply:ar inte rent mot main.
- parkerat_670: flyttad till output/arkiv/parkerat_2026-11-28/parkerat_670 (tom, inga patcher, ej sparad i git).
- parkerat_671: flyttad till output/arkiv/parkerat_2026-11-28/parkerat_671 (tom, inga patcher, ej sparad i git).

mv-kommandon (kort utdata, ingen hook-sparr):
```
$ bash scripts/k.sh mv output/parkerat_670 output/arkiv/parkerat_2026-11-28/parkerat_670
$ bash scripts/k.sh mv output/parkerat_671 output/arkiv/parkerat_2026-11-28/parkerat_671
```

ls output/arkiv/parkerat_2026-11-28/:
```
total 0
drwxr-xr-x  4 max  staff  128 Nov 28 01:21 .
drwx------@ 6 max  staff  192 Nov 28 01:20 ..
drwxr-xr-x  2 max  staff   64 Nov 27 18:13 parkerat_670
drwxr-xr-x  2 max  staff   64 Nov 27 19:58 parkerat_671
```

Antal filer (find -type f) fore flytt = 26, efter flytt = 26 (fore = efter, inget raderat).

Status: OK

## Forslag

- parkerat_647_648, parkerat_651, parkerat_666 innehaller patcher som inte reverse-apply:ar rent mot main - det bevisar inte att de saknas i main, bara att arbetstradets filer har flyttat sig sedan patchen skrevs. Forslag: i en dagsession diffa manuellt mot commits 647-667 och flytta nar det ar klart att innehallet finns i main.
- parkerat_670 och parkerat_671 var tomma redan vid start; de skulle kunna rensas bort helt i framtiden.

## Slut

git status:
```
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

git branch --show-current:
```
main
```

VPS ej kontrollerad.

SAMLAT
