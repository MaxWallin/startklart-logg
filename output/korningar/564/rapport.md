# Session 564 - Natt 2026-11-19: DoP-format i skript + e2e_prod --befintlig-hojd + forslag Playwright-fas

Spec: `output/spec/564_natt_dop_format_e2e_hojd.md` (4402 bytes, verifierad).
Gren: `natt/2026-11-19` (skapad fran main cfa28be).

Loggkrav: ja. Nyckelordskrav: ja. Granskningskrav: ja.

## AKD - Gren

Status: OK. Nyckelord: natt/2026-11-19.

git status fore (ren):
```
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

git checkout main + pull:
```
Already on 'main'
Your branch is up to date with 'origin/main'.
Already up to date.
cfa28be378ec05e316be87bef735aaa30edb4bb9
```

HEAD main fore gren: `cfa28be378ec05e316be87bef735aaa30edb4bb9` (forvantat cfa28be eller senare, OK).

git checkout -b natt/2026-11-19 + push -u:
```
Switched to a new branch 'natt/2026-11-19'
remote:
remote: Create a pull request for 'natt/2026-11-19' on GitHub by visiting:
remote:      https://github.com/MaxWallin/StartKlart/pull/new/natt/2026-11-19
remote:
To https://github.com/MaxWallin/StartKlart.git
 * [new branch]      natt/2026-11-19 -> natt/2026-11-19
branch 'natt/2026-11-19' set up to track 'origin/natt/2026-11-19'.
natt/2026-11-19
```

git branch --show-current (pa natt-grenen): `natt/2026-11-19`.

## AKE - DoP-nummerformat i skripten (verktyg)

Status: OK (ingen kodandring; forslag redovisas). Nyckelord: DOPSE.

### Kartlagning

Skript som anvander DoP-parsern:
```
scripts/kontrollera_integritet.py:493:    from startklart.dop.parser import las_alla_dop_nummer
scripts/backfill_dop_nummer.py:26:from startklart.dop.parser import las_alla_dop_nummer
scripts/satt_varden_fran_modell.py:21:    from startklart.dop.parser import las_alla_dop_nummer
```

Funktion: `las_alla_dop_nummer(text)` i `startklart/dop/parser.py:729`. Monstren:
- `_RE_FMT_A` (rad 136): `^\s*(?:Nr\.?|No\.?|DoP)\s+(...)\s+CPR-(\d{8}|\d{6})...` -> ger t.ex. `C810-CPR-251015`.
- `_RE_FMT_B` (rad 144): `(?:Nr\.?)\s+CPR-([A-Za-z0-9][A-Za-z0-9\-]{0,29})-(\d{8})` -> ger t.ex. `CPR-xxxx-NNNNNNNN`.
- `_RE_FMT_C` (rad 150): `SE\s*-\s*DOP\s+(\d{4})\s*/\s*(\d)\.(\d)` -> ger t.ex. `SE-DOP 1856/1.0`.
- `_RE_FMT_D` (rad 156): `(\d{3}/[A-Za-z])-DOP-(\d{4}-\d{2}-\d{2})` -> ger t.ex. `030/b-DOP-2024-03-25`.

Importorer i startklart/ (inte bara scripts/):
```
startklart//dop/katalog.py:188:        from startklart.dop.browser import hamta_katalog_browser
startklart//rules/dop_val.py:99:        from ..dop.parser import parse_dop
startklart//routes/admin.py:19:from ..dop.parser import finn_serie as _finn_serie, _dela_modeller as _dela_modell_split
```

Modulen `startklart.dop.parser` importeras alltsa av startklart/rules/dop_val.py och startklart/routes/admin.py. Enligt spec AKE.2 ska parsern INTE andras nar den importeras av startklart/. Ingen kodandring i natt.

### Varningsrad fran output/korningar/561c/rapport.md (rad 304-307):
```
`python3 scripts/kontrollera_integritet.py` (AVVIKELSE: 3 FEL / 7 pre-existing Bet.-DoP-raden utan giltigt format - Schiedel PERMETER 25, redan kant som orort fore 561c):
     Schiedel PERMETER 25 DN (80-300) Bet.1 reg='009-DOP-2018-06-04' parser=None
