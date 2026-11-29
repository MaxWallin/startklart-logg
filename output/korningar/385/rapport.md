# AVSLUTSRAPPORT — session 385

Spec `output/spec/385_rokror_contura_dryrun.md` (3441 B). Dagtidsession på main. Skriv skript och tester för Contura-150-mm-uppgiften, kör `--dry-run` mot Neon. Ingen UI-ändring, ingen svit, ingen deploy, inget mot produktion.

## IG — URVAL

`bash scripts/k.sh wc -c /Users/max/StartKlart/output/spec/385_rokror_contura_dryrun.md`:

```
    3441 /Users/max/StartKlart/output/spec/385_rokror_contura_dryrun.md
```

`bash scripts/k.sh git rev-parse HEAD`:

```
0cd1642d75012a568c984d4e9843fad411c8ed87
```

`bash scripts/k.sh python3 scripts/baslinje.py`:

```
BASLINJE anvander HEAD 0cd1642d75012a568c984d4e9843fad411c8ed87
BASLINJE OK
```

`bash scripts/k.sh git rev-parse origin/main`:

```
0cd1642d75012a568c984d4e9843fad411c8ed87
```

SELECT-skript `output/kartlaggning_385/urval.py` kör tre frågor mot Neon (filter: `varumarke='Contura' AND typ='eldstad' AND status='verifierad' AND NOT (specs ? 'dold')`). URVAL A = flagga `endast_ytterdiameter` och `specs->>'rokror_diameter_mm' = '150'`. URVAL B = `NOT (specs ? 'rokror_diameter_mm')` och `specs->>'stos_ytterdiameter_mm' = '150'`. URVAL C = negationen via `NOT COALESCE((A-villkoret) OR (B-villkoret), FALSE)` — `COALESCE(..., FALSE)` krävs annars tappas rader där `stos_ytterdiameter_mm` saknas (`NULL = '150'` är `NULL`, inte `FALSE`). Full utdata i `output/kartlaggning_385/urval_output.txt`.

Antal per urval + Contura med annat stösmått (ur körningen `bash scripts/k.sh python3 output/kartlaggning_385/urval.py`):

```
antal: 48
antal: 76
antal: 68
SUMMA A+B+C = 192
antal: 6
```

URVAL A, de tre första raderna (modell | id | en_standard | diam | stos | flaggor | kalla):

```
410 | 1ff2b407-1a13-4ad4-b8c2-6982baacc786 | EN 16510-2-1:2022 | diam= 150 | stos= 150 | flaggor= ['endast_ytterdiameter', 'flera_varden'] | kalla= anvisning
420 | aca4c098-6bfe-4da9-9b4b-5d74191429cf | EN 16510-2-1:2022 | diam= 150 | stos= 150 | flaggor= ['endast_ytterdiameter', 'flera_varden'] | kalla= anvisning
510 Style | af71c0eb-03d7-477a-ac54-0213a4a6d95e | EN 16510-2-1:2022 | diam= 150 | stos= 150 | flaggor= ['endast_ytterdiameter'] | kalla= anvisning
```

Contura-modeller med annat stösmått än 150 (ingår även i urval C):

```
210 | 2ab8c635-b924-4413-8553-4b53516520ef | EN 13240:2001 | diam= None | stos= 125 | flaggor= None | kalla= None
210 | e51fb73b-6eaf-4da4-a2ea-a20ad492b2d9 | EN 16510-2-1:2022 | diam= None | stos= 125 | flaggor= None | kalla= None
i10 | 966de140-fd8d-4d9f-89ca-40012af471da | EN 13229:2001 | diam= None | stos= 200 | flaggor= None | kalla= None
i20 | 7c874433-d15f-4fdc-8671-62ea741bc653 | EN 13229:2001 | diam= None | stos= 200 | flaggor= None | kalla= None
i5 | 2af7ab5a-084a-476d-af4f-429e1ea425cb | EN 13229:2001 | diam= None | stos= 125 | flaggor= None | kalla= None
i5 | 21129ae2-a568-4afe-bc86-baa2c12cfa7b | EN 16510-2-2:2022 | diam= None | stos= 125 | flaggor= None | kalla= None
```

Summan A+B+C = 192 matchar kartläggningens 192 verifierade Contura. URVAL. Status: OK.

## IH — dryrun

