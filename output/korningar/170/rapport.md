# AVSLUTSRAPPORT session 170 — Takformsbilderna i mobilen ryms i sin ruta

## DG — baslinje och mätning före (BASLINJE)

Spec-storlek:
```
    3600 /Users/max/StartKlart/output/spec/170_takbilder_mobil.md
```

Hela sviten mot standardserver (BASLINJE):
```
2211 passed, 1 skipped, 54 warnings in 847.34s (0:14:07)
```

Mätning i KUNDFLODE=1 (`scripts/e2e_170.py --fore`):
```
vp375 sadeltak bild_b=100.0 kort_b=70.2 inner=54.2 overflow=ja
vp375 pulpettak bild_b=100.0 kort_b=70.2 inner=54.2 overflow=ja
vp375 valmat bild_b=100.0 kort_b=70.2 inner=54.2 overflow=ja
vp375 platt bild_b=100.0 kort_b=70.2 inner=54.2 overflow=ja
vp375 takform_kolumner=4
vp375 steg2 enbostadshus bild_b=24.0 kort_b=97.7 inner=85.7 overflow=nej
vp375 steg2 fritidshus bild_b=24.0 kort_b=97.7 inner=85.7 overflow=nej
vp375 steg2 flerbostadshus bild_b=24.0 kort_b=97.7 inner=86.7 overflow=nej
vp375 steg2_kolumner=3
vp390 sadeltak bild_b=100.0 kort_b=74.0 inner=58.0 overflow=ja
vp390 pulpettak bild_b=100.0 kort_b=74.0 inner=58.0 overflow=ja
vp390 valmat bild_b=100.0 kort_b=74.0 inner=58.0 overflow=ja
vp390 platt bild_b=100.0 kort_b=74.0 inner=58.0 overflow=ja
vp390 takform_kolumner=4
vp390 steg2 enbostadshus bild_b=24.0 kort_b=102.7 inner=90.7 overflow=nej
vp390 steg2 fritidshus bild_b=24.0 kort_b=102.7 inner=90.7 overflow=nej
vp390 steg2 flerbostadshus bild_b=24.0 kort_b=102.7 inner=91.7 overflow=nej
vp390 steg2_kolumner=3
vp1280 sadeltak bild_b=100.0 kort_b=98.1 inner=82.1 overflow=ja
vp1280 pulpettak bild_b=100.0 kort_b=98.1 inner=82.1 overflow=ja
vp1280 valmat bild_b=100.0 kort_b=98.1 inner=82.1 overflow=ja
vp1280 platt bild_b=100.0 kort_b=98.1 inner=82.1 overflow=ja
vp1280 takform_kolumner=4
vp1280 steg2 enbostadshus bild_b=28.0 kort_b=191.3 inner=175.3 overflow=nej
vp1280 steg2 fritidshus bild_b=28.0 kort_b=191.3 inner=175.3 overflow=nej
vp1280 steg2 flerbostadshus bild_b=28.0 kort_b=191.3 inner=175.3 overflow=nej
vp1280 steg2_kolumner=3
```

Steg 2:s `.bygg-grid` svämmar inte över i någon viewport — rörs inte enligt specen. Takformsgriden svämmar över i alla tre viewports (375, 390, 1280). Spec-orsak bekräftad: `.fasad-col-left .takform-card img { width: 100px; height: 60px; }` är mer specifik än mobil-regeln `@media (max-width: 520px) { .takform-grid { grid-template-columns: repeat(2, 1fr); } }`, så gridden stannar på 4 kolumner i mobilen.

Status: OK

## DH — rättning (max-width)

Diff `static/css/main.css`:
```
 static/css/main.css | 8 ++++++--
 1 file changed, 6 insertions(+), 2 deletions(-)
```

