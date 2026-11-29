# AVSLUTSRAPPORT session 490c — Permeter 25 Bet.1-4/6/7 till status 'kandidat'

## XV — baslinje, skript, torrkorning
Status: OK.

Spec: `output/spec/490c_deploy_data_permeter25_kandidat.md` (2593 B).

`output/ko/490b/KLAR` finns:
```
DEPLOY_GODKAND.anvand
KLAR
KOR
PAGAR
fortsatt.md
prompt.md
```

`git switch main` + `git pull --ff-only`:
```
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.
```

HEAD lokalt = origin/main:
```
8a061ba53531f9480512326fb42c31db556652ed
8a061ba53531f9480512326fb42c31db556652ed
```

SELECT (28 rader) sparad i `output/korningar/490c/fore.json`:
```
ANTAL = 28
```

Nytt skript `scripts/satt_kandidat_490c.py` (mall `scripts/skriv_rokror_392.py`):
- WHERE `varumarke = 'Schiedel' AND typ = 'skorsten' AND status = 'verifierad' AND modell = ANY(6 Bet.1-4/6/7)`.
- `--dry-run` standard (id | modell | fore | efter).
- `--apply` kraver `--bekrafta 6` och exakt 6 traffar.
- En transaktion, `rowcount != 1` -> rollback + exit 1.

Nytt test `tests/test_satt_kandidat_490c.py` (10 tester, fejkade rader, ingen Neon-kontakt). Tester + test_docs_storlek:
```
$ bash scripts/k.sh python3 -m pytest tests/test_satt_kandidat_490c.py tests/test_docs_storlek.py -v
...
15 passed in 0.25s
```

Dry-run (6 rader, SUMMA = 6):
```
$ bash scripts/k.sh python3 scripts/satt_kandidat_490c.py --dry-run
=== URVAL (6 Schiedel PERMETER 25 Bet.1-4/6/7 -> kandidat) ===
  d6102616-8ccc-4617-aa2e-ccd139592f8a | PERMETER 25 DN (80-300) Bet.1 | FORE: verifierad | EFTER: kandidat
  a927dba3-7e7c-4287-93ce-590ece1f3657 | PERMETER 25 DN (80-300) Bet.2 | FORE: verifierad | EFTER: kandidat
  f273907a-2b4e-4232-b8b0-6e7af90d0450 | PERMETER 25 DN (80-300) Bet.3 | FORE: verifierad | EFTER: kandidat
  08e4b37e-1249-415e-83d1-43aa1e7985ae | PERMETER 25 DN (80-300) Bet.4 | FORE: verifierad | EFTER: kandidat
  cb5e2481-d924-469f-ab2f-bf2991077e6e | PERMETER 25 DN (80-300) Bet.6 | FORE: verifierad | EFTER: kandidat
  51c4da87-5d67-4499-80c8-4cb6038cc578 | PERMETER 25 DN (80-300) Bet.7 | FORE: verifierad | EFTER: kandidat
SUMMA = 6
dry-run klar. inga db-andringar. (anvand --apply --bekrafta 6)
```

Nyckelord: BASLINJE.

## XW — skrivning och kontroll
Status: OK.

Kommando (ordagrant, en gang):
```
$ bash scripts/k.sh python3 scripts/satt_kandidat_490c.py --apply --bekrafta 6
=== URVAL (6 Schiedel PERMETER 25 Bet.1-4/6/7 -> kandidat) ===
  d6102616-8ccc-4617-aa2e-ccd139592f8a | PERMETER 25 DN (80-300) Bet.1 | FORE: verifierad | EFTER: kandidat
  a927dba3-7e7c-4287-93ce-590ece1f3657 | PERMETER 25 DN (80-300) Bet.2 | FORE: verifierad | EFTER: kandidat
  f273907a-2b4e-4232-b8b0-6e7af90d0450 | PERMETER 25 DN (80-300) Bet.3 | FORE: verifierad | EFTER: kandidat
  08e4b37e-1249-415e-83d1-43aa1e7985ae | PERMETER 25 DN (80-300) Bet.4 | FORE: verifierad | EFTER: kandidat
  cb5e2481-d924-469f-ab2f-bf2991077e6e | PERMETER 25 DN (80-300) Bet.6 | FORE: verifierad | EFTER: kandidat
  51c4da87-5d67-4499-80c8-4cb6038cc578 | PERMETER 25 DN (80-300) Bet.7 | FORE: verifierad | EFTER: kandidat
SUMMA = 6
skrivna=6
```

