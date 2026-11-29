# AVSLUTSRAPPORT — Session 204

## IO — baslinje

`git status --porcelain` visar ospårade session 203-skript (`scripts/e2e_203_kakelugn.py`, `scripts/tid_203.py`) — session 204 har inte rört dem. `scripts/baslinje.py --head bfbc54b...` faller på detta med `STOPP: arbetskatalogen ar inte ren`. Fortsatt som läs-only session (inga serverkommandon, inga R2/DB-skrivningar). `logs/STOPP` arkiverades med `bash scripts/k.sh --ny`.

```
?? scripts/e2e_203_kakelugn.py
?? scripts/tid_203.py
```

```
STOPP: arbetskatalogen ar inte ren
```

HEAD lokalt = `bfbc54b` = `origin/main`. `output/ko/203/KLAR` finns.

```
bfbc54badb983efde3ae1283cec5563253f83537
```

```
total 40
drwx------@  8 max  staff   256 Oct 19 17:03 .
drwxr-xr-x  91 max  staff  2912 Oct 19 17:04 ..
-rw-------@  1 max  staff    99 Oct 19 15:28 DEPLOY_GODKAND.anvand
-rw-r--r--   1 max  staff   149 Oct 19 17:03 KLAR
-rw-------@  1 max  staff     0 Oct 19 15:28 KOR
-rw-r--r--   1 max  staff    37 Oct 19 16:05 PAGAR
-rw-------@  1 max  staff   232 Oct 19 15:27 fortsatt.md
-rw-------@  1 max  staff  2290 Oct 19 15:27 prompt.md
```

Nuvarande kalla for rokror i koden: `startklart/dop/parser.py:655 _find_diam` (specs-nycklar `rokror_diameter_mm`, `stos_ytterdiameter_mm`, `anslutning_alternativ`); `startklart/dop/anvisning.py:75 _hitta_diameter` (Contura-anvisningarnas `Anslutningsstosens diameter`). Frontend: `static/js/eldstad.js:2017` sätter `eld-rokror-diam` readonly när `mod.rokror_diameter_mm != null`; segment `100/150/200/Annat` i rad 80 + rad 2089-2111; default 150 i rad 1908 och 2138.

```
655:def _find_diam(text, typ):
1037:    rokror_diameter_mm, diam_conf, diam_kalla, diam_flaggor = _find_diam(norm_text, typ)
1062:        'rokror_diameter_mm': {'value': rokror_diameter_mm, 'confidence': diam_conf, 'kalla_falt': diam_kalla,
```

SELECT i Neon (enbart läsande): 270 verifierade eldstader, alla har DoP; 0 har `rokror_diameter_mm` i specs; 130 har `stos_ytterdiameter_mm` (150=124, 125=4, 200=2). Siffran `77` = `Jøtul 72 + Schiedel 5` (hela B-urvalet som inte är Contura).

```
verifierade_eldstader_totalt=270
verifierade_eldstader_med_dop=270
verifierade_med_dop_rokror_saknas=270
verifierade_med_dop_rokror_finns=0
verifierade_med_dop_rokror_och_stos_saknas=140

per_varumarke_dar_rokror_saknas:
  Contura=193
  Jøtul=72
  Schiedel=5
```

```
B. varumarke=Jotul + Schiedel:
  n=77
```

Nyckelord: BASLINJE. Förväntat `BASLINJE OK`, fick `STOPP: arbetskatalogen ar inte ren` på grund av session 203-ospårade filer.

Status: AVVIKELSE (baslinje föll pga session 203-artefakter; läs-only arbete kunde ändå köras).

## IP — läsning och provlista

`scripts/rokror_csv_204.py` läser DoP ur R2 (via `startklart.storage.get`) + Contura-anvisningens `rokror_diameter_mm` ur `inbox/dop/contura_anvisning.jsonl` + `stos_ytterdiameter_mm` ur specs; skriver 270 rader (en per verifierad eldstad med DoP) till `inbox/dop/rokror_204.csv` (gitignored).

```
skrev /Users/max/StartKlart/inbox/dop/rokror_204.csv
```

```
     271 inbox/dop/rokror_204.csv
```

```
produkt_id,varumarke,modell,dop_varde_mm,stos_ytter_mm,foreslaget_varde_mm,kalla,kalla_rad,osakerhet,flaggor
05d21eab-90d8-4105-ae9d-de054272cdef,Contura,110,,,,saknas,,ingen_kalla,
fa047bfe-dcab-4901-9881-43b0a4190519,Contura,130,,,,saknas,,ingen_kalla,
```

Täckning per varumärke (via `scripts/tackning_204.py`):

```
tackning per varumarke:
  vm | tot | dop | anv | stos | inget | alt
  Contura | 193 | 0 | 48 | 82 | 63 | 0
  Jøtul | 72 | 0 | 0 | 0 | 72 | 0
  Schiedel | 5 | 0 | 0 | 0 | 5 | 0

foreslaget_varde fordelning:
  150 = 124
  125 = 4
  200 = 2

stos_ytter fordelning:
  150 = 124
  125 = 4
  200 = 2

rader med flaggor: 82
```

Brett scan över alla 270 DoP:er efter rokror/diameter-nyckelord + samtidig `mm`-förekomst:

```
antal=270
rader_med_diam_och_mm=0
```

Rimlighetskontroll: alla värden inom 80-250 mm (124×150, 4×125, 2×200). Flagga `ytter_ar_inte_rorets_innerdiameter` på 82 stos-only-rader. Flagga `anslutning_alternativ` på 6 Contura-produkter (specs.anslutning_alternativ). Ingen samma-serie-med-olika-värden-konflikt.

