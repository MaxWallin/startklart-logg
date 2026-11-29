AVSLUTSRAPPORT — Session 403

## KS — baslinje och kartlaggning

Status: OK

Baslinje:
```
$ bash scripts/k.sh git switch main
Already on 'main'
Your branch is up to date with 'origin/main'.
$ bash scripts/k.sh git pull --ff-only
Already up to date.
$ bash scripts/k.sh git rev-parse HEAD
aa58f3ebf9f9b645f626feebc0fbd1a4f9ca6314
$ bash scripts/k.sh git rev-parse origin/main
aa58f3ebf9f9b645f626feebc0fbd1a4f9ca6314
$ bash scripts/k.sh --ny python3 scripts/baslinje.py
BASLINJE anvander HEAD aa58f3ebf9f9b645f626feebc0fbd1a4f9ca6314
BASLINJE OK
```

Rokkanal-raden i static/index.html nu (fore andring):
```
677:        <label class='check-row check-row-soon'>
678:          <input type='radio' name='rokkanal' value='invandig' disabled>
679:          <div>
680:            <div class='check-row-text'>Ny invandig rokkanal</div>
681:            <div class='check-row-sub'>Rokkanalen dras inuti byggnaden genom tak</div>
682:            <span class='cat-soon'>Kommer snart</span>
683:          </div>
684:        </label>
```

git show e7bb0c3:static/index.html fore 396 (rad 677-680):
```
        <label class='check-row'>
          <input type='radio' name='rokkanal' value='invandig' onchange='eldUpdateRokkanal()'>
          <div><div class='check-row-text'>Ny invandig rokkanal</div><div class='check-row-sub'>Rokkanalen dras inuti byggnaden genom tak</div></div>
        </label>
```

git diff e7bb0c3 HEAD -- static/index.html for rokkanal-blocket:
```
-        <label class='check-row'>
-          <input type='radio' name='rokkanal' value='invandig' onchange='eldUpdateRokkanal()'>
-          <div><div class='check-row-text'>Ny invandig rokkanal</div><div class='check-row-sub'>Rokkanalen dras inuti byggnaden genom tak</div></div>
+        <label class='check-row check-row-soon'>
+          <input type='radio' name='rokkanal' value='invandig' disabled>
+          <div>
+            <div class='check-row-text'>Ny invandig rokkanal</div>
+            <div class='check-row-sub'>Rokkanalen dras inuti byggnaden genom tak</div>
+            <span class='cat-soon'>Kommer snart</span>
+          </div>
         </label>
```

Grep-traffar som laser att invandig ar disabled/Kommer snart:
```
tests/test_fyra_andringar_396.py:4: docstring "(b) Rokkanal invandig ar disabled, raden har 'Kommer snart', befintlig checked."
tests/test_fyra_andringar_396.py:78-103: test_rokkanal_invandig_ar_disabled_med_kommer_snart (assert data['disabled'], 'check-row-soon' in rowClass, 'Kommer snart' in badge)
tests/test_frontend_klick.py:95: kommentar "# Valj befintlig rokkanal (invandig ar nu Kommer snart och disabled)"
```

Alla traffar ligger i filer pa raden 'Tillatna testandringar'. Ingen STOPP.

Ovriga rokkanal-traffar i tests/ (laser inte invandig-last):
```
tests/test_steg1_353.py:94  test_utanpaliggande_disabled_med_kommer_snart (gallere utanpaliggande, inte invandig)
tests/test_startsida_195.py:68  projekttyper (cat-grid, inte rokkanal)
tests/test_takform_mobil.py:59  r.checked = true via JS
tests/test_fasad_steg2.py:113  r.checked = true via JS
tests/test_ad_fasad_136.py:137,186  r.checked = true via JS
tests/test_fasadritning_vy138.py:174  r.checked = true via JS
```

Nyckelord: BASLINJE.

## KT — aterstallning och tester

Status: OK

Edit static/index.html rad 677-684 ersatte check-row-soon + disabled + badge med originalraden fran e7bb0c3.

git diff e7bb0c3 (arbetstrad) begransat till rokkanal-blocket:
```
(tomt — identiskt med e7bb0c3 for invandig-raden; rumsfalt-andringarna fran 396 kvarstar)
```