Nya CSS-regler (visning via Read, rader 289 och 365-370):
```
.takform-card img { width: 100%; max-width: 72px; height: auto; aspect-ratio: 72 / 48; object-fit: contain; display: block; }
@media (max-width: 520px) {
  .takform-grid { grid-template-columns: repeat(2, 1fr); }
}
...
.fasad-col-left .takform-card img { width: 100%; max-width: 100px; height: auto; aspect-ratio: 100 / 60; object-fit: contain; display: block; }
@media (max-width: 520px) {
  .fasad-col-left .takform-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .fasad-col-left .takform-card { min-height: 92px; }
}
```

- `max-width: 100px` begränsar bildbredden i fasadsteget; bilden fyller aldrig mer än kortets innehållsyta (`width: 100%`) och aldrig mer än 100 px.
- `aspect-ratio: 100/60` behåller samma proportion som dagens 100×60.
- Mobil-regeln i fasadsteget har samma specificitet som 4-kolumnsregeln (`.fasad-col-left .takform-grid`), så den vinner på `max-width: 520px`.
- Steg 2:s `.bygg-grid` orörd. `kundguide_layout.py`, `eldstad.js` och montörsflödet orörda.

Status: OK

## DI — bevis (efter_375)

`scripts/e2e_170.py` efter rättningen (`output/e2e_170/efter.txt`):
```
vp375 sadeltak bild_b=100.0 kort_b=148.5 inner=132.5 overflow=nej
vp375 pulpettak bild_b=100.0 kort_b=148.5 inner=132.5 overflow=nej
vp375 valmat bild_b=100.0 kort_b=148.5 inner=132.5 overflow=nej
vp375 platt bild_b=100.0 kort_b=148.5 inner=132.5 overflow=nej
vp375 takform_kolumner=2
vp390 sadeltak bild_b=100.0 kort_b=156.0 inner=140.0 overflow=nej
vp390 pulpettak bild_b=100.0 kort_b=156.0 inner=140.0 overflow=nej
vp390 valmat bild_b=100.0 kort_b=156.0 inner=140.0 overflow=nej
vp390 platt bild_b=100.0 kort_b=156.0 inner=140.0 overflow=nej
vp390 takform_kolumner=2
vp1280 sadeltak bild_b=82.1 kort_b=98.1 inner=82.1 overflow=nej
vp1280 pulpettak bild_b=82.1 kort_b=98.1 inner=82.1 overflow=nej
vp1280 valmat bild_b=82.1 kort_b=98.1 inner=82.1 overflow=nej
vp1280 platt bild_b=82.1 kort_b=98.1 inner=82.1 overflow=nej
vp1280 takform_kolumner=4
```

Alla `overflow=nej` i alla tre viewports. Mobil (375 och 390): 2 kolumner. Desktop (1280): 4 kolumner (oförändrat). På mobil är bilden begränsad av `max-width: 100px`; på 1280 är bilden begränsad av kortets inner (82 px, `width: 100%`), så den sticker inte längre ut över kanten som i baslinjen.

`output/e2e_170/efter_375.png` öppnad med Read: 2 kolumner (Sadeltak-kortet med blå ram, Pulpettak-kortet bredvid), hela takfigurerna syns inom respektive kort, texten `Sadeltak`/`Pulpettak` syns under respektive bild.

`output/e2e_170/efter_1280.png` öppnad med Read: 4 kolumner (Sadeltak med blå ram, Pulpettak, Valmat tak, Platt tak alla på en rad), takfigurerna syns helt inom varje kort, text `Sadeltak`/`Pulpettak`/`Valmat tak`/`Platt tak` syns under respektive bild, förhandsvisningen i höger kolumn ritas som vanligt.

Skärmbilder: `output/e2e_170/efter_375.png`, `output/e2e_170/efter_390.png`, `output/e2e_170/efter_1280.png`.

Status: OK

## DJ — svit och avslut (granska)

