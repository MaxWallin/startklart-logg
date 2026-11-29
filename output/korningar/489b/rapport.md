# AVSLUTSRAPPORT session 489b — DoP-skrivskript och dry-run

## XH — baslinje
Status: OK.

`output/ko/488/KLAR` finns (`-rw-r--r--  1 max  staff  149 Nov 11 06:48`).
`git switch main` -> `Already on 'main'`; `git pull --ff-only` -> `Already up to date.`
HEAD lokalt = origin/main = `47e5b2d661bef0773b5e14cbba56c13a99d7b320` (40 tecken).

```
$ git -C /Users/max/StartKlart rev-parse HEAD
47e5b2d661bef0773b5e14cbba56c13a99d7b320
$ git -C /Users/max/StartKlart rev-parse origin/main
47e5b2d661bef0773b5e14cbba56c13a99d7b320
```

SELECT (skorsten/Premodul/Schiedel/NVI): 19 rader. Sparat i `output/korningar/489b/fore.json`.
```
ANTAL = 19
  Premodul 130/150/200 (verifierade, en_standard='EN 1856-1:2009')
  Schiedel PERMETER SMOOTH 130/150/160/180/200 (verifierade, en_standard='EN 1856-1', kalla='schiedel_katalog')
  Schiedel PERMETER SMOOTH AIR 120/130/150/160/180/200 (verifierade, en_standard='EN 1856-1', kalla='schiedel_katalog')
  Schiedel eldstader (Fornax, Mimas 150, Proteus, Sargas 1, Sargas 3 (LAS)) - typ=eldstad
  0 NVI-rader, 0 Permeter 25, 0 Isokern
```

R2-monster = `dop/<sha256>.pdf` (284 dop-rader i `dokument`-tabellen i dag).
Grep-stod:
```
startklart/routes/admin.py:289:storage_key = 'dop/%s.pdf' % sha
startklart/routes/admin.py:374:(produkt_id, 'dop', sha, storage_key, filstorlek, kalla_url)
startklart/routes/admin.py:380:storage.put(storage_key, pdf_bytes)
startklart/storage.py:87:def exists(key)  # head_object mot R2 bucket
```
Alla 7 PDF:er fran 485 har matchande sha256 (manifest). Baslinjefil `output/korningar/489b/baslinje.md`.
Nyckelord: BASLINJE skrivet.

## XI — NVI-utlasning och skrivskript
Status: OK.

NVI PDF laetes via pdfplumber (pdftotext saknas lokalt pa denna Mac — avvikelse redovisas i FALLNA KOMMANDON i granskningen).
`nvi_dop_file_119.pdf` (NVI 3000 T450): DoP-nr `DOPSE-T450-CPR-265403`, datum 2022-11-07, EN 1856-1:2009, produktbet. `T450-N1-D-Vm-L50080-G50`, max skorstenslangd 10 m, G50, L50080. Innerdiameter **star inte** i DoP:en (125 mm bara i norskt RISE-doc — far inte anvandas).
`nvi_dop_file_117.pdf` (NVI 3000 T450 Combi): **samma DoP-nr** `DOPSE-T450-CPR-265403`, samma datum, samma produktbet., 10 m — lagras + `specs.flaggor = ['samma_dop_nr_som_nvi3000_t450']`.

```
$ shasum -a 256 nvi_dop_file_119.pdf nvi_dop_file_117.pdf
106d66392c643429812942303a657ddc44d2d9d958f2fd7071a9e60695de43a6  nvi_dop_file_119.pdf
aebf97b99546661e89f8d51e2224396d63acc9ee9711638b78edde3d92aae0d6  nvi_dop_file_117.pdf
```

Nytt skript `scripts/skriv_dop_489.py` (mall `scripts/skriv_rokror_392.py`): bygger andringslistan fran `output/dop/dryrun_487.csv` + 2 NVI-rader + 6 SMOOTH AIR -> utkast.
Atgarder: `ny` (INSERT produkt + dokument, status=`verifierad`, verifierad_av=`Claude session 489 / Max 2026-11-11`), `uppdatera:en_standard` (UPDATE en_standard + 7 specs-nycklar), `oforandrad` (UPDATE 7 specs-nycklar), `utkast` (UPDATE status=`utkast`).
Specs-nycklar: `produktbeteckning` (lista), `g_avstand_mm_kod`, `l_kod`, `material_tolkning`, `max_skorstenslangd_m`, `kalla_produktbeteckning`, `dop_r2_nyckel`.
R2: `dop/<sha256>.pdf` (samma monster som eldstadernas DoP).
`--dry-run` standard; `--apply --bekrafta 23`, en transaktion, rowcount 1 per rad, R2-upload fore Neon-skrivningen.
Aterstallningsskript `output/korningar/489b/aterstall.py` (laser fore.json, bara `--dry-run` implementerat).

