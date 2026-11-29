# AVSLUTSRAPPORT session 490d — NVI 3000 T450 + Combi till status 'kandidat'

## XY — baslinje, skript, torrkorning
Status: OK.

Spec: `output/spec/490d_deploy_data_nvi_kandidat.md` (2368 B).

`output/ko/491/KLAR` finns:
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
888befcaea1b2c4ffeba605653e0edc06d673da5
888befcaea1b2c4ffeba605653e0edc06d673da5
```

SELECT skorsten/Premodul/Schiedel/NVI, 28 rader sparade i `output/korningar/490d/fore.json`:
```
ANTAL = 28
```

`scripts/satt_kandidat_490c.py` fick `--urval {permeter25,nvi}` (default `permeter25` oforandrat). `--urval nvi` har WHERE `varumarke='NVI' AND typ='skorsten' AND status='verifierad' AND modell = ANY('NVI 3000 T450', 'NVI 3000 T450 Combi')`. `--apply` kraver `--bekrafta 2` och exakt 2 traffar; en transaktion, rowcount 1 per rad. Sex nya testfall i `tests/test_satt_kandidat_490c.py` (permeter25-standard oforandrad, nvi-konstanter, skriv med/utan ratt bekrafta, antal<2 avbryts, rowcount 0 ger rollback). Tester (fran 10 fran 490c + 6 nya + 5 docs-tester = 21):
```
$ bash scripts/k.sh python3 -m pytest tests/test_satt_kandidat_490c.py tests/test_docs_storlek.py -v
...
21 passed in 0.32s
```

Dry-run `--urval nvi`:
```
$ bash scripts/k.sh python3 scripts/satt_kandidat_490c.py --dry-run --urval nvi
=== URVAL (2 NVI 3000 T450 + Combi -> kandidat) ===
  5d2268ef-2d06-467a-b86d-269decc8b6a1 | NVI 3000 T450 | FORE: verifierad | EFTER: kandidat
  d9236cd2-7653-43ee-a8f5-d73ff740532b | NVI 3000 T450 Combi | FORE: verifierad | EFTER: kandidat
SUMMA = 2
dry-run klar. inga db-andringar. (anvand --apply --bekrafta 2)
```

Forvantat 2 rader, fick 2. Nyckelord: BASLINJE.

## XZ — skrivning och kontroll
Status: OK.

Kommando (ordagrant, en gang):
```
$ bash scripts/k.sh python3 scripts/satt_kandidat_490c.py --urval nvi --apply --bekrafta 2
=== URVAL (2 NVI 3000 T450 + Combi -> kandidat) ===
  5d2268ef-2d06-467a-b86d-269decc8b6a1 | NVI 3000 T450 | FORE: verifierad | EFTER: kandidat
  d9236cd2-7653-43ee-a8f5-d73ff740532b | NVI 3000 T450 Combi | FORE: verifierad | EFTER: kandidat
SUMMA = 2
skrivna=2
```

SELECT efter (28 rader; de 2 NVI = kandidat; ovriga 26 diff 0 mot fore.json):
```
ANTAL = 28

=== NVI 3000 T450 + Combi (ska vara kandidat) ===
  NVI 3000 T450 | kandidat
  NVI 3000 T450 Combi | kandidat

=== DIFF: alla rader utom de 2 NVI ===
Antal rader diff mot fore (exkl 2 NVI): 0
```

`kontrollera_integritet.py` (2 FEL kvar — felet `obligatoriska falt saknas i verifierade` **helt borta**):
```
=== Integritetskontroll ===

Produkter i DB: 293
Dokument i DB: 296

OK : Alla produkter har minst ett dokument
OK : 296 dokumentrader — alla har R2-objekt
OK : 212 R2-objekt — alla har dokumentrad
OK : 296 dokument — sha256 stammer
OK : 278 verifierade produkter — alla obligatoriska falt finns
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

RESULTAT: 2 FEL
```

Jamforelse mot spec:
- NVI `rokror_diameter_mm saknas` felet -> **borta** (278 verifierade produkter OK, inga NVI i verifierade langre).
- SMOOTH AIR omvardera -> kvarstar medvetet (omvardera_status.py ej kord, Max beslut session 490b).
- NVI DoP-nr-format -> kvarstar (parser accepterar inte `DOPSE-...`; `rokror_diameter_mm`-frage ar nu adresserad genom status=kandidat).
- VARNING 7 Permeter 25 DoP-nr -> kvarstar oforandrat (status-andring ror inte DoP-nr-format).

`omvardera_status.py` **inte** korad (per spec: "KOR INTE omvardera_status.py").

Nyckelord: kandidat.

## YA — avslut
Status: OK.

`docs/ref/rokror_dop_tackning.md` fick raden:
```
Andrat 2026-11-11 (session 490d): NVI 3000 T450 + Combi kandidat (DoP anger ingen innerdiameter), Max B-490d
```

STATUS.md: ny rubrik `## Session 490d (2026-11-11) — NVI 3000 som kandidat` overst, `Senast uppdaterad: 2026-11-11 (session 490d)`, aldsta sessionen (490b) flyttad till `docs/status_arkiv.md` overst. Storlek STATUS.md: 16018 B (< 20000). `test_docs_storlek` passerar:
```
$ bash scripts/k.sh python3 -m pytest tests/test_docs_storlek.py -v
...
5 passed in 0.13s
```

Commit + push:
```
$ bash scripts/k.sh git commit -m "490d: NVI 3000 T450 + Combi till kandidat (2 rader)"
[main 55b0830] 490d: NVI 3000 T450 + Combi till kandidat (2 rader)
 5 files changed, 156 insertions(+), 37 deletions(-)
$ bash scripts/k.sh git push origin main
   888befc..55b0830  main -> main
```

`spegla_docs.py`:
```
Speglat 37 filer till /Users/max/StartKlart/output/docs
```

`granska.py --session 490d --bas 888befcaea1b2c4ffeba605653e0edc06d673da5`:
```
SKREV /Users/max/StartKlart/output/granskning/490d.md
```

Nyckelord: granska.

## Forslag

- `kontrollera_integritet.py` saknar en explicit regel som slapper undan NVI 3000 T450 + Combi ur FEL `obligatoriska falt saknas i verifierade` nar DoP:en uttryckligen inte anger innerdiameter (samma nu-blir-kandidat-situation som Permeter 25 Bet.1-4/6/7 och Bet.5). Dagens losning (satt `kandidat`) doljer bara felet; overvag en jsonb-flagga `dop_saknar_innerdiameter: true` som kontrollen respekterar medan statusen fortfarande ar `verifierad`.
- Efter Maxs mejl till NVI: om innerdiametern bekraftas (sannolikt 125 mm fran RISE-dokumentet), lagg till `rokror_diameter_mm` + `kalla_falt.rokror_diameter_mm = 'nvi_mejl_2026-11'` och flytta tillbaka till `verifierad` (parallellt med Permeter 25 Bet.1-4/6/7 nar Schiedel bekraftar sina diametrar).
- NVI DoP-nr-format `DOPSE-T450-CPR-265403` parsar fortfarande inte — orelaterat till status-andringen, kvarstar sedan 490b.

## HEAD
HEAD lokalt = `55b0830209de3e63b278b470d9e2444fd9e2e6ec`
origin/main = `55b0830209de3e63b278b470d9e2444fd9e2e6ec`
VPS = ej kontrollerad.
