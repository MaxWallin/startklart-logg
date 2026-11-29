# Session 517 — Kartlaggning NVI 3000-namn

HEAD vid start = origin/main = `c51d8c95a288f90fa3af515494d533cb047902a9`.

## ACJ — Combi och namn i registret

### Produkt-rader (Neon, SELECT)

| id | modell | typ | status | rokror_diameter_mm | dop_nummer | specs.typbeteckning | flaggor |
|----|--------|-----|--------|---------------------|------------|---------------------|---------|
| 5d2268ef-2d06-467a-b86d-269decc8b6a1 | `NVI 3000 T450` | skorsten | verifierad | 125 | DOPSE-T450-CPR-265403 | NVI 3000 | (ingen) |
| d9236cd2-7653-43ee-a8f5-d73ff740532b | `NVI 3000 T450 Combi` | skorsten | verifierad | 125 | DOPSE-T450-CPR-265403 | NVI 3000 | `samma_dop_nr_som_nvi3000_t450` |

- `kalla`: `nvi_dop_file_119.pdf s.1` (NVI 3000 T450) respektive `nvi_dop_file_117.pdf s.1` (Combi).
- `verifierad_av`: `Claude session 489 / Max 2026-11-11` for bada.
- `en_standard`: `EN 1856-1:2009` for bada.
- `tillverkare`: `Naldens Varmeindustri AB` (med UTF-8 omljud i DB).
- `specs.produktbeteckning`: `['T450-N1-D-Vm-L50080-G50']` for bada.
- `specs.max_skorstenslangd_m`: `10` for bada.

### Dokument-rader (Neon, SELECT)

| modell | dokument-id | doktyp | sha256 (12 tkn) | filstorlek | kalla_url | storage_key |
|--------|-------------|--------|------------------|-----------|-----------|-------------|
| NVI 3000 T450 | d32687ce-9466-478f-9082-5ede8fa034ee | dop | `106d66392c64` | 114247 | https://www.nvi.se/files/general/file/119 | `dop/106d66392c643429812942303a657ddc44d2d9d958f2fd7071a9e60695de43a6.pdf` |
| NVI 3000 T450 Combi | 3fccaff0-8c92-4ca5-a30f-dc76b48bc5f1 | dop | `aebf97b99546` | 113722 | https://www.nvi.se/files/general/file/117 | `dop/aebf97b99546661e89f8d51e2224396d63acc9ee9711638b78edde3d92aae0d6.pdf` |

### Ar Combi samma dokument som T450?

Nej. Tva olika PDF-filer hos NVI (file/117 vs file/119), olika sha256, olika storlek.

Rubriker enligt dokumenten sjalva:

- **file/119**: `PRESTANDADEKLARATION NVI 3000`, `Nr: DOPSE-T450-CPR-265403`, bojtabell 15/30/45/90 grader.
- **file/117**: `PRESTANDADEKLARATION NVI 3000 Combi`, `Nr: DOPSE-T450-CPR-265403`, bojtabell endast 45 grader.

Bada har samma `Produkttypens identifikationskod` (`NVI3000: T450 - N1 - D - Vm - L50080 - G50`) och samma `Nr` (`DOPSE-T450-CPR-265403`). Dokumenten ar dock olika och bada har rubrik som skiljer varianterna.

### nvi.se — finns produktsida for 'NVI 3000 Combi'?

- https://www.nvi.se/page/skorstenar listar `NVI 3000`, `NVI 2000`, `NVI 2000 Combi`, `NVI 2000 Bastu` men nämner INTE `NVI 3000 Combi`.
- https://www.nvi.se/nvi-3000 → 404.
- https://www.nvi.se/sok?q=NVI+3000+Combi → 404; inga träffar.
- Sortimentskatalogen (adobe.com/view/c7824c89-...) ar linkad men inte oppnad (ligger utanfor nvi.se och ar inte del av uppgiften).

### Slutsats