`scripts/skriv_rokror_384.py` (242 rader, ren ASCII, unicode-escape i docstring, enkla citattecken, inga kommentarer i try/except). `SQL_URVAL_A/B/C_COUNT` läser data; `UPDATE_A` (jsonb_set som tar bort `endast_ytterdiameter` ur `flaggor` och sätter `kalla_falt.rokror_diameter_mm = 'Contura 2026-11-04'`, WHERE kräver fortsatt rokror=150+flagga); `UPDATE_B` (sätter `rokror_diameter_mm = 150` + samma källa, WHERE kräver fortsatt rokror saknas + stos=150). Pure-pythonfunktioner `plocka_a/b/c` + `efter_a/b` gör logiken testbar utan Neon. `--dry-run` är standard; `--apply` kräver `--bekrafta N` där N = A+B, annars `sys.exit(1)`. En transaktion vid --apply, rowcount-kontroll per rad (rollback om `!= 1`).

`bash scripts/k.sh python3 -m pytest tests/test_skriv_rokror_384.py tests/test_docs_storlek.py -v` — slutraden:

```
============================== 18 passed in 0.25s ==============================
```

De 13 nya testerna (ingen Neon-kontakt):

```
tests/test_skriv_rokror_384.py::test_plocka_a_tar_bara_endast_ytterdiameter_och_150 PASSED [  5%]
tests/test_skriv_rokror_384.py::test_plocka_b_tar_bara_utan_rokror_och_stos_150 PASSED [ 11%]
tests/test_skriv_rokror_384.py::test_plocka_c_ar_resten_av_contura_verifierad_eldstad PASSED [ 16%]
tests/test_skriv_rokror_384.py::test_summan_av_a_b_c_tacker_allt_kvalificerat PASSED [ 22%]
tests/test_skriv_rokror_384.py::test_efter_a_tar_bort_bara_endast_ytterdiameter_och_satter_kalla PASSED [ 27%]
tests/test_skriv_rokror_384.py::test_efter_b_satter_diameter_och_kalla_utan_att_rora_flaggor PASSED [ 33%]
tests/test_skriv_rokror_384.py::test_skriv_utan_bekrafta_avbryter PASSED [ 38%]
tests/test_skriv_rokror_384.py::test_skriv_med_fel_bekrafta_avbryter PASSED [ 44%]
tests/test_skriv_rokror_384.py::test_skriv_ratt_bekrafta_korer_update_a_och_b_i_en_transaktion PASSED [ 50%]
tests/test_skriv_rokror_384.py::test_skriv_rowcount_noll_rullar_tillbaka PASSED [ 55%]
tests/test_skriv_rokror_384.py::test_update_a_sql_tar_bort_flagga_och_satter_kalla PASSED [ 61%]
tests/test_skriv_rokror_384.py::test_update_b_sql_satter_diameter_och_kalla PASSED [ 66%]
tests/test_skriv_rokror_384.py::test_kalla_text_ar_contura_2026_11_04 PASSED [ 72%]
```

`python3 scripts/skriv_rokror_384.py --dry-run` mot Neon (full utdata 136 rader i `output/korningar/385/dryrun_output.txt`). Topp (via `bash scripts/k.sh head -5 output/korningar/385/dryrun_output.txt`):

```
=== URVAL A (flagga bort + kalla satts, varde 150 orort) (48 rader) ===
  1ff2b407-1a13-4ad4-b8c2-6982baacc786 | 410 | FORE: diam=150 flaggor=['endast_ytterdiameter', 'flera_varden'] kalla=anvisning | EFTER: diam=150 flaggor=['flera_varden'] kalla=Contura 2026-11-04
  aca4c098-6bfe-4da9-9b4b-5d74191429cf | 420 | FORE: diam=150 flaggor=['endast_ytterdiameter', 'flera_varden'] kalla=anvisning | EFTER: diam=150 flaggor=['flera_varden'] kalla=Contura 2026-11-04
  af71c0eb-03d7-477a-ac54-0213a4a6d95e | 510 Style | FORE: diam=150 flaggor=['endast_ytterdiameter'] kalla=anvisning | EFTER: diam=150 flaggor=[] kalla=Contura 2026-11-04
  419aaa14-a13f-483a-9ae1-34d922d64019 | 520 Style | FORE: diam=150 flaggor=['endast_ytterdiameter'] kalla=anvisning | EFTER: diam=150 flaggor=[] kalla=Contura 2026-11-04
```

Botten av dryrun (via `bash scripts/k.sh tail -8 output/korningar/385/dryrun_output.txt`):

```
SUMMA A+B+C = 192
dry-run klar. inga db-andringar. (anvand --apply --bekrafta 124)
```

