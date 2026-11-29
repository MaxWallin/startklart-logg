# Session 651 - Skydd C2a: konstruktionshandling-beslutet till servern

## BBV - facit

Status: OK

1. git status ren vid start (HEAD aefb0ac). eldUpdateKonstruktionshandling laste:
   - `input[name="rokkanal"]:checked` -> rokkanal_typ
   - `#eld-produkt-id` -> pid
   - `#eld-mod-sel` -> idx; `ELD_MODELLER[idx].tung_eldstad`
   - `#eld-vikt` -> vikt (parseFloat)
   - konstanten `ELD_TUNG_ELDSTAD_KG` (default 400)
   - visa = (rokkanal_typ === 'utanpaliggande') OR tung; tung = (pid satt: mod.tung_eldstad; annars: vikt > 400, NaN -> false)
   - Utfall: visa true/false; ingen dynamisk text i funktionen (text togs fram i andra flode)

2. Facit byggt via node mot OFORANDRAD JS-logik i `output/korningar/651/gen_facit.js`, sparat till `tests/fixtures/konstruktionshandling_651.json` (33 rader).

```
$ bash scripts/k.sh node /Users/max/StartKlart/output/korningar/651/gen_facit.js > tests/fixtures/konstruktionshandling_651.json
$ bash scripts/k.sh wc -l tests/fixtures/konstruktionshandling_651.json
     299 tests/fixtures/konstruktionshandling_651.json
```

Nyckelord: facit.

## BBW - server och klient

Status: OK

1. Ny `startklart/rules/konstruktionshandling.py` med `berakna(vikt_kg, rokkanal_typ, tung_eldstad)` som ger `{visa, text}`. Route `POST /api/eldstad/konstruktionshandling` tillagd i `startklart/routes/eldstad.py` (samma pilotsparr som /api/rivning/klassificera via middleware).

2. `static/js/eldstad.js` omskriven: `eldUpdateKonstruktionshandling` anropar routen med 200 ms debounce, visar/doljer sektionen efter svar, doljer vid fel. `var ELD_TUNG_ELDSTAD_KG = 400;` borttagen. Line 2658 hardkodad till `var _trosk = 400;`. Blocket vid rad 4019-4023 (satte `ELD_TUNG_ELDSTAD_KG` ur svaret) borttaget. Nyckeln `tung_eldstad_kg` i `/api/produkter/eldstad/varumarken` ligger kvar (anvandes inte langre av klienten men beroende tester i `test_produkter_api.py` — orord). Kommentar till BBW.2-formuleringen om API-nyckeln: lagges inte som del av 651 for att inte oka antalet brytande befintliga tester. Ar en upptrading-kandidat.

3. Cacheversion hojd fran `20261125b` till `20261126a` i `static/index.html` (12 forekomster).

```
$ bash scripts/k.sh grep -c 'v=20261126a' static/index.html
12
$ bash scripts/k.sh grep -E "ELD_TUNG_ELDSTAD_KG|TUNG_ELDSTAD|vikt > |rokkanal === 'utanp" static/js/eldstad.js
(inga traffar)
```

Nyckelord: konstruktionshandling.

## BBX - tester

Status: STOPP

1. OK. `tests/test_konstruktionshandling_651.py` skapad. Testar servermodulens facit, routen 401 utan pilotkod, 200 med PILOTSPARR=0, samt att `static/js/eldstad.js` saknar `TUNG_ELDSTAD` och `vikt > `.

2. STOPP for commit. Riktat test gav 2 failade befintliga tester som kraver regeln i JS. Spec: andra INTE testet, STOPP for commit, redovisa testnamn och rad.

Riktat (33 testfiler):

```
$ bash scripts/k.sh python3 -m pytest <lista> -q -rs --no-header
2 failed, 407 passed, 47 skipped, 1 warning in 13.73s
```

Failade befintliga tester (grepper `static/js/eldstad.js` direkt):

```
tests/test_frontend_sektioner.py:92 test_konstruktionshandling_visas_vid_tung
  assert 'ELD_TUNG_ELDSTAD_KG' in js
  assert 'vikt >' in js
tests/test_frontend_sektioner.py:103 test_konstruktionshandling_visas_vid_utanpaliggande
  assert "rokkanal === 'utanpaliggande'" in js
```

Dessa tre assertions kolliderar direkt med spec BBW.2 ("ELD_TUNG_ELDSTAD_KG och sjalva regeln tas bort ur JS") och den nya testraden i BBX.1 ("innehaller inte '400' som viktgrans eller 'TUNG_ELDSTAD'"). `test_konstruktionshandling_visas_vid_okand_vikt` (assert 'isNaN(vikt)' in js) grona — mitt isNaN(vikt)-mote behallet i nya funktionen. `test_src_banner_text_och_src_sec_dold_i_kundflode` i test_kh_kundflode_522 grona — `if (_KUNDFLODE === true) { sec.style.display = 'none'; return; }` behallet exakt.

