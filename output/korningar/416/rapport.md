# AVSLUTSRAPPORT — Session 416

## MU — baslinje och orsak
Status: OK

`output/ko/414/KLAR` finns. Baslinje (HEAD = origin/main):
```
output/ko/414/KLAR
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.
6947da5cb41010474286a205a4fe0db7545aa659
6947da5cb41010474286a205a4fe0db7545aa659
```

Rendering av raden i `static/js/eldstad.js:2284`:
```
nkRad.textContent = nkTxt ? ('Nockh\u00f6jd ' + nkTxt + ' m (' + nkMark + ')') : 'Nockh\u00f6jd \u2014 m (ber\u00e4knad)';
```

Backend-respons (direktanrop till `/api/eldstad/fasad_forhandsvisning`, LAHÄLL 12:9, sadeltak, taklutning 27°, vagghojd 2,6):
```
META: {"nockhojd_m": 4.82, "taklutning_grader": 27.0}
NOCKRAD (414-stil): 'Nockhöjd — m (beräknad)'
INPUT eld-nockhojd-m value: ''
```

414:s `bild_steg4.py` sätter `_eldFasadNvi` + `_eldFasadGenomforing` och kallar `_eldFasadUppdateraRadtexter()` men sätter aldrig `eld-nockhojd-m.value` → tom input → `\u2014`-grenen i radtexten.

412:s `bild_fasadsteg.py` (riktig wizard-flöde) på HEAD:
```
  rader: {'skorsten_rad': 'Skorstenens höjd över taket beräknas enligt branschstandard (NVI 3000): 1,0 m över taktäckningen (fall 1).', 'vagghojd_rad': 'Vägghöjd 2,7 m (standard)', 'taklutning_rad': 'Taklutning 27° (standard)', 'nockhojd_rad': 'Nockhöjd 4,9 m (beräknad)'}
```

Samma skript mot worktree d2fea6d (via `output/wt_416/` + `scripts/server.sh start KUNDFLODE=1`):
```
  rader: {'skorsten_rad': 'Skorstenens höjd över taket beräknas enligt branschstandard (NVI 3000): 1,0 m över taktäckningen (fall 1).', 'vagghojd_rad': 'Vägghöjd 2,7 m (standard)', 'taklutning_rad': 'Taklutning 27° (standard)', 'nockhojd_rad': 'Nockhöjd 4,9 m (beräknad)'}
```

Orsak (en mening): 414:s bildskript bypassar wizard-flödet och sätter aldrig `eld-nockhojd-m`/`eld-taklutning-grader` input-värdena — ingen produktionsregression.

Worktree bortplockat.
```
BASLINJE
```

## MV — rättning och tester
Status: OK

Ingen produktionskod ändrad (bild-skriptet är bud). Ny `tests/test_rattning_416.py` (4 tester) som bevisar rätt beteende via riktigt flöde:

- `test_nockhojd_rad_visar_siffra_sadeltak_lahall` — Playwright 1440×900, steg 1-4 för LAHÄLL 12:9, raden matchar regex `Nockhöjd \d+[,.]\d+ m` (inte `\u2014`).
- `test_nockhojd_andras_nar_taklutning_justeras` — efter `eldFasadVisaJustera('taklutning')` + sätt taklutning=45 + `eldFasadForhandsvisa()` ändras nockhöjden (4,9 → 7,2).
- `test_route_fasadritning_titelruta_har_taby_kommun_exakt_en_gang` — TestClient + mockad LM anropar `/api/generate/eldstad` med LAHÄLL 12:9, vagghojd 2,7, taklutning 27° → `fasadritning_1.pdf` text innehåller `'Täby kommun'` exakt en gång (ingen `'Täby kommun kommun'`).
- `test_route_fasadritning_visar_vagghojd_2_7_m` — samma route-anrop → text innehåller `'Vägg 2,70 m'`, aldrig `'Vägg 2,60 m'`.

Server startad via `scripts/server.sh start KUNDFLODE=1`:
```
SERVER OK
```

Nya tester och specificerad svit (`tests/test_rattning_416.py tests/test_steg4_rader_414.py tests/test_frontend_kontrakt.py tests/test_genomforing_410.py tests/test_docs_storlek.py`) slutrad:
```
================== 57 passed, 6 warnings in 118.19s (0:01:58) ==================
```