```

### Faktiska DoP-nummer i registret som inte matchar nagot av _RE_FMT_A..D

Ur 561c-rapporten: `009-DOP-2018-06-04` (Schiedel PERMETER 25 Bet.1-7). Monster: `NNN-DOP-YYYY-MM-DD` (saknar `/X`-prefix som _RE_FMT_D kraver).

Ytterligare format som backlog prio 3 (2026-11-11) namner: `DOPSE-...` (NVI). I kodbasen finns `DOPSE-T450-CPR-265403` (NVI 3000 T450) pa flera stallen:
```
scripts/skriv_dop_489.py:154:    'dop_nummer': 'DOPSE-T450-CPR-265403',
tests/test_nvi_diameter_490e.py:25,36:           'dop_nummer': 'DOPSE-T450-CPR-265403',
tests/test_skorstenar_ofiltrerade_500.py:373:                     'dop_nummer': 'DOPSE-T450-CPR-265403',
tests/test_skriv_dop_489.py:26,40:    assert r['specs']['dop_nummer'] == 'DOPSE-T450-CPR-265403'
```

Monstret `DOPSE-<klass>-CPR-<6-8 siffror>` passar inte heller _RE_FMT_A..D:
- _RE_FMT_A kraver ledande `Nr/No/DoP` + mellanslag, inte lampligt for `DOPSE-...`-tecknet som inleder strangen.
- _RE_FMT_B kraver `Nr CPR-...` men DOPSE-formatet har `DOPSE` fore `CPR`.

### Beslut och forslag

Parsern ligger i startklart/. INGA andringar i scripts/ eller startklart/ i natt 564. Tester tillagda i spec var villkorade pa att parsern andras - de skapas inte.

Forslag till Max (ej applicerat):
1. Lagg till ett femte monster _RE_FMT_E i `startklart/dop/parser.py`:
   ```python
   _RE_FMT_E = re.compile(
       r'(?:(?<=\s)|^)(\d{3})-DOP-(\d{4}-\d{2}-\d{2})(?=\s|$)',
   )
   ```
   Funktion `_match_fmt_e(line)` returnerar `m.group(1) + '-DOP-' + m.group(2)` (t.ex. `009-DOP-2018-06-04`). Laggs till i tuplen i `las_alla_dop_nummer:738`.
2. Lagg till ett sjatte monster _RE_FMT_F:
   ```python
   _RE_FMT_F = re.compile(
       r'(?:(?<=\s)|^)(DOPSE-[A-Z0-9]+-CPR-\d{6,8})(?=\s|$)',
   )
   ```
   Funktion `_match_fmt_f(line)` returnerar `m.group(1)` (t.ex. `DOPSE-T450-CPR-265403`).
3. Nya testfiler: tests/test_dop_format_564.py med dessa tva giltiga strangar plus minst tva ogiltiga (`''`, `abc`).
4. Kora `kontroll_parser_vs_register` efter andringen for att se att de 7 Schiedel-raderna gar fran FEL till OK.

Ingen Neon-SELECT kordes i natt (allt verifierat ur lokala kallor och 561c-rapporten).

Nytt test tests/test_dop_format_564.py: EJ KORD (parsern andras inte).

## AKF - scripts/e2e_prod.py --befintlig-hojd (verktyg)

Status: OK. Nyckelord: --befintlig-hojd.

### Kartlagning

grep -n -E 'befintlig|argparse|add_argument' scripts/e2e_prod.py (fore andring):
```
4:import argparse
211:                   rokkanal='befintlig', fasad=None, steg4_ut=None,
554:    p = argparse.ArgumentParser()
555:    p.add_argument('--bas', required=True, help='bas-adress, t.ex. https://startklart.ai')
556:    p.add_argument('--kommun', required=True, help='kommunkod, t.ex. 0115')
557:    p.add_argument('--trakt', default=None,
559:    p.add_argument('--block', default=None,
561:    p.add_argument('--enhet', default=None)
562:    p.add_argument('--ut', required=True, help='utmapp')
563:    p.add_argument('--rokkanal', choices=('befintlig', 'invandig', 'utanpaliggande'),
564:                   default='befintlig', help='valj rokkanal; default befintlig')
565:    p.add_argument('--takform', default=None,
567:    p.add_argument('--vagghojd', default=None,
569:    p.add_argument('--taklutning', default=None,
571:    p.add_argument('--skorsten-over-nock', default=None,
573:    p.add_argument('--konstruktion', default='betongplatta',
576:    p.add_argument('--forbranningsluft', default='rumsluft',
579:    p.add_argument('--innervagg-ja',
581:    p.add_argument('--innervagg-brannbar', default='ja',
583:    p.add_argument('--skicka', action='store_true',
```
Ingen tidigare flagga fyllde `befintlig_skorsten_hojd_over_tak_m`.

### Selektor ur static/

grep i static/:
```
static//js/eldstad.js:2366:      if (_bh && _bh.value) fd.append('befintlig_skorsten_hojd_over_tak_m', _bh.value);
static//js/eldstad.js:2912:    if (bh && bh.value) fd.append('befintlig_skorsten_hojd_over_tak_m', bh.value);
```

Faltet lases ur `#eld-befintlig-hojd-m` (text, meter, svensk komma). Wrap-div `#eld-befintlig-hojd-wrap` visas av `_eldFasadVisaBefintligFalt` nar rokkanal=befintlig (static/js/eldstad.js:2731-2746).

### Andring

Tre tillagg i scripts/e2e_prod.py:
1. `_fyll_fasad_steg4(... befintlig_hojd=None ...)` ny parameter; nar satt: `page.fill('#eld-befintlig-hojd-m', befintlig_hojd)`.
2. `p.add_argument('--befintlig-hojd', default=None, help='...')` ny flagga.
3. `fasad_args['befintlig_hojd'] = args.befintlig_hojd`.

Utan flagga: beteendet oforandrat (ingen fyllning).

### Kontroll

`bash scripts/k.sh python3 -m py_compile scripts/e2e_prod.py`:
```
OK_COMPILE
```

`bash scripts/k.sh python3 scripts/e2e_prod.py --help` (utdrag):
```
                   [--skorsten-over-nock SKORSTEN_OVER_NOCK]
                   [--befintlig-hojd BEFINTLIG_HOJD]
...
  --befintlig-hojd BEFINTLIG_HOJD
                        fyll befintlig skorstens hojd over tak i meter (t.ex.
                        1,0); bara nar --rokkanal=befintlig
```

Ingen webblasare startades (bara --help). Ingen koring mot produktionen.

## AKG - Forslag: Playwright-fas i svit.sh

Status: OK. Nyckelord: svit_forslag.md.

scripts/svit.sh andrad: NEJ (per spec; deploy 562d kor sviten i morgon).

Forslag skrivet till `output/kartlaggning_564/svit_forslag.md`. Innehall:
- Idag: Fas A (parallell xdist -n 4 pa tests/ minus KF), Fas B1 (KF-filer minus samtidighet, parallell), Fas B2 (samtidighet seriellt).
- Forslag: ny Fas C seriell, filer `tests/test_steg3_355.py`, `tests/test_etiketter_overlapp_362.py`, `tests/test_fasad_forhandsvisning_463.py`, `tests/test_skorsten_nock_475.py`. Kors pa KUNDFLODE=1-servern efter fas B (samma servesession), server stoppas forst efter fas C.
- Exakt patch av svit.sh (ej applicerad) i `svit_forslag.md`: KF-filterloopen utokas med en PWC_FILER-loop; nytt `FAS_C_ARG` byggs analogt med `FAS_B_ARG`; nohup-blocket far ett fjarde argument `$FAS_C`; nytt kor_fas C (seriellt `-p no:xdist`); PC/FC/EC/SC summeras in i `SVIT RESULTAT` och STOPP-reglerna `ST > 10`, `FT > 0`, `ET > 0` galler oforandrat over summan.
- Tidsuppskattning ur output/kartlaggning_557/resultat.md (seriella median-tider per fil):
  - test_steg3_355.py 153 s
  - test_etiketter_overlapp_362.py 51 s
  - test_fasad_forhandsvisning_463.py 53 s
  - test_skorsten_nock_475.py 54 s
  - Summa fas C: ca 311 s + 20 s overhead = ca 5-6 min extra. Fas A blir snabbare nar 4 canvas-filer tas bort; netto ca 3-4 min mer per svit.
- Alternativ (xdist_group, timeouter, pytest-randomly) diskuteras men avradas; forslaget rekommenderar fas C.

## AKH - Avslut

Status: OK. Nyckelord: granska.

`bash scripts/k.sh python3 -m pytest tests/test_docs_storlek.py -q`:
```
.....                                                                    [100%]
5 passed in 0.13s
```

Commit (natt/2026-11-19):
```
[natt/2026-11-19 08b28f3] Natt: DoP-format + e2e_prod --befintlig-hojd (564)
 1 file changed, 8 insertions(+), 2 deletions(-)
```
(Committer-note om max@Maxs-MBP.lan ignorerad; ingen git config-andring.)

Push:
```
To https://github.com/MaxWallin/StartKlart.git
   cfa28be..08b28f3  natt/2026-11-19 -> natt/2026-11-19
```

granska.py:
```
SKREV /Users/max/StartKlart/output/granskning/564.md
```

Sammandrag av granska: GIT HEAD 08b28f38... Fallna kommandon: 3 (`grep PERMETER | head -30` exit 141 SIGPIPE, `ls` pa icke-existerande dir fore mkdir, `python3 scripts/granska.py` utan args). PRODUKTIONSKOMMANDON: inga. SAKERHET: inga. PYTEST: docs-storlek 5 passed. SKIPPADE: INGEN HEL SVIT (forvantat).

git checkout main + verifiering:
```
Switched to branch 'main'
Your branch is up to date with 'origin/main'.
main
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

## Forslag

1. **AKE-fortsattning (ny session):** utvidga `startklart/dop/parser.py` med _RE_FMT_E (`NNN-DOP-YYYY-MM-DD`) och _RE_FMT_F (`DOPSE-<klass>-CPR-<siffror>`). Skriv tester `tests/test_dop_format_564.py` + eventuellt uppdatering av `tests/test_dop_format_*.py` om nagot finns. Kor `scripts/kontrollera_integritet.py` for att se att Schiedel PERMETER 25 Bet.1-7 FEL forsvinner. Kraver spec och Maxs godkannande (parsern ar produktionskod).
2. **AKG-fortsattning (efter deploy 562d):** applicera patchen i `output/kartlaggning_564/svit_forslag.md` pa scripts/svit.sh. Kraver Maxs godkannande och minst en verifierad svitkorning pa natt-/verktygsgren.
3. **Tidsmatning:** en isolerad svitkorning efter fas C-infora som visar att fas A tar lagre tid an idag (mindre xdist-tryck) kan underbygga motiveringen.

## HEAD-redovisning

- HEAD natt/2026-11-19 (lokalt): `08b28f380723de8ef9f2c729f14830c9ea0d538b`
- origin/natt/2026-11-19: `08b28f380723de8ef9f2c729f14830c9ea0d538b`
- origin/main: `cfa28be378ec05e316be87bef735aaa30edb4bb9` (oforandrad; ingen merge, ingen commit pa main)
- git branch --show-current: `main` (arbetskopian pa main, ren)
- VPS: ej kontrollerad.

SAMLAT: OK
