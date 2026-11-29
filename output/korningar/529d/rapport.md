# Session 529d — avslutsrapport

## AED — skriptrattning
Status: OK

ko/530 har KLAR. git pull --ff-only: Already up to date. HEAD = origin/main.

```
Already up to date.
---
661d711c421429ad272c63f2a44b860c4efb2678
---
661d711c421429ad272c63f2a44b860c4efb2678
```

scripts/yttermatt_529.py: nytt argument --session (default '529b'). KO_DIR och OUT_DIR byggs via `_paths(session)`. --apply godtar `output/ko/<session>/DEPLOY_GODKAND` eller `DEPLOY_GODKAND.anvand` via `_godkannande_finns(ko_dir)`. --aterstall tar valfri filvag (nargs='?'). Samma 2 id, samma varden.

Nyckelord: --session

Ny test `tests/test_yttermatt_529_skript.py` med 4 fall:

```
tests/test_yttermatt_529_skript.py::test_apply_utan_godkannande_ger_fel PASSED [ 25%]
tests/test_yttermatt_529_skript.py::test_apply_med_anvand_godtas PASSED  [ 50%]
tests/test_yttermatt_529_skript.py::test_session_styr_mappen PASSED      [ 75%]
tests/test_yttermatt_529_skript.py::test_apply_med_vanlig_godkand_godtas PASSED [100%]

============================== 4 passed in 0.17s ===============================
```

Commit + push:

```
[main e78c6f4] 529d: yttermatt_529 tar --session och godtar .anvand-flaggan
 2 files changed, 143 insertions(+), 21 deletions(-)
 create mode 100644 tests/test_yttermatt_529_skript.py
   661d711..e78c6f4  main -> main
```

## AEE — data
Status: OK

Steg 1: dry-run mot Neon. `diff` mot `output/korningar/529b/plan.md` tom — exakt samma 2 id och varden.

```
SUMMA rader = 2
dry-run klar. anvand --apply --bekrafta 2 (kraver DEPLOY_GODKAND)
```

Steg 2: apply.

```
SUMMA rader = 2
skrivna=2
```

Steg 3: SELECT for de 2 id:na.

```
---
id=539c9621-f2f1-4fa0-87b1-55e6e6ac654c
varumarke=NVI
modell=NVI 2000 T450 Combi
yttermatt_bredd_m=0.265
yttermatt_form=rund
yttermatt_djup_m=0.265
kalla_falt.yttermatt_bredd_m exists=True
---
id=5d2268ef-2d06-467a-b86d-269decc8b6a1
varumarke=NVI
modell=NVI 3000
yttermatt_bredd_m=0.224
yttermatt_form=rund
yttermatt_djup_m=0.224
kalla_falt.yttermatt_bredd_m exists=True
---
count skorsten med yttermatt_bredd_m: 2
```

Ovriga falt oforandrade mot `output/korningar/529b/fore.json`:

```
OK: ovriga falt oforandrade
```

Steg 4: lokal server KUNDFLODE=1 startad, `/api/produkter/skorsten/modeller?varumarke=NVI`.

```
NVI 3000 yttermatt_bredd_m = 0.224
NVI 3000 yttermatt_form = rund
```

Servern stoppad.

Nyckelord: yttermatt_bredd_m

## AEF — avslut
Status: OK

Rapporten skriven till `output/korningar/529d/rapport.md`.

Nyckelord: granska

## Forslag
- STATUS.md bor uppdateras med session 529d. Gors i separat docs-commit enligt rutin.

## HEAD
HEAD lokalt: e78c6f4f23c206b8d5cb3950e181e4c2377ebdcf
origin/main: e78c6f4f23c206b8d5cb3950e181e4c2377ebdcf
VPS: ej kontrollerad