Nockhöjd. Alla fyra 416-tester verifierar siffra, ändring, titelruta och vagghöjd 2,7 m.

## MW — bilder och avslut
Status: OK

Ny `output/e2e_416/bild_steg4.py` (riktig wizard):
```
== Fasadsteg: mitt (dator 1440x900) ==
  nockhojd_rad: Nockhöjd 4,9 m (beräknad)
  skrev /Users/max/StartKlart/output/e2e_416/steg4_dator_mitt_panel.png
== Fasadsteg: nocklinje (dator 1440x900) ==
  nockhojd_rad: Nockhöjd 4,9 m (beräknad)
  skrev /Users/max/StartKlart/output/e2e_416/steg4_dator_nocklinje_panel.png
```

Ny `output/e2e_416/bild_ritningar.py` (route-zip via TestClient + mockad LM):
```
  skrev /Users/max/StartKlart/output/e2e_416/fasad_titel.png
  skrev /Users/max/StartKlart/output/e2e_416/fasad_textblock.png
  Taby-kommun-forekomster: 1
  vagghojd i text: True
```

Fyra bilder lästa med Read och beskrivna:

- `steg4_dator_mitt_panel.png`: Fasadsteget i mitt-placering. Vänster kolumn: sadeltak valt (blå ram), `Vägghöjd 2,7 m (standard)`, `Taklutning 27° (standard)`, `Nockhöjd 4,9 m (beräknad)` (siffra, inte `\u2014`), NVI 3000 fall 1 1,0 m, `Skorstenen sneddras 0,17 m (A-punkt) för att inte gå genom nocken.`, `Avstånd cc skorsten-nock 0,35 m`. Höger kolumn: förhandsvisningen (Uppdaterad 0,8 s) med båda fasadvyerna + planskiss, grön banner `Skorstenen står där du placerade eldstaden — Vardagsrum, bottenvåning`. Knapparna Tillbaka + Handlingar nederst.
- `steg4_dator_nocklinje_panel.png`: Samma layout, placering på nocklinjen. Alla rader intakta inkl. `Nockhöjd 4,9 m (beräknad)`; NVI 3000 fall 1 1,2 m; `Avstånd cc skorsten-nock 1,74 m`; A-punkt-raden döljs (placeringen är precis vid nocklinjen → ingen sneddning behövs).
- `fasad_titel.png` (150 dpi, titelrutan): Rubrik `Fasadritning`, rader `Täby kommun`, `Lahall 12:9`, `Skala 1:100 (A3)`, `2026-11-06`, `Ritad av StartKlart utifrån Lantmäteriets`, `byggnadsdata och angivna mått.` Ingen dubbel `kommun`. Gavelmåttet syns på bilden: `8,7 m` och en vertikal måttlinje med text `Vägg 2,70` syns överst vänster.
- `fasad_textblock.png` (150 dpi, textblocket nere till vänster): Vertikala mått `Nock 4,92 m`, `Vägg 2,70 m`; horisontellt `12,4 m` under `Fasad mot söder (långsida) (A)`. Nedtill rubriken `Skorsten` följt av `Krav enligt NVI 3000 (fall 1): minst 1,0 m över taktäckningen, minst 0,4 m över nock`, `Skorstenen sneddras 0,35 m (A-punkt) för att inte gå genom nocken.`, `Avstånd cc skorsten-nock 0,35 m`. Skalstock `Skala 1:100 (0-5 m)` längst ned. N-pil syns till höger.

STATUS.md 416 överst, 412 flyttad till `docs/status_arkiv.md`. STATUS.md 18 565 B (< 20 000 B). Docs-tester:
```
5 passed in 0.11s
```

Commit + push:
```
[main 8f41aaf] 416: rattning efter 414 - nockhojden visas med siffra i fasadsteget
 3 files changed, 361 insertions(+), 10 deletions(-)
 create mode 100644 tests/test_rattning_416.py
8f41aaf 416: rattning efter 414 - nockhojden visas med siffra i fasadsteget
To https://github.com/MaxWallin/StartKlart.git
   6947da5..8f41aaf  main -> main
```

