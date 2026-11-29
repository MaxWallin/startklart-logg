# AVSLUTSRAPPORT — Session 429

Sessionen inventerade alla regeltexter, hänvisningar och gränsvärden som ligger utanför `data/regler/*.json`. Ingen kodändring, ingen deploy. Resultat i `output/spec/429_regelinventering_resultat.md` + `output/spar/fakta/regelinventering.json`. Dokumenterade sessionen i STATUS.md och arkiverade 425.

## OT — Baslinje och sökning

```
bash scripts/k.sh git switch main && bash scripts/k.sh git pull --ff-only
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.
HEAD: f84a4290addebd3618f70caa7379e191168dd9cc
origin/main: f84a4290addebd3618f70caa7379e191168dd9cc

bash scripts/k.sh wc -c /Users/max/StartKlart/output/spec/429_regelinventering.md
   3541 /Users/max/StartKlart/output/spec/429_regelinventering.md
```

BASLINJE OK. HEAD lokalt = origin/main = `f84a4290addebd3618f70caa7379e191168dd9cc`. Spec-storlek 3541 bytes = förväntat.

Grep i `startklart/`, `static/` och `scripts/` (utom tester) på:

```
PBL|BBR|BFS|NVI|EN 1[36]|Boverket|Lag 2025|4,5|400 kg|GDPR|kap |§
=>
24 PBL/Lag-stranger (8 filer)
 7 NVI-stranger (4 filer: fasadritning, eldstad-route, kundguide, eldstad.js)
 7 EN-standardstranger (dop_val, produktdata, katalog)
 2 EN 1856-utanfor-scope (admin.py, admin_dop.js)
 9 "4,5"-stranger i regelbetydelse (attefall, rivning, resolver, ACTION)
 5 "Lag 2025:974"-stranger (resolver, ACTION)
 2 "GDPR"/"lag (2000:832)"-stranger (fullmakt)
 2 konstanter TUNG_ELDSTAD_KG=400, GRANNHUS_TILLUFT_M=10 (produktdata.py)
 2 INRE_LINJE_M=0.3 (avstand_yttervagg + placering_zoner)
BBR/BFS = 0 traffar (stadat i 424-427)
```

Status: OK.

## OU — Klassning (nyckelord: regelregister)

```
Totalt 47 unika regeltraffar i 15 filer, grupperade pa amne:
- Eldstad / rokkanal (PBL-anmalan):  8 traffar
- Skorsten / tak (NVI 3000):        10 traffar
- Attefall / komplement / 4,5 m:    11 traffar
- Kontrollplan rivning + komplement: 5 traffar
- DoP / EN-standarder:                8 traffar
- Geometri (yttervagg 0,3 m):         2 traffar
- Fullmakt (lag 2000:832 + GDPR):     2 traffar
- Kommunkrav (dict i rules):          1 traff
```

Per post i resultat-filen: fil:rad, citat_kort, påverkan, typ (hänvisning/gränsvärde/kravlogik/kommunkrav), i_register (ja/delvis/nej, vilket id), kalla, risk, forslag. Fil: `output/spec/429_regelinventering_resultat.md`. Nyckelord: regelregister.

Register idag har parametrar men läses inte alltid ur registret (ex: `min_over_nock_m=0.4` finns i `skorstenshojd_nvi3000.json` men är hårdkodat i `fasadritning.py:601`).

Status: OK.

## OV — Sammanställning och avslut (nyckelord: granska)

```
Antal traffar per risk (output/spec/429_regelinventering_resultat.md):
  Hog:   34 (72 %)
  Medel:  8 (17 %)
  Lag:    5 (11 %)
  Summa: 47
Traffar utan kalla i register idag: 44 av 47
```

```
Kallor som behovs (lista):
PBL 2010:900 (6 kap 5 §, 9 kap 2 §, 9 kap 4a §, 10 kap 6-8 §§)
Lag 2025:974 (storre lovfria komplementbyggnader + solceller)
Boverkets allmanna rad: friggebod (4,5 m), eldstader (400 kg)
NVI 3000 installationsanvisning (textmallar)
Avfallsforordning SFS 2020:614
EN 15250 (kakelugn)
Lag 2000:832 (elektroniska signaturer, om fullmakt aktiveras)
GDPR 2016/679 art 13
Fem pilotkommuners e-tjanstsidor (citat i kommunkrav.py)
```

JSON-filen (en post per traff):

```
bash scripts/k.sh python3 -c "import json; d=json.load(open('/Users/max/StartKlart/output/spar/fakta/regelinventering.json')); print('JSON OK, antal traffar:', len(d['traffar']))"
JSON OK, antal traffar: 47
```

STATUS.md + `docs/status_arkiv.md` uppdaterade (425 flyttad till arkivet, 429 överst). Docs-commit skriven och pushad:

```
bash scripts/k.sh git add STATUS.md docs/status_arkiv.md && bash scripts/k.sh git commit -m "docs: regelinventering (session 429)"
[main b71db81] docs: regelinventering (session 429)
 2 files changed, 17 insertions(+), 9 deletions(-)

bash scripts/k.sh git push origin main
To https://github.com/MaxWallin/StartKlart.git
   f84a429..b71db81  main -> main

bash scripts/k.sh python3 scripts/spegla_docs.py
Speglat 37 filer till /Users/max/StartKlart/output/docs

bash scripts/k.sh python3 scripts/granska.py --session 429 --bas f84a4290addebd3618f70caa7379e191168dd9cc
SKREV /Users/max/StartKlart/output/granskning/429.md
```

`tests/test_docs_storlek.py` grön efter uppdatering:

```
bash scripts/k.sh python3 -m pytest tests/test_docs_storlek.py -q
.....                                                                    [100%]
5 passed in 0.10s
```

granska. Status: OK.

## Förslag

1. Flytta kontrollplan_rivning (12 punkter) + kontrollplan_komplement (10 punkter) till `data/regler/*.json` med `kalla=branschstandard el. Boverket` och `status=utkast` tills kälkällan är verifierad — samma spår som 406 gjorde för eldstadens kontrollplan.
2. En gemensam `nvi3000_text.json` eller `malltext_krav` som fält i `skorstenshojd_nvi3000.json`, så att `fasadritning.py`, `kundguide.py`, `eldstad.py` och `static/js/eldstad.js` alla läser samma textmall.
3. Ny regel `tung_eldstad.json` med `vikt_grans_kg=400`, `grannhus_tilluft_m=10`, `vikt_okand_impl_tung=['EN 15250']` — ersätter de två konstanterna i `produktdata.py` och tar ur `eldstad.js` två hårdkodade textrader.

## HEAD

```
Lokalt:     b71db816b67ef62c858fe0f98f0aa33cfd785319
origin/main: b71db816b67ef62c858fe0f98f0aa33cfd785319
VPS:        ej kontrollerad
```
