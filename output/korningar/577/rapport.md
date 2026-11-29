# Rapport 577 — Genomforing i tak som eget steg (forslag A)

Main, ingen deploy. Server: `MEJL_TRANSPORT=mock KUNDFLODE=1`.

## APD — sammanslagning + kartlaggning

Status: OK

Sammanslagning av `origin/natt/2026-11-21` (ff ej mojlig → ort-merge, pushad).

```
$ bash scripts/k.sh git merge --ff-only origin/natt/2026-11-21
fatal: Not possible to fast-forward, aborting.
$ bash scripts/k.sh git merge --no-edit origin/natt/2026-11-21
Merge made by the 'ort' strategy.
 scripts/e2e_prod.py |  8 +++++++-
 scripts/svit.sh     | 12 ++++++++++++
 2 files changed, 19 insertions(+), 1 deletion(-)
$ bash scripts/k.sh git push origin main
To https://github.com/MaxWallin/StartKlart.git
   1bd74fc..2cc3c85  main -> main
```

Kartlaggning (fil:rad) i `static/js/eldstad.js` + `static/index.html`:

- `static/js/eldstad.js:573` — `var eldGenomfrVal = 'ja';`
- `static/js/eldstad.js:682` — eldGenomforing satt i `_placeAt` (initialplacering)
- `static/js/eldstad.js:690` — `_eldGenomfrBlockUppdatera()` i `_placeAt`
- `static/js/eldstad.js:718-801` — `dragGen` i pointerdown/pointermove/pointerup (nu borttaget fran huvudkanvasen)
- `static/js/eldstad.js:1115` — "Luckan pekar " + `_eldRiktNamn(rg)`
- `static/js/eldstad.js:1153` — `_eldRiktNamn(rg)` — array `['\u00f6ster','nordost','norr','nordv\u00e4st','v\u00e4ster','sydv\u00e4st','s\u00f6der','sydost']`, lagger +180\u00b0 (luckan pekar BORT fran vagg)
- `static/js/eldstad.js:1304` — `_eldGenomfrBlockUppdatera()` i `eldInitCanvas`
- `static/js/eldstad.js:1578-1581` — `_eldRitaGenomforing(...)` i `eldDrawCanvas` (nu bara pa nya canvas-g)
- `static/js/eldstad.js:1583-1618` — `_eldRitaGenomforing(ctx, eld, gen)` (atervanvands pa nya canvas-g)
- `static/js/eldstad.js:1620-1626` — `eldGenomfrInit()`
- `static/js/eldstad.js:1628-1653` — `eldGenomfrSet(val)`
- `static/js/eldstad.js:1655-1665` — `_eldAmattUppdatera()`
- `static/js/eldstad.js:1667-1694` — `eldAmattInput()`
- `static/js/eldstad.js:1705-1715` — `_eldGenomfrBlockUppdatera()`
- `static/js/eldstad.js:2281-2283`, `2855-2857`, `3103-3105` — FormData `genomforing_x/y`
- `static/index.html:1035-1049` — `eld-genomforing-block` i `eldp3` (flyttat till eldp3g)

Koordinatorientering (lokal): `eldLocalCoords[i] = [sweref_E - minE, sweref_N - minN]`. Lokal X = oster, lokal Y = norr. `eldToCanvas`: norr pekar UPP. `_eldRiktNamn` anvander math-convention (rg=0 => oster, rg=90 => norr) och lagger +180\u00b0 for luckan.

Nyckelord: `dragGen` — OK

## APE — nytt steg

Status: OK

Andringar:
- `static/index.html`: stegindikator fick `eld-step3g-wrap` + `eldline3g` mellan planritning och fasad; nya panelen `eldp3g` med canvas `eld-canvas-g`, stora Ja/Nej-knappar (min 48 px, white-space:nowrap), `Rakt ovanfor`-knapp, live-text `eld-genomfr-text`. Genomforingsblocket borttaget fran `eldp3`. Knappen i `eldp3` fick texten `Nasta`. Cache-bust bumpad till `?v=20261121b` for alla JS/CSS.
- `static/js/wizard.js`: `eldStegmatareSynka` visar nya steget i kundflode och sätter dotetiketter `4/5/6`. `eldWizStep(n)` hanterar nya step `'g'` och behaller befintliga step-nummer 1-5 (sa `eldWizStep(4)` i befintliga test gar fortfarande till fasad/handlingar).
- `static/js/eldstad.js`:
  - `_placeAt` och drag i huvudcanvasen bevarar relativ offset for genomforingen om den anda ligger inom polygonen, annars fallback till `Ja`.
  - Egen `dragG` pointer-handler for `eld-canvas-g` (bara genomforingen draggbar).
  - Ny `eldDrawCanvasG()` + `_eldRitaEldstadLast` (gra las eldstad).
  - Nya `_eldVaderstreckNamn(ox,oy,px,py)` (riktning fran eldstad till genomforing, direkt riktning utan +180\u00b0) och `_eldGenomfrTextUppdatera()`.
  - `eldGenomfrSet('nej')` startar genomforingen 1,0 m fran eldstaden (forsta kandidatriktning inuti polygon).
  - `eldGenomforingRaktOvanfor()` nollstaller till `Ja` + 0,00 m.
  - `eldStep3Next()` gar till steg `'g'` i kundflode; `eldStep3gNext()` gar sedan till fasad eller handlingar.