tests/test_fyra_andringar_396.py: test_rokkanal_invandig_ar_disabled_med_kommer_snart ersatt av test_rokkanal_invandig_valbar_utanp_kommer_snart.
Gammal forvantan:
```
assert data['disabled'], data
assert 'check-row-soon' in data['rowClass'], data
assert 'Kommer snart' in data['badge'], data
assert data['befChecked'], data
```
Ny forvantan:
```
assert not data['invDisabled'], data
assert 'check-row-soon' not in data['invRowClass'], data
assert data['invBadge'] == '', data
assert data['befChecked'], data
assert data['utanDisabled'], data
assert 'Kommer snart' in data['utanBadge'], data
```
Nytt test test_rokkanal_invandig_klick_ger_checked_och_update:
```
p.evaluate('() => { startEldstad(); eldWizStep(2); }')
p.check('input[name="rokkanal"][value="invandig"]')
assert data['checked'], data
assert data['typeofUpdate'] == 'function', data
```

tests/test_frontend_klick.py:95 kommentar uppdaterad: "# Valj befintlig rokkanal (invandig ar valbar; utanpaliggande ar Kommer snart)".

Server:
```
$ bash scripts/k.sh bash scripts/server.sh start
SERVER OK
```

Testkorningar (lokal server uppe):
```
$ bash scripts/k.sh python3 -m pytest tests/test_fyra_andringar_396.py -q
9 passed in 114.33s (0:01:54)

$ bash scripts/k.sh python3 -m pytest tests/test_frontend_klick.py tests/test_frontend_eldstad_behavior.py tests/test_stegmatare_rokkanal.py tests/test_fasad_steg2.py tests/test_frontend_kontrakt.py -q
54 passed in 150.52s (0:02:30)

$ bash scripts/k.sh python3 -m pytest tests/test_startsida_198.py -q
2 passed in 25.49s
```
0 failed, 0 skipped utover tidigare kanda.

Riktig generering via routen (lokal server, 0160 LAHALL 12:9, Contura 510 Style, rokkanal_typ=invandig):
```
$ bash scripts/k.sh python3 output/e2e_403/gen_invandig.py
HTTP 200
run_id=eldstad_taby_lahall_12_9_a9a5ceb3
zip=eldstad_taby_lahall_12_9_a9a5ceb3/taby_lahall_12_9_eldstad.zip
zip-download HTTP 404

$ bash scripts/k.sh unzip -l ./startklart/output/eldstad_taby_lahall_12_9_a9a5ceb3/taby_lahall_12_9_eldstad.zip
Archive:  ./startklart/output/eldstad_taby_lahall_12_9_a9a5ceb3/taby_lahall_12_9_eldstad.zip
  Length      Date    Time    Name
---------  ---------- -----   ----
    50344  11-05-2026 08:46   kundguide.pdf
    22372  11-05-2026 08:46   1_Situationsplan.pdf
    18625  11-05-2026 08:46   2_Planritning.pdf
   537194  11-05-2026 08:46   3_Prestandadeklaration_eldstad.pdf
     2780  11-05-2026 08:46   4_Kontrollplan.pdf
---------                     -------
   631315                     5 files
```
Zip-medlemmarna identiska med befintlig innehallslista (kundguide + 4 numrerade handlingar). HTTP 404 pa zip-download beror pa att OUTPUT_DIR inte serveras som statisk mapp i lokal server; zippen finns pa disk.

Nyckelord: invandig.

## KU — bild och avslut

Status: OK

Server med KUNDFLODE=1:
```
$ bash scripts/k.sh bash scripts/server.sh stop
$ bash scripts/k.sh bash scripts/server.sh start KUNDFLODE=1
SERVER OK
```

Bild:
```
$ bash scripts/k.sh python3 output/e2e_403/skarmdump.py
OK output/e2e_403/steg2_rokkanal_iphone.png
```

