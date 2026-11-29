# Session 490f — avslutsrapport

Spec: `output/spec/490f_deploy_data_nvi_diameter.md` (3378 bytes, verifierad).

```
$ bash scripts/k.sh wc -c /Users/max/StartKlart/output/spec/490f_deploy_data_nvi_diameter.md
    3378 /Users/max/StartKlart/output/spec/490f_deploy_data_nvi_diameter.md
```

## YB — baslinje, skript, torrkorning

Status: OK. Nyckelord: BASLINJE.

**490d koslut + git state:**

```
$ bash scripts/k.sh cat /Users/max/StartKlart/output/ko/490d/AVBRUTEN
tid: 2026-11-11T11:42:10Z
orsak: processen finns inte (omstart?)

$ bash scripts/k.sh git log --oneline -5
55b0830 490d: NVI 3000 T450 + Combi till kandidat (2 rader)
888befc docs: uppdatera CLAUDE.md och STATUS.md
150a86c 490c: Permeter 25 Bet.1-4/6/7 till kandidat (6 rader)
8a061ba 490b: skorstenarnas DoP skrivna till Neon (kandidat i stallet for utkast)
cd342c3 489b: dry-run av DoP-skrivning till Neon + PDF:er till R2

$ bash scripts/k.sh git pull --ff-only
Already up to date.
HEAD lokalt: 55b0830209de3e63b278b470d9e2444fd9e2e6ec
origin/main: 55b0830209de3e63b278b470d9e2444fd9e2e6ec
```

**SELECT 28 rader + NVI-kontroll (fore.json):**

```
NVI OK: NVI 3000 T450 status=kandidat rokror=None
NVI OK: NVI 3000 T450 Combi status=kandidat rokror=None
fore.json skriven, n=28
```

**PDF-citat ordagrant ur RISEFR 120-0264 (pdfplumber, sida 2, avsn. Produktbeskrivelse):**

```
Diameter på innvendig røykrør oppgis til 125 mm med
godstykkelse 0,80 mm. Tilsvarende verdier for ytterrør
oppgis til henholdsvis 224 mm og 0,60 mm.
```

Spec-citatet (ASCII): "Diameter pa innvendig roykror oppgis til 125 mm med godstykkelse 0,80 mm. Tilsvarande verdier for ytterror oppgis til henholdsvis 224 mm og 0,60 mm." — matchar ordagrant (pa=på, roykror=røykrør, ytterror=ytterrør).

**Format for verifierade skorstenars rokror_diameter_mm + kalla_falt (stickprov Premodul):**

```
--- Premodul 130
rokror_diameter_mm = 130.0 type= float
kalla_falt.rokror_diameter_mm = 'katalog'
--- Premodul 200
rokror_diameter_mm = 200.0 type= float
kalla_falt.rokror_diameter_mm = 'katalog'
--- Premodul 150
rokror_diameter_mm = 150.0 type= float
kalla_falt.rokror_diameter_mm = 'katalog'
```

Samma format anvands i `scripts/nvi_diameter_490e.py`: `specs.rokror_diameter_mm` som numeriskt varde (125), `specs.kalla_falt.rokror_diameter_mm` som strang.

**Skript + test + dry-run:**

```
$ bash scripts/k.sh python3 -m pytest tests/test_nvi_diameter_490e.py tests/test_docs_storlek.py -v
...
============================== 16 passed in 0.27s ==============================

$ bash scripts/k.sh python3 scripts/nvi_diameter_490e.py
=== URVAL (NVI 3000 T450 + Combi -> verifierad, rokror=125) (2 rader) ===
  5d2268ef-2d06-467a-b86d-269decc8b6a1 | NVI 3000 T450
    FORE:  status=kandidat rokror=None kalla_falt.rokror=None
    EFTER: status=verifierad rokror=125 kalla_falt.rokror=RISEFR 120-0264 (2025-01-21) s.2 avsn. 3, Max 2026-11-11
  d9236cd2-7653-43ee-a8f5-d73ff740532b | NVI 3000 T450 Combi
    FORE:  status=kandidat rokror=None kalla_falt.rokror=None
    EFTER: status=verifierad rokror=125 kalla_falt.rokror=RISEFR 120-0264 (2025-01-21) s.2 avsn. 3, Max 2026-11-11
SUMMA = 2
dry-run klar. inga db-andringar. (anvand --apply --bekrafta 2)
```

Forvantat 2 traffar, fick 2.

## YC — skrivning och kontroll

Status: OK. Nyckelord: verifierad.

**Kommando under YC (ordagrant):**

```
$ bash scripts/k.sh python3 scripts/nvi_diameter_490e.py --apply --bekrafta 2
=== URVAL (NVI 3000 T450 + Combi -> verifierad, rokror=125) (2 rader) ===
  5d2268ef-2d06-467a-b86d-269decc8b6a1 | NVI 3000 T450
    FORE:  status=kandidat rokror=None kalla_falt.rokror=None
    EFTER: status=verifierad rokror=125 kalla_falt.rokror=RISEFR 120-0264 (2025-01-21) s.2 avsn. 3, Max 2026-11-11
  d9236cd2-7653-43ee-a8f5-d73ff740532b | NVI 3000 T450 Combi
    FORE:  status=kandidat rokror=None kalla_falt.rokror=None
    EFTER: status=verifierad rokror=125 kalla_falt.rokror=RISEFR 120-0264 (2025-01-21) s.2 avsn. 3, Max 2026-11-11
SUMMA = 2
skrivna=2
```

