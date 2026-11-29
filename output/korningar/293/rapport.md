# AVSLUTSRAPPORT Session 293

Rattning efter 292: pa sista sidan listades Materialinventering som 'Klar / Ladda ner' aven nar den inte lag i zip. Fix: `doGenerate` kollar `r.ok` innan Klar + ny `_rvFiltreraListaUrZip(zipFiles, saknade)` i `_rvHamtaZip` tar bort rader vars arcname-token (`Situationsplan`/`Kontrollplan_rivning`/`Rivningsplan`/`Materialinventering`) saknas i `d.files`. Valt: borttagen ur listan (eldstad-stilen; saknade handlingar visas i Observera-rutan `rv-saknade`). Ingen deploy.

## WK — baslinje

```
On branch main
Your branch is up to date with 'origin/main'.
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.
e23dbfdef76c0a531e8c5b0717b428eb43581696
e23dbfdef76c0a531e8c5b0717b428eb43581696
BASLINJE anvander HEAD e23dbfdef76c0a531e8c5b0717b428eb43581696
BASLINJE OK
```

Grep: listan pa sista sidan byggs i `static/js/rivning.js:doGenerate` (rad 265-273 skapar items, `.then(wrap)` sattet status "Klar"/"Misslyckades"); `_rvHamtaZip` (rad 441) hamtar zip-info. `rivning_entries` + `rivning_saknade_handlingar` i `startklart/zip_handlingar.py:32` + `startklart/mejl/upload.py:326` oforandrade. Nyckelord: BASLINJE. Status: OK.

## WL — listan ur samma kalla

Andringar i `static/js/rivning.js`:
- `data-doc`-attribut per rad vid `genList.appendChild(item)`
- fetch-callback: `r.ok` kollas; !ok → "Misslyckades" (rod), ok → "Klar" + "Ladda ner"
- ny `_RV_ARCTOKEN`-map (Situationsplan/Kontrollplan_rivning/Rivningsplan/Materialinventering)
- ny `_rvFiltreraListaUrZip(zipFiles, saknade)` tar bort rader utan arcname-match i zip (window-exponerad)
- `_rvHamtaZip` anropar filter fore `_rvListaGuide` och `_rvVisaSaknade`

Lokal server (PILOTSPARR=0 PILOTKOD_STORE=memory bara for skarmbilderna; produktkod/API oforandrad):

```
dator med_material: 5 rader, zip='5 filer • 60 kB', saknade_dold=True
  rad: 'Guide_rivning.pdf' status='Klar — ligger i zip-filen' laddaner=False
  rad: 'Situationsplan' status='Klar' laddaner=True
  rad: 'Kontrollplan för rivning' status='Klar' laddaner=True
  rad: 'Rivningsplan' status='Klar' laddaner=True
  rad: 'Materialinventering' status='Klar' laddaner=True
dator utan_material: 4 rader, zip='4 filer • 58 kB', saknade_dold=False
  rad: 'Guide_rivning.pdf' status='Klar — ligger i zip-filen' laddaner=False
  rad: 'Situationsplan' status='Klar' laddaner=True
  rad: 'Kontrollplan för rivning' status='Klar' laddaner=True
  rad: 'Rivningsplan' status='Klar' laddaner=True
  saknade: 'Materialinventering saknas i paketet. Kommunen kräver den – gå tillbaka till steget Material i byggnaden.'
iphone med_material: 5 rader, zip='5 filer • 60 kB', saknade_dold=True
  rad: 'Guide_rivning.pdf' status='Klar — ligger i zip-filen' laddaner=False
  rad: 'Situationsplan' status='Klar' laddaner=True
  rad: 'Kontrollplan för rivning' status='Klar' laddaner=True
  rad: 'Rivningsplan' status='Klar' laddaner=True
  rad: 'Materialinventering' status='Klar' laddaner=True
iphone utan_material: 4 rader, zip='4 filer • 58 kB', saknade_dold=False
  rad: 'Guide_rivning.pdf' status='Klar — ligger i zip-filen' laddaner=False
  rad: 'Situationsplan' status='Klar' laddaner=True
  rad: 'Kontrollplan för rivning' status='Klar' laddaner=True
  rad: 'Rivningsplan' status='Klar' laddaner=True
  saknade: 'Materialinventering saknas i paketet. Kommunen kräver den – gå tillbaka till steget Material i byggnaden.'
sistasidan_med_material_dator.png 98214 bytes
sistasidan_med_material_iphone.png 84303 bytes
sistasidan_utan_material_dator.png 101800 bytes
sistasidan_utan_material_iphone.png 87731 bytes
```

Nyckelord: Saknas. Status: OK.

## WM — tester och avslut

Nytt test `tests/test_rivning_lista_293.py` (12 tester: 9 statiska pa JS/zip_handlingar + 3 Playwright mot pilot_server293 port 8793 PILOTSPARR=1):

```
............                                                             [100%]
12 passed in 43.73s
```

Hela sviten mot nystartad lokal server (default-miljo):

```
2751 passed, 5 skipped, 57 warnings in 2283.77s (0:38:03)
```

0 fel. Docs-storlek:

```
.....                                                                    [100%]
5 passed in 0.12s
```

Commit + push:

```
2949194edab5e96242c91dd6d1d65c855b26b402 feat(session293): sista sidans lista byggs ur zip + saknade; filter tar bort Materialinventering nar den saknas
To https://github.com/MaxWallin/StartKlart.git
   e23dbfd..2949194  main -> main
```

Spegla + server stop + port:

```
Speglat 36 filer till /Users/max/StartKlart/output/docs
stoppad
port 8000 fri
```

Granska session 293:

```
SKREV /Users/max/StartKlart/output/granskning/293.md
    1891 /Users/max/StartKlart/output/granskning/293.md
```

Fallna kommandon ur granskningen:
- 2026-10-27T11:34:21Z exit=1 `wc -l static/js/rivning.js static/rivning.html` (filen rivning.html finns inte, wc faller pa saknad fil — oavsiktligt argument innan jag grep:ade rivning.html; harmlos).
- 2026-10-27T11:41:47Z exit=2 `python3 scripts/pilotkod.py` (saknade subkommando; harmlos help-fall innan `lagg-till`).
- 2026-10-27T12:29:44Z exit=1 `lsof -ti:8000` (port fri → exit 1 ar vantat).

VPS: ej kontrollerad (ingen deploy).

Nyckelord: granska. Status: OK.

## HEAD lokalt och origin/main

```
2949194edab5e96242c91dd6d1d65c855b26b402
2949194edab5e96242c91dd6d1d65c855b26b402
```

VPS: ej kontrollerad.

## Forslag

- Overvag en delad knapp "ersatt saknade handlingar" / "hoppa over material" direkt pa sista sidan — i dag maste anvandaren navigera tillbaka via "wizStep". Nytta: snabbare felratting. Risk: fler flodesvagar i wizarden.
- Overvag att `/api/generate/materialinventering` returnerar 400 i stallet for 422 nar `inventering` ar None, sa `r.ok`-vagen loggar tydligt att anvandaren hoppade. Nytta: enklare telemetri. Risk: tester som fangar 422 maste uppdateras.
- Overvag att losta ut arcname-tokens i gemensam modul (zip_handlingar.py), sa JS inte riskerar driva isar fran serverns `_RIVNING_PLAN`. Nytta: en kalla, en lista. Risk: byggsteg som genererar JS fran Python.