Bilden (iPhone 390x844, dsf=2) oppnad med Read, innehall uppifran och ned:
- Toppbar: StartKlart-logga (bla prick + StartKlart-text).
- Slutet av eldstad-sektionen: rubrik "HUR FORBRANNINGSLUFT TILLFORS *", dropdown "Valj alternativ", hjalptext "Vid mekanisk franluftsventilation eller koksflakt kravs normalt tilluft sa att undertryck inte hindrar drag."
- RÖKKANAL-sektion (expanderad, bla streck fore):
  * "Befintlig skorsten — Eldstaden ansluts till en redan befintlig rokkanal" (radio ej vald, grabakgrund).
  * "Ny invandig rokkanal — Rokkanalen dras inuti byggnaden genom tak" (radio ifylld + bla ram runt hela raden = vald).
  * "Ny utanpaliggande skorsten — Skorstenen monteras pa fasaden — kan krava bygglov inom detaljplan" (nedtonad, radio-cirkel tom, "KOMMER SNART"-badge).
- VARUMARKE (SKORSTEN) dropdown "— Valj varumarke —".
- MODELL (SKORSTEN) tom dropdown + lank "Min modell finns inte i registret →".

Allt enligt forvantat. Invandig valbar och vald. Utanpaliggande kvar som Kommer snart. Inget ser fel ut.

Commit och push:
```
$ bash scripts/k.sh git add STATUS.md docs/status_arkiv.md static/index.html tests/test_frontend_klick.py tests/test_fyra_andringar_396.py
$ bash scripts/k.sh git commit -m "docs: uppdatera CLAUDE.md och STATUS.md"
[main 26993fd] docs: uppdatera CLAUDE.md och STATUS.md
 5 files changed, 74 insertions(+), 38 deletions(-)
$ bash scripts/k.sh git push origin main
   aa58f3e..26993fd  main -> main
```

STATUS.md i samma commit; `Senast uppdaterad: 2026-11-05 (session 403)`; session 403 overst; sessionerna 400 och 399 flyttade till `docs/status_arkiv.md` overst.
```
$ bash scripts/k.sh wc -c STATUS.md
   18033 STATUS.md
$ bash scripts/k.sh python3 -m pytest tests/test_docs_storlek.py -q
5 passed in 0.11s
```

Spegla docs + server:
```
$ bash scripts/k.sh python3 scripts/spegla_docs.py
Speglat 36 filer till /Users/max/StartKlart/output/docs
$ bash scripts/k.sh bash scripts/server.sh stop
$ bash scripts/k.sh bash scripts/server.sh status
stoppad
$ bash scripts/k.sh lsof -i :8000
port 8000 ledig
```

Granska:
```
$ bash scripts/k.sh python3 scripts/granska.py --session 403 --bas aa58f3ebf9f9b645f626feebc0fbd1a4f9ca6314
SKREV /Users/max/StartKlart/output/granskning/403.md
```

Fallna kommandon fran output/granskning/403.md:
- 2026-11-05T07:47:16Z exit=1 python3 output/e2e_403/skarmdump.py (networkidle Playwright timeout, loste genom byte till domcontentloaded)
- 2026-11-05T07:48:13Z exit=1 python3 output/e2e_403/skarmdump.py (load Playwright timeout, samma rotorsak)
- 2026-11-05T07:54:04Z exit=1 lsof -i :8000 (exit 1 = inga traffar = port ledig; forvantat efter server stop)

VPS: ej kontrollerad.

Nyckelord: granska.

## Forslag

1. `scripts/k.sh` taggar `lsof -i :<port>`-utdata som "ingen match" i stallet for "fallet"; exit 1 fran lsof = tom lista, inte fel — det skulle undvika falskt STOPP-brus i granska.
2. Playwright-standardkonfig i egna skript: anvand `wait_until='domcontentloaded'` + explicit `wait_for_selector` i stallet for `networkidle`; `networkidle` timeout:ar stabilt mot vara `/health`-polls. Nytt helper-moduls under `scripts/pw/` skulle minska fallna korningar.
3. Lagg zip-download via `/download/<run_id>`-route i utvecklarlage (lokal server), eller servera OUTPUT_DIR som statisk mount. I dag ger lokala e2e-skript ett HTTP 404 fore manuell `unzip` — forsvarar granskning av innehall.

HEAD lokalt: 26993fd46c25f7ef43b1e01569fdfa94073fb792
origin/main: 26993fd46c25f7ef43b1e01569fdfa94073fb792
VPS: ej kontrollerad.