Nya testfilen `tests/test_takform_mobil.py` (4 tester):
```
tests/test_takform_mobil.py::test_mobil_tva_kolumner_och_bilden_ryms[375-812] PASSED [ 25%]
tests/test_takform_mobil.py::test_mobil_tva_kolumner_och_bilden_ryms[390-844] PASSED [ 50%]
tests/test_takform_mobil.py::test_desktop_fyra_kolumner_bild_syns PASSED [ 75%]
tests/test_takform_mobil.py::test_css_har_mobil_regel PASSED             [100%]

============================== 4 passed in 40.56s ==============================
```

Hela sviten mot standardserver efter rättningen:
```
2215 passed, 1 skipped, 54 warnings in 885.87s (0:14:45)
```

2211 → 2215 passed = +4 från `tests/test_takform_mobil.py`. Inga nya fel, inget befintligt test ändrat.

Commits + push:
```
be9dbb7 docs: uppdatera CLAUDE.md och STATUS.md
6a4f9b2 feat(session170): takformsbilderna ryms i rutan pa mobil
```

STATUS.md: session 170 överst, session 166 → arkiv. docs-storlek 16 180 bytes (gränsen 20 000). CLAUDE.md orörd (29 992 bytes). `python3 scripts/spegla_docs.py` → Speglat 29 filer. `bash scripts/server.sh stop`, status `stoppad`. `python3 scripts/granska.py --session 170 --bas 3859c84` → SKREV `output/granskning/170.md`.

Fallna kommandon enligt granskning:
- 2026-10-17T07:44:55Z exit=1 — `ls scripts/e2e_167.py scripts/e2e_166.py scripts/e2e_168.py` (168 saknas, kontrollerade om det fanns)
- 2026-10-17T07:45:11Z exit=2 — `grep -n ... static/eldstad.html static/css/main.css static/js/eldstad.js` (static/eldstad.html finns inte, fil finns bara direkt i static/)
- 2026-10-17T07:48:50Z exit=1 — `grep -n fasad-steg-aktiv static/js/eldstad.js static/index.html` (strängen finns inte i de två filerna; den finns i wizard.js)
- 2026-10-17T07:53:48Z exit=1 — `ls tests/test_takform* tests/test_fasad*` (test_takform* fanns inte innan den skapades)
- 2026-10-17T07:53:51Z exit=2 — `grep -ln sync_playwright tests/` (fel syntax, grep behöver -r för katalog)
- 2026-10-17T08:13:26Z exit=1 — `lsof -i :8000` (inga processer på porten → exit 1 = inget hittat, inte riktigt fel)

Alla fallna är läsningsförsök utan sidoeffekter.

Status: OK

## HEAD lokalt, origin/main och VPS

HEAD lokalt:
```
be9dbb769b91c94e9c7643f49bc278fc35a9ec53  be9dbb7 docs: uppdatera CLAUDE.md och STATUS.md
```

origin/main:
```
be9dbb769b91c94e9c7643f49bc278fc35a9ec53
```

VPS: ej förändrad (ingen deploy denna session). Produktion kör fortsatt commit `23cd6bb` sedan 2026-10-17 (session 169).

Server lokalt:
```
stoppad
```

## Förslag

1. **Fler viewports i e2e_170**: komplettera med 320 px (iPhone SE) och 414 px (iPhone Max) för att täcka bredare mobilutbud. Nytta: fånga fler layoutproblem; risk: liten.
2. **Visuell regressionstest för kortgrid**: lägg en snapshot-check (hashad PNG) av fasadsteget i 375/1280 i `tests/`. Nytta: fånga oavsiktliga CSS-regressioner på kortgridden; risk: snapshot-tester kräver förnyelse vid medvetna layoutändringar.
3. **Audit av andra kortgrider i mobilt läge**: `.bygg-grid` och `.ruta-grid` har egna media-queries vid 420 px — kontrollera om 375 px faller mellan stolarna för någon komponent. Nytta: hitta fler mobil-layoutproblem; risk: liten.