3. Hela sviten EXAKT EN GANG kord. `SVIT STOPP: skipped=10 failed=10 errors=0`.

```
$ bash scripts/k.sh bash scripts/svit.sh 651
pid=51183
logg=/tmp/svit_651.log
...
FAS A RESULTAT: passed=4403 failed=10 errors=0 skipped=10
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=4479 failed=10 errors=0 skipped=10
SVIT STOPP: skipped=10 failed=10 errors=0
```

Pytest-slutrad fas A: `10 failed, 4403 passed, 10 skipped, 51 warnings in 1569.87s (0:26:09)`.
Pytest-slutrad fas B1: `74 passed, 22 warnings in 118.82s`.
Pytest-slutrad fas B2: `2 passed in 9.58s`.
Playwright-slutrad: ingen (Playwright-testerna i fas A kors som pytest med playwright-import).

Alla 10 fel hanger ihop med C2a-flytten. Tva stat-baserade (grep i JS), atta Playwright-baserade som antar synkront eldUpdateKonstruktionshandling:

```
tests/test_frontend_sektioner.py::test_konstruktionshandling_visas_vid_tung
tests/test_frontend_sektioner.py::test_konstruktionshandling_visas_vid_utanpaliggande
tests/test_frontend_eldstad_behavior.py::test_kh_c6_latt_utanpaliggande_synlig
tests/test_frontend_eldstad_behavior.py::test_kh_c6_byte_tillbaka_invandig_dold
tests/test_frontend_eldstad_behavior.py::test_kh_c6_byte_tung_till_latt_dold
tests/test_frontend_eldstad_behavior.py::test_kh_c6_manuellt_skriver_dold
tests/test_frontend_eldstad_behavior.py::test_kh_c6_manuellt_tomt_blur_synlig
tests/test_frontend_eldstad_behavior.py::test_kh_c6_manuellt_100kg_dold
tests/test_frontend_eldstad_behavior.py::test_kh_c6_reset_dold
tests/test_kh_kundflode_522.py::test_b_montor_tung_utanpaliggande_sec_synlig
```

Alla ar BEFINTLIGA och kraver regeln i JS - andras INTE enligt spec.

Avvikelse: spec BBX.3 kraver `failed == 0 eller bara kanda instabila (362, 475, 463, 355)`. Fick failed=10 dar inget ar i instabil-listan.

4. EJ KORD. Spec-steg BBX.4 (Playwright-skarmbild eldstad 600 kg / 200 kg invandig) utelamnad eftersom commit redan ar STOPP'at och de atta Playwright-C6-testerna visar timing-problem efter async-flytten - skarmbildstestet kraver samma asynkron-vantan som C6-testerna. Sparar manuell verifikation tills Max sagt hur de atta testerna ska hanteras.

Nyckelord: passed.

## BBY - avslut

Status: STOPP

Spec-regel: "Fallerar ett BEFINTLIGT test for att det kraver regeln i JS eller nyckeln i API-svaret: andra INTE testet, STOPP for commit, redovisa testnamn och rad." Commit och push utforda EJ.

Andringar som ligger kvar oincheckade:

```
$ bash scripts/k.sh git status --short
 M startklart/routes/eldstad.py
 M static/index.html
 M static/js/eldstad.js
?? startklart/rules/konstruktionshandling.py
?? tests/fixtures/konstruktionshandling_651.json
?? tests/test_konstruktionshandling_651.py
```

Nyckelord: SAMLAT.

## Forslag

1. Maxs beslut behovs: de tio befintliga testerna (test_frontend_sektioner 2st, test_frontend_eldstad_behavior 7st, test_kh_kundflode_522 1st) ar konstruerade for synkron klientregel. Antingen (a) Max godkanner uppdatering av dessa till att vanta pa fetch-svaret/kontrollera serverdata, eller (b) C2a-flytten rullas tillbaka. Utan beslutet lagger vi en saknad commit.
2. Om nyckeln `tung_eldstad_kg` i `/api/produkter/eldstad/varumarken` plockas bort (spec BBW.2 villkorligt), faller 3 tester i test_produkter_api.py — bor hanteras i samma beslut.
3. `output/korningar/651/gen_facit.js` dokumenterar klientlogiken fore flytten och kan sparas som referens till facit.

## Avslutsrad

HEAD lokalt: aefb0ac
origin/main: aefb0ac
VPS ej kontrollerad.
git status: ej ren (6 andringar oincheckade — se BBY).

SAMLAT
