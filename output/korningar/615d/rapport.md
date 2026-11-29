# 615d — Utskickspaketet Lahall om med ratt namn 'Lahäll 12:9'

## AUX — Generera om

Status: OK

Hjalpskript: `output/korningar/615d/paket_lahall.py` — samma scenario som 615c AUV men `TRAKT = 'LAH\u00c4LL'`. Gamla mappen flyttad:

```
$ ls /Users/max/StartKlart/output/utskick_2026-11-23/
are.txt
lahall
lahall_ascii
ostersund.txt
```

Lokal server startad med `bash scripts/server.sh start MEJL_TRANSPORT=mock` (var stoppad innan). Kordes via `/usr/local/bin/python3` (venv:ens python3.14 saknar pymupdf, system-pythonen har 1.28.2):

```
byggnad: langd=12.40 bredd=8.70  placement=(5.31, 6.84)
ZIP: eldstad_taby_lahall_12_9_289a8105/taby_lahall_12_9_eldstad.zip
ZIP: ['kundguide.pdf', '1_Situationsplan.pdf', '2_Planritning.pdf',
      '3_Fasadritning.pdf', '4_Prestandadeklaration_eldstad.pdf',
      '5_Prestandadeklaration_skorsten.pdf', '6_Kontrollplan.pdf']
OK /Users/max/StartKlart/output/utskick_2026-11-23/lahall
```

Scenariot identiskt med 615c AUV: `placement_lokal=(5.31, 6.84)`, byggnad 12.40 x 8.70 m, Contura i8 + NVI 3000, invandig rokkanal, genomforing = eldstadens lage.

pypdf-verifiering (`output/korningar/615d/verifiera.py`):

```
1_Situationsplan.pdf  Lahäll=OK  utan-ä=OK  (sida=1)
2_Planritning.pdf  Lahäll=OK  utan-ä=OK  (sida=1)
3_Fasadritning.pdf  Lahäll=OK  utan-ä=OK  (sida=2)
  fasad: BFS 2024:7=True  NVI 3000=False
4_Prestandadeklaration_eldstad.pdf  Lahäll=N/A  utan-ä=OK  (sida=1)
5_Prestandadeklaration_skorsten.pdf  Lahäll=N/A  utan-ä=OK  (sida=1)
6_Kontrollplan.pdf  Lahäll=OK  utan-ä=OK  (sida=1)
kundguide.pdf  Lahäll=OK  utan-ä=OK  (sida=2)
TOTALT: OK
```

Prestandadeklarationerna (4 + 5) ar tillverkarens egna DoP-PDF:er utan fastighetsbeteckning — kontrolleras bara att 'Lahall' inte forekommer. Fasadritningens ordagranna anmarkning (fran blad 2):

```
Skorstenen mynnar minst 1,0 m över taktäckningen (BFS 2024:7 4
kap. 16 §). Höjden över nock följer tillverkarnas anvisningar
(bl.a. Premodul, NVI).
Krav i detta fall: minst 1,0 m över taktäckningen (fall 1).
Avstånd cc skorsten–nock 0,18 m
```

Fasadtexten har `BFS 2024:7 4 kap. 16 §` och `tillverkarnas anvisningar`. Innehaller inte `NVI 3000` (bara 'NVI' som varumarke). Nyckelord **Lahäll 12:9** verifierat i alla ritningar + kundguide + kontrollplan + situationsplan.

Oppnade bilder (Read):

- `bild_fasad_blad1.png` — namnrutan visar `Lahäll 12:9` / `Täby kommun`, anmarkningen BFS 2024:7, 'tillverkarnas anvisningar'. Bladet visar ostra langsidan 12,4 m, takfot 2,60 m, skorsten 0,22 m, nock 4,82 m.
- `bild_planritning.png` — rubriken `Planritning – Eldstad (skala 1:100)` + `Täby Lahäll 12:9`, namnruta `Lahäll 12:9` / `Täby kommun`. Eldstadsikon med pil mittemot (3,1 / 3,6 m avstand).

Undersokning (var namnet tas ifran):

- `/fastighet/search` returnerar `result['trakt']` ur Lantmateriets GPKG — `startklart/routes/fastighet.py:113`:
  ```
  'trakt': result['trakt'],
  ```
- `/api/generate/eldstad` tar `trakt: str = Form(...)` och anvander det direkt i `_full_beteckning(trakt, block, enhet, _kommunnamn)` — `startklart/routes/eldstad.py:542` och `:895`.
- Frontend lagrar sok-svaret i `eldData` (`static/js/eldstad.js:297`) men laser inte `eldData.trakt`. Vid generering lases `eld-trakt` input + `.toUpperCase()` i tre lagen — `static/js/eldstad.js:1295, 2435, 3287`.

Alltsa: sokandens inmatning anvands genomgaende; Lantmateriets officiella trakt (med \u00c4/\u00c5/\u00d6) hamnar aldrig i generatorerna. Skriver sokanden 'LAHALL' blir namnet 'Lahall 12:9' i alla handlingar, aven om LM har 'LAH\u00c4LL' i GPKG.

Forslag (fil:rad):

- `static/js/eldstad.js:285-297` — satt `document.getElementById('eld-trakt').value = d.trakt` efter lyckad sok, sa foljande FormData-rader far officiell beteckning.
- Alternativt: lat `/api/generate/eldstad` slaa upp fastigheten (`_hamta_fastighet_c`, radfinns redan pa `:890`) och anvand `fastighet['trakt']` + `fastighet['block']/enhet` i stallet for Form-input vid uppbygget av `_fastighet` (`startklart/routes/eldstad.py:895`). Backend-fixen taacker aven e-tjanst-klienter som inte ar var frontend.

## AUY — Avslut

Status: OK

Server stoppad:

```
$ bash scripts/k.sh bash scripts/server.sh stop
(ingen output)
```

Git-tillstand:

```
$ bash scripts/k.sh git log --oneline -1
1b9edf2 Slutfor 614b, Are blankett + LIEN 3:18 (615c)
$ bash scripts/k.sh git status
On branch main
Your branch is up to date with 'origin/main'.
nothing to commit, working tree clean
$ bash scripts/k.sh git branch --show-current
main
```

Inga commits, inga andringar i startklart/, static/, tests/, scripts/, data/, config/. Hjalpskripten (paket_lahall.py, verifiera.py) ligger i output/korningar/615d/. Inga riktiga mejl, ingen deploy, inget mot VPS, Neon rord bara via server (lokalt). VPS ej kontrollerad.

## Forslag

- Lagg till ett pytest-fall som bygger paket via `/api/generate/eldstad` med `trakt='LAHALL'` (ASCII) och fastighet som finns i GPKG som 'LAH\u00c4LL', och kontrollera att genererade PDF:er visar 'Lah\u00e4ll 12:9'. Detta skulle sakerstalla att en framtida backend-fix (anvand `fastighet['trakt']`) inte regredierar.
- Pymupdf saknas i `.venv` men finns i `/usr/local/bin/python3`. Overvaj att pin:a pymupdf i `requirements.txt` (eller docs/ref/ markering om det medvetet lever i system-python), sa att framtida paket-skript inte behover valja Python-binary manuellt.
- Pip install pymupdf i .venv startade i bakgrunden (byggdes from source, 10+ min) och lamnades att ga klart; den ar harmlos men bor avslutas naturligt innan nasta deploy sa den inte spiller till andra flockproc.

SAMLAT: OK