SELECT efter (28 rader; 6 Permeter 25 Bet.1-4/6/7 = kandidat):
```
ANTAL = 28

=== Permeter 25 Bet.1-4/6/7 (ska vara kandidat) ===
  PERMETER 25 DN (80-300) Bet.1 | kandidat
  PERMETER 25 DN (80-300) Bet.2 | kandidat
  PERMETER 25 DN (80-300) Bet.3 | kandidat
  PERMETER 25 DN (80-300) Bet.4 | kandidat
  PERMETER 25 DN (80-300) Bet.6 | kandidat
  PERMETER 25 DN (80-300) Bet.7 | kandidat

=== DIFF: alla rader utom de 6 Permeter 25 Bet.1-4/6/7 ===
Antal rader diff mot fore (exkl 6 Permeter 25): 0
```

`kontrollera_integritet.py` (3 FEL kvar — felet `obligatoriska falt saknas i verifierade` for Permeter 25 **borta**):
```
=== Integritetskontroll ===

Produkter i DB: 293
Dokument i DB: 296

OK : Alla produkter har minst ett dokument
OK : 296 dokumentrader — alla har R2-objekt
OK : 212 R2-objekt — alla har dokumentrad
OK : 296 dokument — sha256 stammer
FEL: 2 obligatoriska falt saknas i verifierade: [('NVI 3000 T450', 'rokror_diameter_mm'), ('NVI 3000 T450 Combi', 'rokror_diameter_mm')]
OK : Inga dubbletter pa (varumarke, modell, typ, en_standard)
OK : Alla produkter har rokgas-källfalt
OK : Alla 293 produktrader klarar validate_produktdata
OK : Inga dop_nummer-kollisioner pa samma produkt-nyckel
OK : Alla verifierade produkter har verifierad_av
OK : Ingen rad har rokror_diameter_mm harroer fran ytterdiameter
OK : Inga (varumarke, modell) finns som bade eldstad och skorsten
OK : Ingen rad har bade stos_ytterdiameter_mm och anslutning_alternativ
OK : Alla verifierade rader har kalla_falt for obligatoriska falt
OK : Alla skorsten-rader med modellnamnsdiameter har kalla_falt=modellnamn/katalog
OK : Inga soknamn-kollisioner
FEL: 6 kandidat-rader borde vara verifierad (kor omvardera_status.py): ['PERMETER SMOOTH AIR 180', 'PERMETER SMOOTH AIR 120', 'PERMETER SMOOTH AIR 130', 'PERMETER SMOOTH AIR 150', 'PERMETER SMOOTH AIR 160']
FEL: 2 rader: parserns nummer skiljer sig (tappat format)
     NVI NVI 3000 T450 reg='DOPSE-T450-CPR-265403' parser=None
     NVI NVI 3000 T450 Combi reg='DOPSE-T450-CPR-265403' parser=None
VARNING: 7 rader har registret ett varde utan giltigt format
     Schiedel PERMETER 25 DN (80-300) Bet.1 reg='009-DOP-2018-06-04' parser=None
     Schiedel PERMETER 25 DN (80-300) Bet.2 reg='009-DOP-2018-06-04' parser=None
     Schiedel PERMETER 25 DN (80-300) Bet.3 reg='009-DOP-2018-06-04' parser=None
     Schiedel PERMETER 25 DN (80-300) Bet.4 reg='009-DOP-2018-06-04' parser=None
     Schiedel PERMETER 25 DN (80-700) Bet.5 reg='009-DOP-2018-06-04' parser=None
     Schiedel PERMETER 25 DN (80-300) Bet.6 reg='009-DOP-2018-06-04' parser=None
     Schiedel PERMETER 25 DN (80-300) Bet.7 reg='009-DOP-2018-06-04' parser=None

RESULTAT: 3 FEL
```