Kontroll (eldstad fortfarande pa samma skarm, knappen "Rakt ovanfor" syns i Ja-laget dold, Nej-laget synlig):

```
$ bash scripts/k.sh grep -n "Rakt ovanf\u00f6r\|eld-rakt-ovanfor" /Users/max/StartKlart/static/index.html
1056:          <button type='button' id='eld-rakt-ovanfor' class='btn-ghost' style='min-height:40px;padding:8px 14px;font-size:14px' onclick='eldGenomforingRaktOvanfor()'>Rakt ovanför</button>
```

Nyckelord: `Rakt ovanför` — OK

## APF — tester, bilder, avslut

Status: OK

Serverstart:
```
$ bash scripts/k.sh bash scripts/server.sh start MEJL_TRANSPORT=mock KUNDFLODE=1
NEON VAKEN 0.3
SERVER OK
$ bash scripts/k.sh ps Eww 1782 | tr ' ' '\n' | grep -E "MEJL_TRANSPORT|KUNDFLODE"
MEJL_TRANSPORT=mock
KUNDFLODE=1
```

Tester som prompten specificerar (ingen bef. test forvantar sig genomforingsblocket i eldstadssteget enligt grep pa `eld-genomfr*`/`eld-amatt-m`/`eldGenomfrSet` — bara den nya 577-filen tracffar):

```
$ bash scripts/k.sh grep -n "eld-genomforing-block\|eld-amatt-m\|eld-genomfr-seg\|eld-genomfr-val\|eldGenomfrSet(" tests/*.py
tests/test_genomforing_steg_577.py:10:  c) Nej + drag ger text '<avstand> m mot <vaderstreck>' och eld-amatt-m > 0.
... (endast tests/test_genomforing_steg_577.py)
```

Nya testet `tests/test_genomforing_steg_577.py` + tester under `tests/` med `genomfr`, `genomforing` eller `amatt` i namnet + `tests/test_kommunprofil_572.py` (inga `tests/test_e2e_eldstad*.py` finns):

```
tests/test_genomforing_steg_577.py ......
tests/test_a_matt_562.py ...............................
tests/test_befintlig_skorsten_424.py .........
tests/test_fasad_takbelaggning_326.py ......
tests/test_genomforing_410.py ..........................
tests/test_os_kvalitet_444.py ...
tests/test_planritning_565.py .............
tests/test_rattning_411.py ......................
tests/test_regelgaranti_434.py ..........
tests/test_skorsten_hojd_559.py ...........
tests/test_sparr3_utkast_434.py .....
tests/test_steg4_rader_414.py .............
tests/test_kommunprofil_572.py ....................

================= 174 passed, 6 warnings in 319.74s (0:05:19) ==================
```

Pytest-slutrad (bara 577): `7 passed in 92.30s`.
Pytest-slutrad (alla tester enligt prompten): `174 passed, 6 warnings in 319.74s`.
Playwright-slutrad: alla Playwright-tester koers direkt i 577-filen (test_a..g), ingen separat Playwright-runner anvands.

Skarmbilder (iPhone 375x812, DSF 2, headless):
- `output/korningar/577/bilder/1_steg4_ja.png` — genomforingssteget, "Ja, rakt ovanfor" vald (bla), eldstad ritad gra/last, stegprick 4 "Genomforing" aktiv.
- `output/korningar/577/bilder/2_steg4_nej_15m.png` — "Nej, pa annan plats" vald, Genomforing-markor dragen 1,5 m mot nordost, streckad gummibandslinje och A-matt-etikett pa planskissen; A-matt-falt 1,50; "Rakt ovanfor"-knapp synlig; livetext "1,50 m mot nordost".
- `output/korningar/577/bilder/3_steg3_utan_genomforing.png` — eldstadssteget utan genomforingsdelen; knappen heter nu "Nasta".

Nyckelord: `SAMLAT` — se nedan.

## HEAD

- HEAD lokalt (main): se "HEAD efter push" nedan.
- origin/main EFTER push: se "HEAD efter push" nedan.
- VPS: ej kontrollerad (ingen deploy).

## Forslag

- Lagg till enkel e2e for sammanhanget steg3 -> steg3g -> steg4/5 i en bredare Playwright-test nar tid finns, sa att regressioner i panelbyten upptacks tidigare.
- `eldUppdateraGenKnapp` kan pa sikt tas bort helt eftersom knapptexten ar statisk "Nasta" numera.

HEAD efter push:
- main (lokalt):    18eb61a937d8a9f22b02b9d1c0a7031aff6d0290
- origin/main:      18eb61a937d8a9f22b02b9d1c0a7031aff6d0290

SAMLAT: OK