Alternativ (1) delvis: Combi ar en egen NVI 3000-variant med egen DoP-PDF hos NVI (file/117, egen rubrik 'PRESTANDADEKLARATION NVI 3000 Combi'). Men NVI:s egen produktoversiktssida listar den inte separat — oklart om varianten ar aktiv eller en parallell publikation. Flaggan `samma_dop_nr_som_nvi3000_t450` i registret ar korrekt: samma DoP-nummer, men olika dokument.

## ACK — var namnet anvands + forslag (UPDATE)

### Grep efter 'NVI 3000 T450' (kod, tester, data, docs; ej output/)

**Inget trafff i `startklart/`, `static/` eller `data/`.** Namnet finns inte hardkodat i produktionskod eller webbfrontend.

Traff i `scripts/`:
- `scripts/satt_kandidat_490c.py:5,35,36,38` — modell-lista for satt-kandidat (dryrun 490d).
- `scripts/e2e_512b_nvi_dop.py:3,36` — e2e-testskript, `_NVI_MODELLER = ('NVI 3000 T450', 'NVI 3000 T450 Combi')`.
- `scripts/skriv_dop_489.py:177,194` — modellnamn i skrivskript for DoP (dryrun 489).
- `scripts/nvi_diameter_490e.py:3,20,64` — `MODELLER = ['NVI 3000 T450', 'NVI 3000 T450 Combi']` (diameter-skrivning 490f).
- `scripts/session512b_select_nvi.py` — inget hardkodat namn (grep-fri).

Traff i `tests/`:
- `tests/test_satt_kandidat_490c.py:177-178, 192` — forvantar `'NVI 3000 T450'` och `'NVI 3000 T450 Combi'` som modellnamn.
- `tests/test_nvi_diameter_490e.py:21, 32, 68` — forvantar bada modellnamn.
- `tests/test_skriv_dop_489.py:22, 39, 144, 147-148` — forvantar bada namn (inkl. `kandidat_modeller=['NVI 3000 T450 Combi']`).
- `tests/test_skorstenar_ofiltrerade_500.py:11, 14, 166-167, 338-339, 353-354, 363-364, 370, 375` — forvantar `'NVI 3000 T450'` och `'NVI 3000 T450 Combi'` i skorstenslistan.
- `tests/test_skorstenslista_ofiltrerad_512.py:4, 8, 77-78, 83, 86, 102, 187, 192` — forvantar bada namn i skorstenslistan och i Playwright-snippet (option.textContent === 'NVI 3000 T450').

Traff i `docs/`:
- `docs/status_arkiv.md`: historik (rader 8, 47, 48, 120, 135, 137, 138, 192, 213, 215, 216, 221, 223, 233, 255, 258) — enbart loggning, inte lastbarande.
- `docs/ref/rokror_dop_tackning.md:64-65` — historik, inte lastbarande.
- `STATUS.md:50` — historik.

### Hur bildas visningsnamnet i listan?

Kalla: `startklart/routes/produkter.py:170-187` `GET /skorsten/modeller`.

1. SELECT lasar `p.modell` fran tabellen `produkt`.
2. `_bygg_skorsten_post(row, row['modell'], False)` (`produkter.py:94-121, 183`) satter `visningsnamn = row['modell']` och `ce_modell = row['modell']`.
3. Aliasrad kan laggas till for varje `specs.soknamn` (`produkter.py:184-185`) men alias skickas inte som canonical.
4. Frontend valjer `item.m.visningsnamn || item.m.modell` som option-text (`static/js/eldstad.js:3410, 3665`).

Slutsats: visningsnamnet = `produkt.modell`. Ingen hardkodad strang, ingen sekundar kalla i specs. Att andra `produkt.modell` i Neon andrar visningen overallt (dropdown, bekraftelse, handlingar).

### Vilka handlingar och e2e-skript visar modellnamnet?

- Kundguiden, kontrollplanen och fasadritningens not laser ur aktuellt skorsten-objekt (fran API-svaret) och visar `modell`/`visningsnamn` darifran. Generators i `startklart/generators/` hardkodar inget `'NVI 3000 T450'` (grep tomt).
- Mejlet (`startklart/mejl/upload.py`): gick inte via namnstrang — ingen traff pa `NVI 3000 T450`.
- E2E-skript som skriver ut namnet: `scripts/e2e_512b_nvi_dop.py`, `scripts/nvi_diameter_490e.py`.