Jamforelse mot spec:
- Permeter 25 felet `obligatoriska falt saknas i verifierade` -> **borta** (0 Permeter 25-rader; de 2 kvarvarande ar NVI, redan kanda sedan 490b).
- SMOOTH AIR omvardera -> kvarstar medvetet (omvardera_status.py ej kord, Max beslut session 490b).
- NVI DoP-nr-format -> kvarstar (parser accepterar inte `DOPSE-...`); ocksa NVI `rokror_diameter_mm` kvarstar (DoP anger inte innerdiameter, redan kand).
- VARNING 7 Permeter 25 DoP-nr `009-DOP-2018-06-04` parser=None -> kvarstar oforandrat (status-andring ror inte DoP-nr-format).

`omvardera_status.py` **inte** korad (per spec: "KOR INTE omvardera_status.py").

Nyckelord: kandidat.

## XX — avslut
Status: OK.

`docs/ref/rokror_dop_tackning.md` fick raden:
```
Andrat 2026-11-11 (session 490c): Permeter 25 Bet.1-4/6/7 kandidat (rokror_diameter_mm saknas, DoP anger DN 80-300), Max B-490c
```

STATUS.md: ny rubrik `## Session 490c (2026-11-11) — Permeter 25 som kandidat` overst, `Senast uppdaterad: 2026-11-11 (session 490c)`, aldsta sessionen (488) flyttad till `docs/status_arkiv.md` overst. Storlek STATUS.md: 16139 B (< 20000). `test_docs_storlek` passerar.

Commit + push, spegla_docs, granska — se slutraderna.

Nyckelord: granska.

## Forslag

- `kontrollera_integritet.py` saknar en explicit regel som lyfter `NVI 3000 T450` + `Combi` ur FEL-kategorin om NVI:s DoP uttryckligen inte anger innerdiameter (samma logik som Permeter 25). I dag loses detta genom att satta `kandidat`; overvag en jsonb-flagga `dop_saknar_innerdiameter: true` som `kontrollera_integritet.py` respekterar medan statusen fortfarande ar `verifierad`. Skulle minska antalet medvetna `kandidat`-rader i produktregistret.
- `omvardera_status.py` tycker fortfarande att 6 SMOOTH AIR borde vara verifierad; samma underliggande problem som 490b beskrev (heuristiken respekterar inte `kandidat` nar ingen DoP-rad finns i dokument-tabellen).

## Fallna kommandon (ur granskningen)
```
- 2026-11-11T09:24:21Z  exit=1
  cmd: ls scripts/skriv_rokror_392.py scripts/satt_kandidat_490c.py
  sista: scripts/skriv_rokror_392.py
  (forvantat: skriptet fanns inte an; parallellt ls bekraftade att mallen fanns men 490c inte)
- 2026-11-11T09:29:09Z  exit=1
  cmd: python3 scripts/kontrollera_integritet.py
  sista: RESULTAT: 3 FEL
  (forvantat: 3 FEL som rapporterats under XW — 2 NVI rokror_diameter_mm + 6 SMOOTH AIR omvardera + NVI DoP-nr-format)
- 2026-11-11T09:34:05Z  exit=1
  cmd: ls scripts/spegla_docs.py scripts/granska.py
  sista: RESULTAT: 3 FEL
  (forvantat: background-task bgjkxsjxr (parallell duplicat-korning av kontrollera_integritet.py) avslutades med samma exit 1 vid denna tidpunkt; sista-raden i k.log kommer darifran, inte fran ls-kommandot som gav exit 0)
```

## HEAD
HEAD lokalt = `150a86c597d4065e2a482e2d2067e0ea93b78f5b`
origin/main = `150a86c597d4065e2a482e2d2067e0ea93b78f5b`
VPS = ej kontrollerad.
