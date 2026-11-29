# AVSLUTSRAPPORT — Session 332

## BM — kartläggning, rättning och tester

Nyckelord: BASLINJE. Status: OK.

Spec `output/spec/332_ingen_fraga_vid_yttervagg.md` 4550 bytes (korrekt).

Baslinje och HEAD:

```
Already on 'main'
Already up to date.
f6eb5e7105f7d17365629e26b78a312595e8fc6b
f6eb5e7105f7d17365629e26b78a312595e8fc6b
BASLINJE anvander HEAD f6eb5e7105f7d17365629e26b78a312595e8fc6b
BASLINJE OK
```

Reproduktion i Python (10 × 14 m rektangel, cx = 0,3 + d + D/2, rg = 180°):

```
    d_m       cx       rg   bak_ox        bak    vanster      hoger
   0.00    0.550    180.0    0.300      0.000      6.400      6.400
   0.10    0.650    180.0    0.400      0.100      6.400      6.400
   0.30    0.850    180.0    0.600      0.300      6.400      6.400
   0.50    1.050    180.0    0.800      0.500      6.400      6.400
   0.90    1.450    180.0    1.200      0.900      6.400      6.400
   1.20    1.750    180.0    1.500      1.200      6.400      6.400

Case: eldstadens centrum tvingat till inre polygon-granssen
Baksidans mittpunkt hamnar da 0,25 m utanfor inre polygon.
cx=0.3, bak_ox=0.050 (utanfor inre), stralavstand_m=None  (fore rattning)
                                     stralavstand_m=0.000 (efter rattning)
```

Fel bekräftat: `stralavstand_m` returnerade `None` när startpunkten lag utanför inre polygon → `d !== null && d <= 1.0` blev falskt → frågan ställdes felaktigt. Samma bugg i JS `eldStralavstand`.

Rättning:
- `startklart/rules/placering_zoner.py:81`: `stralavstand_m` kollar nu `poly.contains(Point(ox, oy))` och returnerar `0.0` om startpunkten ligger på eller utanför polygonen.
- `static/js/eldstad.js:1232`: `eldStralavstand` kollar `eldPtInInner(ox, oy)` och returnerar `0` om startpunkten är utanför inre polygonen.

Nya tester:

```
tests/test_ingen_fraga_vid_yttervagg_332.py::test_stralavstand_startpunkt_pa_inre_polygon_ger_noll PASSED
tests/test_ingen_fraga_vid_yttervagg_332.py::test_stralavstand_startpunkt_utanfor_inre_polygon_ger_noll PASSED
tests/test_ingen_fraga_vid_yttervagg_332.py::test_tre_avstand_invid_yttervaggen_ger_noll_bak PASSED
tests/test_ingen_fraga_vid_yttervagg_332.py::test_tre_avstand_vid_sidovagg_ger_noll_hoger PASSED
tests/test_ingen_fraga_vid_yttervagg_332.py::test_tre_avstand_i_horn_ger_noll_bak_och_vanster PASSED
tests/test_ingen_fraga_vid_yttervagg_332.py::test_tre_avstand_1_2m_fran_vagg_ger_fraga PASSED
tests/test_ingen_fraga_vid_yttervagg_332.py::test_tre_avstand_vriden_byggnad_invid_vagg_ger_noll PASSED
tests/test_ingen_fraga_vid_yttervagg_332.py::test_js_py_overens_invid_yttervagg PASSED
8 passed in 0.24s
```

Första körningen av backend-testerna hade tre felskrivna fall (vinkel/toleranser) — rättade. Fallet redovisas under Fallna kommandon.

```
tests/test_ingen_fraga_vid_yttervagg_ui_332.py::test_bakvagg_invid_yttervagg_ger_ingen_fraga PASSED
tests/test_ingen_fraga_vid_yttervagg_ui_332.py::test_bakvagg_0_9m_fran_yttervagg_ger_ingen_fraga PASSED
tests/test_ingen_fraga_vid_yttervagg_ui_332.py::test_bakvagg_1_2m_fran_yttervagg_ger_fraga PASSED
tests/test_ingen_fraga_vid_yttervagg_ui_332.py::test_sidovagg_invid_yttervagg_ger_ingen_fraga_hoger PASSED
tests/test_ingen_fraga_vid_yttervagg_ui_332.py::test_horn_tva_kanda_och_nasta_aktiv_utan_svar PASSED
tests/test_ingen_fraga_vid_yttervagg_ui_332.py::test_iphone_invid_vagg_inget_omrade_a PASSED
tests/test_ingen_fraga_vid_yttervagg_ui_332.py::test_iphone_0_5m_inget_omrade_a PASSED
tests/test_ingen_fraga_vid_yttervagg_ui_332.py::test_iphone_horn_tva_vaggar_kanda PASSED
8 passed in 103.00s
```

