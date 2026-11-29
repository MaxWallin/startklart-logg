# Session 552 — Deploy av 548 (skorstenshojd: matpunkt = verklig bredd + kundmejlets amne med fastighet)

Spec: `output/spec/552_deploy_matpunkt_amne.md` (6119 bytes, OK).
V (VPS-HEAD ur `output/korningar/545/rapport.md`): `2c43388`.

## AHQ — forkontroll

### Ko-mappar (545, 548)
```
$ ls output/ko/545 output/ko/548
output/ko/545:
DEPLOY_GODKAND.anvand  KLAR  KOR  PAGAR  fortsatt.md  prompt.md
output/ko/548:
KLAR  KOR  PAGAR  fortsatt.md  prompt.md
```
Bada har `KLAR`. OK.

### 548-rapportens sista rad
```
$ tail -1 output/korningar/548/rapport.md
SAMLAT: OK
```
OK.

### git log --oneline 2c43388..HEAD
```
d6aad67 551: vack Neon fore server.sh/svit.sh startar servern
9423e96 docs: uppdatera CLAUDE.md och STATUS.md
09d6e49 548: matpunkt = verklig bredd + kundmejlets amne med fastighet
63ad66a docs: uppdatera CLAUDE.md och STATUS.md
```
Varje commit tillhor 548 eller 551 eller ar 'docs:'. OK.

### git diff --stat 2c43388..HEAD -- migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore data/regler/ scripts/hooks/
```
(tomt)
```
OK.

### Svit (bash scripts/svit.sh 552)
```
FAS A RESULTAT: passed=3839 failed=1 errors=0 skipped=9
FAS B1 RESULTAT: passed=70 failed=4 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=72 failed=4 errors=0 skipped=0
SVIT RESULTAT: passed=3911 failed=5 errors=0 skipped=9
SVIT STOPP: skipped=9 failed=5 errors=0
```
passed=3911 vs krav >=3890: OK.
skipped=9 vs krav <=10: OK.
errors=0: OK.
failed=5 > 0: tillampar stopp-regel (4) — kor VARJE fallen testfil om en gang med lokal server i samma lage som sviten.

### Fallna testfiler (fran svitloggen)
- Fas A: `tests/test_steg3_355.py::test_drag_mot_vagg_stannar_innanfor_innerlinjen` (undantag per spec, max 2)
- Fas B1 (KUNDFLODE=1): `tests/test_mejl_kund_542.py::test_k_riktigt_generate_lokal_server`
- Fas B1 (KUNDFLODE=1): `tests/test_skorsten_nock_475.py::test_playwright_dolt_falt_haller_sig_inom_reglagets_intervall_dator`
- Fas B1 (KUNDFLODE=1): `tests/test_amne_548.py::test_amne_med_fastighet`
- Fas B1 (KUNDFLODE=1): `tests/test_amne_548.py::test_amne_utan_fastighet`

### Omkorning 1: test_steg3_355 (lokal server, utan KUNDFLODE)
```
$ bash scripts/k.sh python3 -m pytest tests/test_steg3_355.py -rs
tests/test_steg3_355.py ...........                                      [100%]
======================== 11 passed in 153.51s (0:02:33) ========================
```
GRONT vid omkorning (undantag — AVVIKELSE, inte STOPP).

### Omkorning 2: test_skorsten_nock_475 (lokal server, KUNDFLODE=1)
```
$ bash scripts/k.sh python3 -m pytest tests/test_skorsten_nock_475.py -rs
tests/test_skorsten_nock_475.py ...                                      [100%]
============================== 3 passed in 52.54s ==============================
```
GRONT vid omkorning (AVVIKELSE, inte STOPP).

### Omkorning 3: test_mejl_kund_542 + test_amne_548 (lokal server, KUNDFLODE=1, MEJL_TRANSPORT=mock)
```
$ bash scripts/k.sh env MEJL_TRANSPORT=mock python3 -m pytest tests/test_mejl_kund_542.py tests/test_amne_548.py -rs
tests/test_mejl_kund_542.py:473: AssertionError
  senaste kund_*.eml ar for gammal: /Users/max/StartKlart/output/mock_mejl/kund_20261116T073354_834493.eml
tests/test_amne_548.py:159: AssertionError  (test_amne_med_fastighet: 'ingen kund_*.eml efter ...')
tests/test_amne_548.py:186: AssertionError  (test_amne_utan_fastighet: 'ingen kund_*.eml i ...')
=================== 3 failed, 8 passed, 1 warning in 29.15s ====================
```
FORTSATT FALLNA vid omkorning: tillampar stopp-regel (4) — **STOPP, inget mot servern, bara AHU.**

**Status: STOPP** (test_mejl_kund_542 + test_amne_548 fortsatte falla vid omkorning).
Nyckelord: passed.

## AHR — deploy

**EJ KORD** — STOPP i AHQ (stopp-regel (4): fallna testfiler blev inte grona vid omkorning).

## AHS — kontroll efter deploy

**EJ KORD** — STOPP i AHQ.

## AHT — dokumenten

**EJ KORD** — STOPP i AHQ (inget deployas, inga docs-commits mot servern).

## AHU — avslut

### Granskning
```
$ bash scripts/k.sh python3 scripts/granska.py --session 552 --bas 2c43388
SKREV /Users/max/StartKlart/output/granskning/552.md
```
Granskningsrapport: `output/granskning/552.md` (5666 bytes).

### Lokal server stoppad
```
$ bash scripts/k.sh bash scripts/server.sh stop
(stoppad)
```

Inga produktionskommando-forsok utanfor prompten. Mejl: inga.
Nyckelord: granska.

## Forslag

- **Rotorsak kund_*.eml-fallen (542/548):** Testerna soker ny `kund_*.eml` i `output/mock_mejl/` efter en API-genererad skickning, men hittar bara den gamla filen fran 2026-11-16 07:33 UTC. 545-rapportens AHU-avsnitt (sist i 545) har redan dokumenterat samma rotorsak: `startklart/config/__init__.py:26` satter `_SRC = dirname(abspath(__file__))` i paket-subdir `startklart/config/`, sa `OUTPUT_DIR = _SRC/../output` = `startklart/output/`, medan `startklart/mejl/utskick.py:83-85` skriver mock-mejl till `startklart/../../output/mock_mejl/` = repo-rotens `output/mock_mejl/`. `_run_dir_for` i testerna och API:et letar pa olika platser. Ratta `OUTPUT_DIR = os.path.join(_SRC, '..', '..', 'output')`. (Max avgor; 545 Forslag punkt 2.)
- Kor omkorningen av 552-deployen nar OUTPUT_DIR-buggen ar fixad och de tre testerna gar grona i sviten.
- `test_skorsten_nock_475` + `test_steg3_355` gick grona vid andra forsoket — fortsatt instabila under belastning, men inte blockerande.
- Eventuellt lagga till `test_mejl_kund_542` och `test_amne_548` i den sektion med kanda instabila undantag (som 362/355/463) sa framtida deployer i sviten slipper direktstopp — men bara efter OUTPUT_DIR-fixen, annars dolls en riktig bugg.

## HEAD

- Lokalt: `d6aad67`
- origin/main: `d6aad67`
- VPS: `2c43388` (ingen deploy gjord — STOPP i AHQ)