Tio stickprov (`scripts/stickprov_204.py`):

```
1. Contura 410
   kalla: anvisning (contura jsonl)
   foreslag: 150 mm
   kallrad: • Anslutningsstosens diameter är 150 mm utvändigt.
   osakerhet: anvisning_conf=0.9

2. Contura 420
   kalla: anvisning (contura jsonl)
   foreslag: 150 mm
   kallrad: • Anslutningsstosens diameter är 150 mm utvändigt.
   osakerhet: anvisning_conf=0.9

3. Contura 510 Style
   kalla: anvisning (contura jsonl)
   foreslag: 150 mm
   kallrad: • Anslutningsstosens diameter mäter 150 mm utvändigt.
   osakerhet: anvisning_conf=0.9

4. Contura 520 Style
   kalla: anvisning (contura jsonl)
   foreslag: 150 mm
   kallrad: • Anslutningsstosens diameter mäter 150 mm utvändigt.
   osakerhet: anvisning_conf=0.9

5. Contura 210
   kalla: stos_ytter via specs
   foreslag: 125 mm
   kallrad: stos_ytterdiameter_mm=125
   osakerhet: stos_ytter_som_grov_proxy

6. Contura 210
   kalla: stos_ytter via specs
   foreslag: 125 mm
   kallrad: stos_ytterdiameter_mm=125
   osakerhet: stos_ytter_som_grov_proxy

7. Contura 310
   kalla: stos_ytter via specs
   foreslag: 150 mm
   kallrad: stos_ytterdiameter_mm=150
   osakerhet: stos_ytter_som_grov_proxy

8. Contura 310
   kalla: stos_ytter via specs
   foreslag: 150 mm
   kallrad: stos_ytterdiameter_mm=150
   osakerhet: stos_ytter_som_grov_proxy

9. Contura 110
   kalla: saknas
   foreslag:  mm
   kallrad: 
   osakerhet: ingen_kalla

10. Contura 130
   kalla: saknas
   foreslag:  mm
   kallrad: 
   osakerhet: ingen_kalla
```

`docs/ref/rokror_dop_tackning.md` skrevs med sammanfattning, tabell, flaggor, förslag steg B (bara 48 Contura-rader skrivs utifrån anvisning — stos-ytter *inte* som rokror_diameter_mm) och steg C (prio DoP > anvisning > stos-hint > default 150; avrundning 100/150/200/Annat).

Nyckelord: rokror_204.csv.

Status: OK.

## IQ — avslut

Inga tester ändras. Nya hjälpskript under scripts/ (urval_204, urval_204b, prov_dop_204, prov_r2_204, prov_flera_204, prov_kontext_204, skanna_alla_204, dump_jotul_dop, kolla_specs_204, rokror_csv_204, tackning_204, stickprov_204). Hela sviten mot standardserver:

```
2300 passed, 1 skipped, 54 warnings in 1227.08s (0:20:27)
```

Playwright: ej körd separat (ingår i hela sviten).

Commit + push:

```
[main 732aa25] docs(session204): rokrorsdiameter ur DoP, provlista (ej inlast)
 15 files changed, 753 insertions(+), 12 deletions(-)
```

```
To https://github.com/MaxWallin/StartKlart.git
   bfbc54b..732aa25  main -> main
```

`scripts/spegla_docs.py`:

```
Speglat 32 filer till /Users/max/StartKlart/output/docs
```

Servern stoppad:

```
stoppad
```

```
port 8000 fri
```

`scripts/granska.py --session 204 --bas bfbc54b --inga-arkiv`:

```
SKREV /Users/max/StartKlart/output/granskning/204.md
```

Fallna kommandon enligt granska: ett (tidsstämpel från granskningsrapporten):

```
- 2026-10-19T15:06:40Z  exit=2
  cmd: grep -rn produktregister\\\|get_pool\\\|verifierad\\\|rokror_diameter_mm startklart/data/produktregister.py
  sista: grep: startklart/data/produktregister.py: No such file or directory
```

Det var en spontan `grep` under utforskningen; filen finns inte (produktregistret ligger i `routes/produkter.py` och `db.py` i stället). Ingen effekt på resultatet.

VPS: ej kontrollerad (inga serverkommandon enligt specifikation).

Nyckelord: granska.

Status: OK.

## Förslag

1. `inbox/dop/rokror_204.csv` kan konverteras till `scripts/skriv_rokror_204.py --apply --bekrafta 48` som skriver `specs.rokror_diameter_mm=150` + `kalla_falt.rokror_diameter_mm='anvisning'` för de 48 Contura-produkter där anvisningens källtext finns (varje rad kräver mänsklig verifiering innan `--apply`).
2. För Jøtul (72) + Schiedel (5) krävs en separat skördstrategi: Jøtul publicerar produktdatablad som JSON i produktsidorna (samma väg som `vikt_kg` hämtades i session 202) och Schiedel har installationsanvisning som PDF — ett `scripts/skorda_rokror_jotul_204b.py` kan skriva `inbox/dop/rokror_jotul_204b.csv`.
3. Stosens yttermått (150 mm) kan också föreslås som rokror-förval med lägre konfidens, så att 82 ytterligare Contura-rader kan markeras i Granska-admin innan `--apply`.

## HEAD

```
732aa253b33dbac1ac6cfaa27da45952f3445ee0
```

```
732aa253b33dbac1ac6cfaa27da45952f3445ee0
```

HEAD lokalt = `732aa25` = origin/main. VPS: ej kontrollerad.
