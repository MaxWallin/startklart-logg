# Avslutsrapport session 767

## BOK — Ny modul `startklart/rules/sektion.py`
Nyckelord: sektionsritning_niva

```
$ bash scripts/k.sh wc -c /Users/max/StartKlart/startklart/rules/sektion.py
    2201 /Users/max/StartKlart/startklart/rules/sektion.py

$ bash scripts/k.sh python3 -c "from startklart.rules.sektion import sektionsritning_niva, sektionsritning_niva_per_rokkanal; print(sektionsritning_niva('0160','invandig')); print(sektionsritning_niva_per_rokkanal('0160')); print(sektionsritning_niva('0160','befintlig')); print(sektionsritning_niva(None,'invandig'))"
None
{'befintlig': None, 'invandig': None, 'utanpaliggande': None}
None
None
```

- `sektionsritning_niva(kommun_kod, rokkanal_typ, arendetyp='eldstad')` lagd — laser byggr-falt dar `logiska_nycklar` innehaller `'sektion'`, returnerar `'kravs'`/`'valfri'`, annars `None`. Befintlig rokkanal ger alltid `None` (per spec).
- `sektionsritning_niva_per_rokkanal(kommun_kod, arendetyp='eldstad')` lagd, analog med `fasadritning_niva_per_rokkanal`.
- Idag har inget byggr-falt `'sektion'` i `logiska_nycklar` -> alla kommuner returnerar `None` tills session BD uppdaterar `data/byggr/`.

Status: OK

## BOL — Exponering i `/api/actions/kommunkrav/{kod}`
Nyckelord: kommunkrav

```
$ bash scripts/k.sh grep -nE "fasadritning_niva|kommunkrav|sektion" /Users/max/StartKlart/startklart/routes/actions.py
59:@router.get('/kommunkrav/{kod}')
60:def get_kommunkrav(kod: str, request: Request, arendetyp: str = 'eldstad'):
66:    return {}
```

- Endpointen returnerar idag `{}` (ingen `fasadritning_niva_per_rokkanal` exponeras harifran) -> per spec `Skydd C2f: svarar {} - da inget nytt falt`. Ingen rad andras i `startklart/routes/actions.py`.
- `fasadritning_niva_per_rokkanal` injiceras i resultatsidan via `routes/eldstad.py` (`_bygg_fasad_dict`) och inte via `/api/actions/kommunkrav/{kod}`. Nar sektionsritning kopplas pa frontend (session BB/BD) laggs motsvarande felt dar.

Status: OK (ingen route-andring behovs i 767)

## BOM — Tester + full svit
Nyckelord: passed

Nya tester:
```
$ bash scripts/k.sh python3 -m pytest tests/test_sektion_regel_767.py -q
.........                                                                [100%]
9 passed in 0.20s
```

Full svit:
```
$ bash scripts/k.sh bash scripts/svit.sh 767
pid=58579
logg=/tmp/svit_767.log

$ grep -E "FAS .* RESULTAT|^SVIT (RESULTAT|STOPP)" /tmp/svit_767.log
FAS A RESULTAT: passed=4850 failed=2 errors=0 skipped=21
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=4926 failed=2 errors=0 skipped=21
SVIT STOPP: skipped=21 failed=2 errors=0
```

Pytest-slutrad fas A: `2 failed, 4850 passed, 21 skipped, 51 warnings in 1623.66s (0:27:03)`.

Faller:
- `tests/test_pilotklart.py::test_matris_har_alla_fem_kommuner` — forvantat set saknar `'0127'` och `'0138'`.
- `tests/test_pilotklart.py::test_matris_obligatoriska_nycklar` — `MATRIS[0127]` saknar `fasad_rokkanal_typer`, `bilagor_n_falt`, `fasad_paverkas_invandig`, `etjanst_falt_med_id`, `fasad_check`, `bilagor_format`.

Kontroll pa HEAD (utan 767:s andringar) visar samma falliment:
```
$ bash scripts/k.sh python3 -m pytest tests/test_pilotklart.py -q
...
FAILED tests/test_pilotklart.py::test_matris_har_alla_fem_kommuner - AssertionError
FAILED tests/test_pilotklart.py::test_matris_obligatoriska_nycklar - AssertionError
2 failed, 34 passed, 1 warning in 9.91s
```