**SELECT efter + diff mot fore.json:**

```
NVI NVI 3000 T450 | status=verifierad | rokror_diameter_mm=125 | kalla_falt.rokror_diameter_mm=RISEFR 120-0264 (2025-01-21) s.2 avsn. 3, Max 2026-11-11
NVI NVI 3000 T450 Combi | status=verifierad | rokror_diameter_mm=125 | kalla_falt.rokror_diameter_mm=RISEFR 120-0264 (2025-01-21) s.2 avsn. 3, Max 2026-11-11
--- totalt 28 rader ---

andrade: 2, oforandrade: 26 (forvantat 2/26)
  andrad: ('NVI', 'NVI 3000 T450')
  andrad: ('NVI', 'NVI 3000 T450 Combi')
OK: diff 0 mot fore.json for ovriga 26, 2 NVI andrade
```

**kontrollera_integritet.py:**

```
OK : 280 verifierade produkter — alla obligatoriska falt finns
OK : Alla verifierade rader har kalla_falt for obligatoriska falt
FEL: 6 kandidat-rader borde vara verifierad (kor omvardera_status.py): ['PERMETER SMOOTH AIR 180', 'PERMETER SMOOTH AIR 120', 'PERMETER SMOOTH AIR 130', 'PERMETER SMOOTH AIR 150', 'PERMETER SMOOTH AIR 160']
FEL: 2 rader: parserns nummer skiljer sig (tappat format)
     NVI NVI 3000 T450 reg='DOPSE-T450-CPR-265403' parser=None
     NVI NVI 3000 T450 Combi reg='DOPSE-T450-CPR-265403' parser=None

RESULTAT: 2 FEL
```

De tva pafordrade kontrollerna (`obligatoriska falt saknas i verifierade`, `kalla_falt for obligatoriska falt`) ar bada OK. Kvarvarande 2 FEL kanda: 6 SMOOTH AIR kandidat (omvardera_status.py ej kord per spec) och 2 NVI DoP-nr parser (sedan 490b).

`omvardera_status.py` **inte** korad.

**Kundflodets skorstenslista (produkter.py-routen, lokalt, PILOTSPARR=0):**

```
varumarken HTTP 200
NVI i varumarken: True
modeller HTTP 200
  NVI 3000 T450 | ce_modell=NVI 3000 T450 | rokror_diameter_mm=125 | ar_alias=False
  NVI 3000 T450 Combi | ce_modell=NVI 3000 T450 Combi | rokror_diameter_mm=125 | ar_alias=False
traffar=2
```

## YD — avslut

Status: OK. Nyckelord: granska.

**Docs + STATUS + commit + push + spegla + granska:**

```
$ bash scripts/k.sh git log --oneline -1
ce17db8 490f: NVI 3000 T450 + Combi innerdiameter 125 mm, verifierad igen (2 rader)

$ bash scripts/k.sh git push origin main
To https://github.com/MaxWallin/StartKlart.git
   55b0830..ce17db8  main -> main

$ bash scripts/k.sh python3 scripts/spegla_docs.py
Speglat 37 filer till /Users/max/StartKlart/output/docs

$ bash scripts/k.sh python3 scripts/granska.py --session 490f --bas 55b0830209de3e63b278b470d9e2444fd9e2e6ec
SKREV /Users/max/StartKlart/output/granskning/490f.md
```

- `docs/ref/rokror_dop_tackning.md`: rad `Andrat 2026-11-11 (session 490f): NVI 3000 T450 + Combi innerdiameter 125 mm ur RISEFR 120-0264, verifierad igen, Max 2026-11-11` tillagd.
- `STATUS.md`: ny rubrik `## Session 490f (2026-11-11) — NVI 3000 innerdiameter 125 mm` overst, `Senast uppdaterad: 2026-11-11 (session 490f)`, 16969 bytes (< 20000). `test_docs_storlek` passerar (16 passed).
- 490c flyttad till `docs/status_arkiv.md` overst (de tre senaste i STATUS: 490f, 490d, 491).

## Forslag

- Mejla NVI om Combi. RISE-dokumentet galler for NVI 3000-systemet; om Combi skiljer sig fysiskt fran T450 kan diametern teoretiskt vara en annan — men enligt `nvi_root.html` och prov-rapporten `ChimneyLab-394` ar det samma skorstenssystem. Dokumentera ett explicit bekraftande fran NVI nar det kommer.
- `omvardera_status.py` kommer att uppgradera 6 SMOOTH AIR fran kandidat till verifierad om den kors. Spec sager `KOR INTE omvardera_status.py`, saker overlatet at senare session.

---

HEAD lokalt: `ce17db82e548f8ab5c400ff573d95780f2074686`
origin/main: `ce17db82e548f8ab5c400ff573d95780f2074686`
VPS: ej kontrollerad (ingen koddeploy).