Test:
```
$ python3 -m pytest tests/test_skriv_dop_489.py tests/test_docs_storlek.py -v
12 passed in 0.26s
```
7 nya tester i `tests/test_skriv_dop_489.py` (fejkade rader, ingen Neon/R2).
Nyckelord: produktbeteckning skrivet.

## XJ — dry-run, avslut
Status: OK.

```
$ python3 scripts/skriv_dop_489.py --dry-run --out-md output/dop/dryrun_489.md --out-csv output/dop/dryrun_489.csv
...
SUMMA rader = 23
  oforandrad = 3
  uppdatera:en_standard = 5
  ny = 9
  utkast = 6
dry-run klar. anvand --apply --bekrafta 23
```

Forvantat (spec): 3 oforandrade + 5 uppdatera + 7 nya Permeter 25 + 2 nya NVI + 6 utkast = **23 rader**. Faktiskt: **23 rader** (ny=9 = 7 Permeter 25 + 2 NVI). Matchar.
2 utanfor scope (Premodul flex, Schiedel IsokernM58) finns inte i `produkt`-tabellen heller — rors inte.

R2 `exists` mot alla 3 nya PDF-shas:
```
| fil                                                                      | sha256       | R2-nyckel                                                                     | finns redan |
| schiedel_Prestandadeklaration_PERMETER25-316LPDF_332_23_KB.pdf           | 29c0536...   | dop/29c053683f3f41a43baf6968eae0a186750e2ca8ff05c19a999ad9b5e0cfa3f0.pdf     | False       |
| nvi_dop_file_119.pdf                                                     | 106d6639...  | dop/106d66392c643429812942303a657ddc44d2d9d958f2fd7071a9e60695de43a6.pdf    | False       |
| nvi_dop_file_117.pdf                                                     | aebf97b9...  | dop/aebf97b99546661e89f8d51e2224396d63acc9ee9711638b78edde3d92aae0d6.pdf    | False       |
```
Permeter SMOOTH DoP (`3411b2de...`) finns redan i R2 (dokument-raderna for 5 SMOOTH-rader pekar pa den) — ingen ny upload behovs.

`--bekrafta` ska vara **23**.

Aterstall.py dry-run: fore=19 efter=19, 0 nya/0 saknade/0 andrade (inga skrivningar gjorda).

Commit + push:
```
$ git log --oneline -1
cd342c3 489b: dry-run av DoP-skrivning till Neon + PDF:er till R2
$ git push origin main
   47e5b2d..cd342c3  main -> main
```
STATUS.md: `## Session 489b (2026-11-11) — DoP-skrivskript och dry-run` overst. `Senast uppdaterad: 2026-11-11 (session 489b)`. 16174 bytes (< 20000). `test_docs_storlek` passerar.

`scripts/spegla_docs.py`: `Speglat 37 filer till /Users/max/StartKlart/output/docs`.
`scripts/granska.py --session 489b --bas 47e5b2d661bef0773b5e14cbba56c13a99d7b320`: `SKREV /Users/max/StartKlart/output/granskning/489b.md`.

Nyckelord: granska skrivet.

## Forslag

- Innan `--apply` koers i 490: R2-backend-koll (`STORAGE_BACKEND=r2` lokalt eller via produktion). Nu kors `exists` mot R2 direkt lokalt, vilket bekraftar att nycklarna finns/saknas som forvantat. Om 490 ska koras pa Hetzner-servern bor skriptet och fore.json kopieras dit forst.
- Pdftotext saknas pa denna Mac. Byt till pdfplumber ar redan gjort for 489b; ingen lokal paketinstallation behovs. Ingen atgard kravs om spec inte explicit kraver pdftotext.
- NVI 3000 T450 Combi delar DoP-nr med T450 (`DOPSE-T450-CPR-265403`). Flagga `samma_dop_nr_som_nvi3000_t450` lagras. Kan rapporteras till NVI (order@nvi.se) separat.
- Om Max vill ha `dedikerade kolumner` for `produktbeteckning/g_avstand_mm_kod/l_kod/material_tolkning/max_skorstenslangd_m` i tabellen `produkt` i stallet for jsonb-nycklar, kraever det en ny migration — ingen plan for det an.

## HEAD
HEAD lokalt = `cd342c3f25d87941ab7a25b391d32161ef608fe2`
origin/main = `cd342c3f25d87941ab7a25b391d32161ef608fe2`
VPS = ej kontrollerad.