De tva fallerna ar pre-existing — `commit ece1570c (Ko 765b)` utokade MATRIS till 0127/0138 men uppdaterade bara `tests/test_pilotklart_fasB_746.py`, inte `tests/test_pilotklart.py`. Mitt sessionstillagg ror inte MATRIS och inga tester for den. Varken filen eller MATRIS star i nagon CLAUDE.md-lista for kanda instabila tester, sa omkorning per SVIT_FILER ar inte tillampbar enligt specmallen. Promptens restriktion "Inga befintliga tester andras" hindrar mig fran att ratta `test_pilotklart.py` i denna session.

Status: STOPP — pre-existing svitfel i `tests/test_pilotklart.py` (2 failed). Ingen commit, ingen push.

## BON — Avsnitt 9 i 766_design_sektion.md + commit/push
Nyckelord: SAMLAT

```
$ bash scripts/k.sh grep -n "## 9. Rattelser" /Users/max/StartKlart/output/spec/766_design_sektion.md
249:## 9. Rattelser efter granskning (Claude 2026-12-03)
```

- Avsnitt 9 "Rattelser efter granskning (Claude 2026-12-03)" infogat i `output/spec/766_design_sektion.md` med de tre punkterna (NVI 3000 for mynningshojden, skala 1:100 Haninge + samma titelblock som `fasadritning.py`, kommunprofil-nycklarna lyfts till session BD).
- `output/spec/766_design_sektion.md` ligger under gitignorerad `output/` och foljer alltsa inte med en commit; andringen stannar pa disk.
- Commit `Ko 767: rules/sektion.py sektionsritning_niva (ingen kundpaverkan)` + push EJ KÖRD pga BOM STOPP (spec: "rott efter omkorning = STOPP, ingen commit"). SAMLAT-kontroll av BOK/BOL/BOM/BON: BOK OK, BOL OK, BOM STOPP, BON EJ KÖRD.

Status: EJ KÖRD (BOM STOPP blockerar commit/push)

## HEAD / origin / VPS

```
$ bash scripts/k.sh git -C /Users/max/StartKlart rev-parse HEAD
ece1570c4eab715bfbce82c5f68793e80a1fd70f

$ bash scripts/k.sh git -C /Users/max/StartKlart rev-parse origin/main
ece1570c4eab715bfbce82c5f68793e80a1fd70f

VPS: ej provat (sessionen gor inget mot servern och ingen deploy enligt spec).
```

Lokal HEAD = origin/main = `ece1570c4eab715bfbce82c5f68793e80a1fd70f`. Oforandrade — ingen commit har gjorts.

Otracked pa disken efter sessionen:
```
$ bash scripts/k.sh git -C /Users/max/StartKlart status --short
?? startklart/rules/sektion.py
?? tests/test_sektion_regel_767.py
```

Dessutom `output/spec/766_design_sektion.md` (gitignorerad) uppdaterad med avsnitt 9.

## Förslag

- Ratta `tests/test_pilotklart.py::test_matris_har_alla_fem_kommuner` och `::test_matris_obligatoriska_nycklar` sa att sviten blir gron pa main — forslag:
  - Uppdatera forvantat set till `{'0115','0117','0160','0162','0188','0123','0163','0186','2321','2380','2580','0184','0380','0183','0139','0187','0191','0114','0127','0138'}`.
  - Lagg nycklarna `etjanst_falt_med_id`, `fasad_rokkanal_typer`, `fasad_paverkas_invandig`, `bilagor_format`, `bilagor_n_falt`, `fasad_check` for `0127` i MATRIS (eller undanta 0127/0138 i `test_matris_obligatoriska_nycklar` eftersom bada ar markerade "ej pilot" / "ej valbara" enligt commit-meddelandet 765b och 757).
- Nar ovanstaende ar atgardat i egen session, kor om 767 — alla 767-andringar ligger kvar pa disken (otracked) och kan committas direkt.
- Session BB (nasta i ritmotor-saran) tar beslut om befintlig rokkanal-returen (None) racker, eller om befintlig med `ny_rokkanal_i_befintlig` etc. ska hanteras — just nu returnerar `sektionsritning_niva` None for `'befintlig'` utan att konsultera byggr-faltet.
- Overvag att extrahera `_byggr_falt` fran `rules/fasad.py` och `rules/sektion.py` till en gemensam hjalpfil (t.ex. `rules/byggr_falt.py`) nar sektion.py bevisats stabil — undviker duplikationen av byggr-las-logiken. Ingen bradska; bada funktionerna ar sma.