Hela berörda listan mot lokal server (KUNDFLODE=1):

```
76 passed, 5 warnings in 443.60s (0:07:23)
```

0 failed, 0 skipped.

Bilder 390×844 i `output/e2e_332/` (lästes med Read):
- `iphone_invid_vagg_0m.png`: grön ruta "Område A: yttervagg 0 cm — Mätt på ritningen", frågor bara för B (Vänster) och C (Höger). Ingen fråga om innervägg för område A. Materialvalet (Trä/Puts/sten/Vet ej) visas eftersom minst en känd yttervägg finns.
- `iphone_0_5m.png`: motsvarande, A-rutan visar "0 cm" (räknat från inre linjen, snappat).
- `iphone_horn.png`: både A (bak) och B (vänster) visas som kända väggar; bara C har frågan.

Fallna kommandon:

```
2026-10-30T13:56:04Z  exit=1  python3 /tmp/repro_332.py  (fel: ModuleNotFoundError, PYTHONPATH saknades)
2026-10-30T13:56:07Z  exit=1  python3 /tmp/repro_332.py  (samma orsak)
2026-10-30T13:56:10Z  exit=1  bash -c python3 /tmp/repro_332.py  (samma orsak)
2026-10-30T13:57:58Z  exit=1  ls output/e2e_332  (katalogen fanns inte an)
2026-10-30T13:58:22Z  exit=1  python3 -m pytest tests/test_ingen_fraga_vid_yttervagg_332.py -v  (3 av 8 fel innan tolerans/vinkel-rattning)
2026-10-30T14:13:25Z  exit=1  lsof -i:8000  (ingen traff pa porten, exit 1 ar normalt)
```

## BN — avslut

Nyckelord: granska. Status: OK.

- STATUS.md: session 332 överst, 329 flyttad till `docs/status_arkiv.md`. STATUS.md är 17699 bytes (< 20000). `test_docs_storlek` passerar (5 passed in 0.10s).
- Commit `fix(session332): ingen innervaggsfraga invid yttervagg` + push main:

```
[main 6d5a529] fix(session332): ingen innervaggsfraga invid yttervagg
 6 files changed, 341 insertions(+), 12 deletions(-)
 create mode 100644 tests/test_ingen_fraga_vid_yttervagg_332.py
 create mode 100644 tests/test_ingen_fraga_vid_yttervagg_ui_332.py
To https://github.com/MaxWallin/StartKlart.git
   f6eb5e7..6d5a529  main -> main
```

- `python3 scripts/spegla_docs.py` → `Speglat 36 filer till /Users/max/StartKlart/output/docs`.
- `bash scripts/server.sh stop` → `stoppad`; `lsof -i:8000` → exit 1 (port fri).
- `python3 scripts/granska.py --session 332 --bas f6eb5e7` → `SKREV /Users/max/StartKlart/output/granskning/332.md`.

```
6d5a52949c9240863e8bc8481d1f45de01dea5e7  HEAD lokalt
6d5a52949c9240863e8bc8481d1f45de01dea5e7  origin/main
```

VPS: ej kontrollerad.

## Förslag

1. **Visa 0-fallets måttsiffra i steg 3 även för sidovägg (B/C)** (nytta: tydligare för kund när eldstaden står invid en sidovägg; risk: liten) — testet `test_iphone_horn_tva_vaggar_kanda` bekräftar att etiketten visas, men "Mätt på ritningen" kan kompletteras med vilken vägg som är gavel/långsida.
2. **Rendera planritningens textrad även i 0-fallet med explicit text "invid vägg"** (nytta: lättare för handläggaren att läsa "bakom yttervägg 0 cm" som "invid"; risk: ingen) — ersätt "0 cm" med "invid vägg (uppmätt)".
3. **E2E-skript som jämför JS- och Python-beslut vid snapningsgränser** (nytta: fångar fler avvikelser; risk: liten) — kör alla kombinationer av d ∈ {0, 0.1, 0.3, 0.5, 0.9, 1.0, 1.1} × riktningar och säkerställer binärt lika "ingen fråga/fråga".
