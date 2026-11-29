# 638 - Skydd del C1: rivningens klassning (_rvRakna) till servern

## BAL - facit

Status: OK

Node-skriptet laddar `_rvRakna` ur `static/js/rivning.js` oran-
drat och kor funktionen over matrisen inom (true/false/null) *
area (null/0/49/50/50.1/120/250) * lovfri (true/false) * kultur-
hist (true/false) = 84 kombinationer. Fordelning i facit:

```
9   "legal_type": "fri"
25  "legal_type": "lov"
6   "legal_type": "anm"
44  "legal_type": "okand"
```

Kor av facit:

```
$ bash scripts/k.sh node output/korningar/638/facit.mjs
skrev 84 rader till /Users/max/StartKlart/tests/fixtures/rivning_klassning_638.json
```

## BAM - klassificera

Status: OK

Ny modul `startklart/rules/rivning_klass.py` med konstanten
`ANMALAN_GRANS_KVM = 50.0`, bedomningslogik och rubrik/text/
docs/generera-falt. Ny route `POST /api/rivning/klassificera`
registrerad via `klass_router` i `startklart/routes/rivning.py`
och `startklart/server.py`. `static/js/rivning.js` anropar routen
asynkront; `_rvRakna` samt alla trosklar och rubrik-/nasta-steg-
texter ar borta.

Bevis trosklarna ar borta:

```
$ bash scripts/k.sh grep -cE "50\.0|> *50" static/js/rivning.js
0
```

Bevis rubrik- och nasta-steg-texter ar borta:

```
$ bash scripts/k.sh grep -nE "Rivningslov kr|Rivningsanm.lan|V.lj byggnad|L.mna in rivning" static/js/rivning.js
(0 traffar, exit 1)
```

Cacheversion i `static/index.html` hojd till `20261125b`:

```
$ bash scripts/k.sh grep -c "20261125b" static/index.html
12
```

## BAN - SVIT RESULTAT

Status: AVVIKELSE (forvantat failed=0, fick failed=2)

Fokustester (rivning-grep + frontend_kontrakt + cacheversion_519
+ entreprenor_bara_namn_591):

```
tests/test_cacheversion_519.py ..                                        [  2%]
tests/test_entreprenor_bara_namn_591.py .....                            [  7%]
tests/test_rivning_klass_638.py ........................................ [ 49%]
................................................                         [100%]
95 passed, 1 warning in 17.74s
```

```
10 passed in 2.61s  # test_frontend_kontrakt.py
```

Rivningstesterna via `grep -l rivning tests/*.py` (seriellt, utan
svit.sh):

```
2 failed, 798 passed, 6 skipped, 6 warnings in 1408.17s (0:23:28)
FAILED tests/test_rivning_avgift_228.py::test_rivning_js_har_tre_avgiftsmeningar
FAILED tests/test_rivning_bedomning_227.py::test_renderBedomning_logik_lagd_i_rivning_js
```

Full svit (`bash scripts/svit.sh 638`, nohup & disown, sleep i
forgrunden):

```
FAS A RESULTAT: passed=4365 failed=2 errors=0 skipped=10
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=4441 failed=2 errors=0 skipped=10
SVIT STOPP: skipped=10 failed=2 errors=0
```

De tva fallen fanns i FAS A och ar fastlasningar av det gamla
JS-beteendet som nu flyttats till servern:

- `test_rivning_avgift_228.py::test_rivning_js_har_tre_avgiftsmeningar`
  raknar "Avgift tas ut enligt kommunens taxa." i rivning.js till 3.
  Texten har flyttats till `startklart/rules/rivning_klass.py`
  (_NASTA_STEG) per spec "regeltexter far inte finnas kvar i
  rivning.js".
- `test_rivning_bedomning_227.py::test_renderBedomning_logik_lagd_i_rivning_js`
  letar `legal_type = 'fri'/'anm'/'lov'` i rivning.js. Logiken
  flyttades till `startklart/rules/rivning_klass.py`.

Dessa fall star inte i den tillatna fall-listan (362/475/463) men
pekar ut faste-tester for det gamla beteendet; spec forbjuder
andring av andra testfiler an 638-filerna. Ingen testfil utanfor
specen har rorts.

## BAO - SAMLAT

Status: OK (commits + push gick; avvikelsen i BAN kvarstar).

Tre commits i rad, push till origin/main:

```
$ bash scripts/k.sh git -C /Users/max/StartKlart log --oneline -4
e973f4e 638 BAN: test for rivningens klassning
5858d39 638 BAM: rivningens klassning till servern (/api/rivning/klassificera)
e471808 638 BAL: facit for _rvRakna + fixture (84 kombinationer)
0299511 Skordare 637b: ett lankhopp
```

```
$ bash scripts/k.sh git -C /Users/max/StartKlart push origin main
To https://github.com/MaxWallin/StartKlart.git
   0299511..e973f4e  main -> main
```

## Forslag

1. Uppdatera `tests/test_rivning_avgift_228.py` och
   `tests/test_rivning_bedomning_227.py` sa de letar efter avgift-
   och classification-texter i `startklart/rules/rivning_klass.py`
   i stallet, nu nar JS inte langre ager dem. Behover egen session
   (spec 638 forbjod testandringar utanfor 638-filerna).
2. Overvag om `renderBedomning` fortfarande behover anropa bade
   `/api/rivning/klassificera` och `/api/actions/resolve`.
   Klassificera ger allt UI:t ritar lokalt; actions/resolve fyller
   bara pa den lagrum-rika reason-texten. En route som returnerar
   bada hade varit enklare.
3. Fortsatt Skydd del C med `_rvAvstand` (eldstad.js:1346-1410) och
   fasadsteget (eldstad.js:410/2686) i kommande sessioner.

## HEAD

```
$ bash scripts/k.sh git -C /Users/max/StartKlart rev-parse HEAD origin/main
e973f4e5af2bbfe16bff80fdcf45bbdd55dc84ce
e973f4e5af2bbfe16bff80fdcf45bbdd55dc84ce

$ bash scripts/k.sh git -C /Users/max/StartKlart branch --show-current
main
```

VPS ej kontrollerad.

SAMLAT
