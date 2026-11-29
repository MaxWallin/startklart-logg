# 529c — rapport

## ADZ — data

STOPP på steg 2 (apply blockerad av skriptet självt).

### Förberedelser
- Spec storlek:
```
    1655 /Users/max/StartKlart/output/spec/529c_yttermatt_data.md
```
- DEPLOY_GODKAND för 529c finns (99 bytes, Nov 14 10:45):
```
-rw-------@   1 max  staff     99 Nov 14 10:45 DEPLOY_GODKAND
```
- Git: branch main, HEAD = origin/main = 661d711c421429ad272c63f2a44b860c4efb2678.
```
main
661d711c421429ad272c63f2a44b860c4efb2678
From https://github.com/MaxWallin/StartKlart
 * branch            main       -> FETCH_HEAD
661d711c421429ad272c63f2a44b860c4efb2678
661d711c421429ad272c63f2a44b860c4efb2678
```
(Specen anger att 529b byggdes vid ae20323; 661d711 är senare, enbart docs-commits däremellan.)

### Steg 1 — dry-run
Kommando ur prompten kört. Nyckelord: yttermatt_bredd_m.
Utdata (kapad, exakt samma 2 id/värden som 529b/plan.md):
```
# yttermatt_529 plan

| nr | id | varumarke | modell | status | fore | efter |
|---|---|---|---|---|---|---|
| 1 | 5d2268ef-2d06-467a-b86d-269decc8b6a1 | NVI | NVI 3000 | verifierad | {"yttermatt_form": null, "yttermatt_bredd_m": null, "yttermatt_djup_m": null, "kalla_falt.yttermatt_bredd_m": null} | {"yttermatt_form": "rund", "yttermatt_bredd_m": 0.224, ...} |
| 2 | 539c9621-f2f1-4fa0-87b1-55e6e6ac654c | NVI | NVI 2000 T450 Combi | kandidat | {...null...} | {"yttermatt_form": "rund", "yttermatt_bredd_m": 0.265, ...} |

SUMMA rader = 2
dry-run klar. anvand --apply --bekrafta 2 (kraver DEPLOY_GODKAND)
```
Jämförelse med `output/korningar/529b/plan.md`: exakt samma 2 id (5d2268ef..., 539c9621...), samma varumärke/modell/status, samma före/efter-värden (0.224 resp 0.265, rund). Status: OK.

Ny plan skriven till `output/korningar/529c/plan.md`.

### Steg 2 — apply
Kommando ur prompten kört exakt en gång. Exit 1. Skriptet är hårdkodat till 529b-mappen:
```
FEL: output/ko/529b/DEPLOY_GODKAND saknas - --apply blockerad.
```
Kontroll i `scripts/yttermatt_529.py`:
```
21:KO_DIR = os.path.join(ROT, 'output', 'ko', '529b')
232:    if not os.path.exists(os.path.join(KO_DIR, 'DEPLOY_GODKAND')):
233:        print('FEL: output/ko/529b/DEPLOY_GODKAND saknas - --apply blockerad.')
```
`output/ko/529b/DEPLOY_GODKAND` finns inte längre (omdöpt till `DEPLOY_GODKAND.anvand` av 529b-sessionen). 529c:s godkännande ligger i `output/ko/529c/DEPLOY_GODKAND` men skriptet läser aldrig där.

Status: STOPP (skriptets DEPLOY_GODKAND-sökväg pekar på fel session).

### Steg 3 — SELECT-verifiering
EJ KÖRD (apply blev aldrig verkställd).

### Steg 4 — lokal server + /api/produkter/skorsten
EJ KÖRD (apply blev aldrig verkställd).

## AEA — avslut

Inga commits (inga git-tracked ändringar; `output/` ligger utanför). Rapporten skriven till `output/korningar/529c/rapport.md`.
Nyckelord: granska.
Status: OK.

## Förslag

- Gör `scripts/yttermatt_529.py` session-oberoende: ta session-id (`529b`, `529c`, …) via argparse eller läs den session som har aktuell `DEPLOY_GODKAND`. Alternativt uppdatera `KO_DIR`/`OUT_DIR` till `529c` i en liten kod-commit (kräver nytt Max-godkännande — Max 2026-11-14).
- Efter en sådan kod-commit räcker det att köra om `--apply --bekrafta 2` i en ny deploy-data-session. Dry-run har redan visat att de 2 raderna är exakt desamma som i 529b — ingen risk för avdrift.
- `output/ko/529b/DEPLOY_GODKAND.anvand` är rätt: den ska inte återanvändas. Lösningen ligger i skriptet, inte i att återställa filen.

## HEAD

- HEAD lokalt: 661d711c421429ad272c63f2a44b860c4efb2678
- origin/main: 661d711c421429ad272c63f2a44b860c4efb2678
- VPS: ej kontrollerad.