Inget skrevs mot Neon (`skriv()` kallas aldrig när `--apply` saknas). Ingen svit körd (enligt spec). dryrun. Status: OK.

## II — granska

STATUS.md 385 överst, session 381 flyttad till `docs/status_arkiv.md` (överst). `Senast uppdaterad: 2026-11-04 (session 385)`.

`bash scripts/k.sh wc -c STATUS.md docs/status_arkiv.md CLAUDE.md`:

```
   15452 STATUS.md
  998224 docs/status_arkiv.md
   29994 CLAUDE.md
 1043670 total
```

`bash scripts/k.sh python3 -m pytest tests/test_docs_storlek.py -v` efter STATUS-ändringen:

```
tests/test_docs_storlek.py::test_claude_md_hogst_30000_bytes PASSED      [ 20%]
tests/test_docs_storlek.py::test_status_md_hogst_20000_bytes PASSED      [ 40%]
tests/test_docs_storlek.py::test_alla_referensfiler_finns PASSED         [ 60%]
tests/test_docs_storlek.py::test_status_md_har_minst_tre_session_rubriker PASSED [ 80%]
tests/test_docs_storlek.py::test_senast_uppdaterad_session_har_egen_rubrik PASSED [100%]
```

Commit:

```
[main b284aae] feat(session385): skriv_rokror_384 skript + dry-run
 4 files changed, 460 insertions(+), 11 deletions(-)
 create mode 100644 scripts/skriv_rokror_384.py
 create mode 100644 tests/test_skriv_rokror_384.py
```

Push till origin/main:

```
To https://github.com/MaxWallin/StartKlart.git
   0cd1642..b284aae  main -> main
```

`python3 scripts/kontrollera_integritet.py` (redovisa, rätta inte) — slutet:

```
OK : Alla verifierade produkter har verifierad_av
OK : Ingen rad har rokror_diameter_mm harroer fran ytterdiameter
KAND: 48 Contura med endast_ytterdiameter (godkant av Max 2026-10-26, forifyllt 150 mm)
OK : Inga (varumarke, modell) finns som bade eldstad och skorsten
RESULTAT: OK
```

`bash scripts/k.sh python3 scripts/spegla_docs.py`:

```
Speglat 36 filer till /Users/max/StartKlart/output/docs
```

`bash scripts/k.sh bash scripts/server.sh status` (aldrig startad i sessionen):

```
stoppad
```

`bash scripts/k.sh python3 scripts/granska.py --session 385 --bas 0cd1642d75012a568c984d4e9843fad411c8ed87`:

```
SKREV /Users/max/StartKlart/output/granskning/385.md
```

Fallna kommandon (ur `output/granskning/385.md`):

```
- 2026-11-04T09:21:11Z  exit=1
  cmd: ls output/kartlaggning_385/
  sista: ls: output/kartlaggning_385/: No such file or directory
- 2026-11-04T09:21:35Z  exit=1
  cmd: python3 output/kartlaggning_385/urval.py
  sista: PythonFinalizationError: cannot join thread at interpreter shutdown
```

Första fallna var innan `output/kartlaggning_385/` skapades (följdes direkt av `mkdir -p`). Andra fallna är psycopg_pool `ConnectionPool.__del__` på Python 3.14 vid interpretershutdown efter att SELECT-utdatan skrivits — ingen data berörd; skriptets egen logik avslutar `EXIT=0` (verifierades i nästa körning med stderr-redirect till fil). Inga produktionskommandon, inga nya tester som ersätter något, inga körmappar. granska. Status: OK.

## Förslag

- Lägga till `--seed`/liknande i `scripts/skriv_rokror_384.py` så att `--apply` kan köras mot en lokal replika först (nytta: rowcount != 1 upptäcks före skarp körning; risk: lite overhead).
- `atexit`-städning av `psycopg_pool.ConnectionPool` i `startklart.db` så att `PythonFinalizationError` inte dyker upp som "fallet kommando" när skriptet i övrigt lyckades.
- Dokumentera i `docs/ref/produktregister_dop.md` att `kalla_falt.rokror_diameter_mm` numera kan vara `'Contura 2026-11-04'` utöver `anvisning`, `dop`, `modellnamn`.

HEAD lokalt: `b284aaea0cb921cfc967cc20bbb8d3089adcfccb`
origin/main: `b284aaea0cb921cfc967cc20bbb8d3089adcfccb`
VPS: ej kontrollerad.