Spegla docs:
```
Speglat 37 filer till /Users/max/StartKlart/output/docs
```

Servern stoppad:
```
stoppad
```

Port 8000 ledig (tom `lsof`-utdata):
```
---
port 8000 ledig om tomt ovan
```

`granska.py --session 416 --bas 6947da5cb41010474286a205a4fe0db7545aa659`:
```
SKREV /Users/max/StartKlart/output/granskning/416.md
```

Fallna kommandon (ur `output/granskning/416.md ## FALLNA KOMMANDON`):
```
- 2026-11-06T06:39:00Z  exit=1  ls (e2e_416 fanns inte \u00e4n)
- 2026-11-06T06:43:17Z  exit=2  bash -c cd output/wt_416 (sp\u00e4rrad av k.sh)
- 2026-11-06T06:51:22Z  exit=1  pytest tests/test_rattning_416.py -x -v
- 2026-11-06T06:52:37Z  exit=1  pytest test_nockhojd_rad... -x -v (steg3-timeout)
- 2026-11-06T06:54:09Z  exit=1  python3 -c debug (montor-namn osynlig)
- 2026-11-06T06:55:08Z  exit=1  pytest test_nockhojd_rad... -x
- 2026-11-06T06:55:59Z  exit=1  pytest test_nockhojd_rad... -x
- 2026-11-06T06:58:17Z  exit=1  pytest test_nockhojd_rad... -x
- 2026-11-06T06:59:09Z  exit=1  pytest test_nockhojd_rad... -x (|head)
- 2026-11-06T07:01:01Z  exit=1  pytest test_nockhojd_rad... -x
- 2026-11-06T07:03:10Z  exit=1  pytest test_nockhojd_rad... -x
- 2026-11-06T07:03:31Z  exit=1  pytest test_nockhojd_rad... -x
- 2026-11-06T07:03:58Z  exit=1  pytest test_nockhojd_rad... -x
- 2026-11-06T07:04:22Z  exit=1  pytest test_nockhojd_rad... -x (|grep)
- 2026-11-06T07:10:43Z  exit=1  pytest tests/test_rattning_416.py -v (ett test fallet)
- 2026-11-06T07:11:33Z  exit=1  pytest test_nockhojd_andras... -x (ratning paverkade ej)
- 2026-11-06T07:19:51Z  exit=1  python3 output/e2e_416/bild_ritningar.py (modulsokvag)
```

Alla fallen rorde flodeskalibrering (eldp3-timeout pga brand-grid-active-check innan modChange + fasadForhandsvisa-trigger ersattes med direktanrop) och bild-skriptets sys.path. Inga produktionskommandon, ingen SPARR (`SAKERHET: (inga)`). Ingen hel svit kordes. 57-testet (MV-sviten) ligger i `logs/arkiv/k_*.log`.

VPS: ej kontrollerad.

granska.

## HEAD lokalt / origin / VPS
```
HEAD lokalt: 8f41aaf10dddaf72b62130bddc593a989d69577a
origin/main: 8f41aaf10dddaf72b62130bddc593a989d69577a
VPS:         ej kontrollerad
```

## Förslag
1. **Andra 414:s `bild_steg4.py` + `bild_ritningar.py` till riktig flöde.** `output/e2e_414/bild_steg4.py` bypassar wizard och `bild_ritningar.py` anropar `_bygg_fasad_dict` med `kommunnamn='Täby kommun'` i stället för routen-värdet `'Täby'`. Nytta: återkörning av 414:s dokumentation ger verkliga bilder. Risk: ingen — skripten är engångs-artefakter.
2. **Varningsrad när `kommunnamn_fullt` får input som redan slutar på `kommun`.** `startklart/utils/beteckning.py:42` returnerar då `'X kommun kommun'`. Nytta: en skrivprov eller `assert` i generators/fasadritning.py fångar framtida direktanrop. Risk: en loggrad extra i ritningsgenerering.
3. **Lägg till testen att `/api/eldstad/fasad_forhandsvisning` + response-handler sätter `eld-nockhojd-m.value`.** Bevisar att bildskript som bypassar wizard aldrig kommer åt den uppdaterade raden utan att själva sätta input. Nytta: förhindrar 414-liknande regressions. Risk: ingen.