### Forslag till datasession 518 (UPDATE-dryrun, format som 490e)

Ingen andring gors nu. Nedan ar dryrun-forslag:

Dryrun-fil: `output/data/dryrun_518_nvi_namn.md` (foreslaget filnamn). Fore/efter per kolumn + `output/data/fore_518_nvi_namn.json` for aterstallning.

```sql
-- NVI 3000 T450  ->  NVI 3000
UPDATE produkt
   SET modell = 'NVI 3000'
 WHERE id = '5d2268ef-2d06-467a-b86d-269decc8b6a1'
   AND modell = 'NVI 3000 T450';

-- NVI 3000 T450 Combi  ->  NVI 3000 Combi   (foljer-med-regel; se not nedan)
UPDATE produkt
   SET modell = 'NVI 3000 Combi'
 WHERE id = 'd9236cd2-7653-43ee-a8f5-d73ff740532b'
   AND modell = 'NVI 3000 T450 Combi';
```

Forvantat antal rader: 2 (`--apply --bekrafta 2`).

Not: enligt ACJ ar Combi en egen DoP-variant (`PRESTANDADEKLARATION NVI 3000 Combi`). Ren spegling av DoP-rubriken ger `NVI 3000 Combi`. Om Max vill behalla bara NVI 3000 T450 → `NVI 3000` och lamna `NVI 3000 T450 Combi` orord, kor bara forsta UPDATE.

### Tester som maste byta forvantat namn (exakta filnamn och rader)

| Fil | Rader | Fore | Efter |
|-----|-------|------|-------|
| `tests/test_satt_kandidat_490c.py` | 177, 192 | `'NVI 3000 T450'` | `'NVI 3000'` |
| `tests/test_satt_kandidat_490c.py` | 178, 192 | `'NVI 3000 T450 Combi'` | `'NVI 3000 Combi'` |
| `tests/test_nvi_diameter_490e.py` | 21, 68 | `'NVI 3000 T450'` | `'NVI 3000'` |
| `tests/test_nvi_diameter_490e.py` | 32, 68 | `'NVI 3000 T450 Combi'` | `'NVI 3000 Combi'` |
| `tests/test_skriv_dop_489.py` | 22, 147 | `'NVI 3000 T450'` | `'NVI 3000'` |
| `tests/test_skriv_dop_489.py` | 39, 144, 148 | `'NVI 3000 T450 Combi'` | `'NVI 3000 Combi'` |
| `tests/test_skorstenar_ofiltrerade_500.py` | 11, 14, 166, 338, 353, 363, 370, 375 | `'NVI 3000 T450'` | `'NVI 3000'` |
| `tests/test_skorstenar_ofiltrerade_500.py` | 11, 14, 167, 339, 354, 364 | `'NVI 3000 T450 Combi'` | `'NVI 3000 Combi'` |
| `tests/test_skorstenslista_ofiltrerad_512.py` | 4, 8, 77, 86, 102, 187, 192 | `'NVI 3000 T450'` | `'NVI 3000'` |
| `tests/test_skorstenslista_ofiltrerad_512.py` | 4, 8, 78, 86, 102 | `'NVI 3000 T450 Combi'` | `'NVI 3000 Combi'` |

Skript som ocksa behover byta (styr dryrun/e2e och far inte driva igen med gammalt namn):

- `scripts/satt_kandidat_490c.py:35-38`
- `scripts/e2e_512b_nvi_dop.py:3, 36`
- `scripts/skriv_dop_489.py:177, 194`
- `scripts/nvi_diameter_490e.py:3, 20, 64`

`docs/status_arkiv.md`, `docs/ref/rokror_dop_tackning.md` och `STATUS.md` ar historik — lamnas orord.

### Combi-koppling

Enligt ACJ ar Combi en egen variant med egen DoP. Namnbyte bor synkronisera: om `T450` strips fran T450-raden ska `T450` ocksa strippas fran Combi-raden for konsekvens, och tester ovan bytter bada.
