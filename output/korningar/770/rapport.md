# Rapport Ko 770 - sektionsritning rattningar efter granskning

## BOY
Nyckelord: sektion_lahall

Rattade 1-6 i startklart/generators/sektion.py (ingen andring i mattlinje.py):
1. Lodratta mattkedjor med linje + 45-gradersandmarken + dashed
   hjalplinjer (Nock, Takfot, Skorstenens topp, Skorsten over nock,
   Skorsten over taktackning). "Over nock" och "over taktackning"
   placerade intill skorstenen (sy_m+0,6 resp sy_m+1,2) i stallet for
   bredd+2,0/+3,0. set_clip_on(False) pa ax.artists (som fasaden) sa
   linjerna utanfor xlim renderas.
2. Skorstenen ovanfor taket: ny _rita_skorsten_massiv (vit fylld
   rektangel med svart kontur, bredd=sb) ersatter den streckade
   rokkanalen i det intervallet. Rokkanal under taket forblir streckad.
3. Takisoleringen clippas till takpolygonen via set_clip_path mot
   ett genomskinligt tak_patch (iso_clippad=True i meta).
4. Rokkanal-etiketten flyttad till rumshojd (mitt mellan golv+eldstad
   och vagg-0,2) och text uppdaterad till "Rokkanal (invandig,
   schematisk)" eller "Rokkanal (befintlig, schematisk)".
5. Genomforingar: vagg (bjalklag) tillagd forutom takbel_m, sa
   tvarstrecken ritas bade dar rokkanalen piercer bjalklaget och
   yttertaket.
6. Nyckelplan: ny _rita_snittlinje_nyckelplan ritar streckprickad
   snittlinje genom skorstenens punkt vinkelratt mot OBB:ns langsta
   sida, med 'A'-text + pilar i bada andar, och en fylld svart
   kvadrat + "Eldstad / skorsten"-ledartext dar skorstenen star.

Render av Lahall 12:9 med samma script som 769
(/tmp/boy_770.py laser output/exempelpaket_760/indata.json och
skriver sektion_lahall.pdf, .png, fasad_lahall.png).

```
SEKTION: 50 5.27 1.5 0.45 2.17
MATTLINJER: [('takfot', -0.8, 0.0, 2.6, True), ('nock', -1.8, 0.0, 4.82, True), ('skorstenens_topp', 9.6, 0.0, 5.27, True), ('skorsten_over_nock', 2.77, 4.82, 5.27, True), ('skorsten_over_taktackning', 3.38, 3.77, 5.27, True)]
SKORSTEN_REKT: {'xl_m': 2.05, 'xr_m': 2.3, 'y_bot_m': 3.774, 'y_topp_m': 5.27, 'bredd_m': 0.25, 'solid': True}
ISO: True [2.8, 3.2]
SNITT: True ELDSTAD: True
FASAD: 50 5.27 1.5 0.45 2.17
```

Status: OK

## BOZ
Nyckelord: test_sektion_ritning_770

Ny tests/test_sektion_ritning_770.py (7 tester). Inga befintliga
tester andrade.

```
bash scripts/k.sh python3 -m pytest tests/test_sektion_ritning_770.py -x -q
.......                                                                  [100%]
7 passed in 5.91s
```

Status: OK

## BPA
Nyckelord: SAMLAT

Hela sviten en gang (bash scripts/svit.sh 770):

```
FAS A RESULTAT: passed=4865 failed=1 errors=0 skipped=21
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT:  passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT:   passed=4941 failed=1 errors=0 skipped=21
```

Fas A hade ett rott test (kand instabil playwright-fil):
test_ag2_pilotrutan.py::test_ag2_kundflode_pilotruta_pa_alla_fyra_steg.
Omkord en gang per spec:

```
bash scripts/k.sh bash scripts/server.sh start
NEON VAKEN 0.3
SERVER OK
bash scripts/k.sh python3 -m pytest tests/test_ag2_pilotrutan.py -x -q
......                                                                   [100%]
6 passed in 25.14s
```

Grona efter omkorning - ingen kodandring, inget nytt pytest-utslag,
enbart commit + push.

```
bash scripts/k.sh git -C /Users/max/StartKlart commit -m 'Ko 770: sektionsritning rattningar efter granskning (fristaende)'
[main 2404efe] Ko 770: sektionsritning rattningar efter granskning (fristaende)
 2 files changed, 319 insertions(+), 20 deletions(-)
 create mode 100644 tests/test_sektion_ritning_770.py

bash scripts/k.sh git -C /Users/max/StartKlart push
To https://github.com/MaxWallin/StartKlart.git
   f27414c..2404efe  main -> main
```

Status: OK

## HEAD
lokalt:    2404efe
origin:    2404efe
VPS:       EJ KORD (ingen deploy denna session, inga serveratgarder)

## Forslag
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
