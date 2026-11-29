# Session 561b — rapport

Spec: `output/spec/561b_deploy_555_560.md` (3857 B, verifierat med `wc -c`).
Max 2026-11-18 'Godkanns' (DEPLOY_GODKAND).
V (VPS-HEAD ur `output/korningar/554/rapport.md`, raden VPS) = `b2d882a`.

## AJC — forkontroll (STOPP)

Status: **STOPP** (regel 4: failed > 0 i sviten, 13 failed igen vid omkorning).
Nyckelord: passed.

### Ko-status

```
output/ko/555:  KLAR
output/ko/556:  KLAR
output/ko/557:  KLAR
output/ko/558:  KLAR
output/ko/559:  KLAR
output/ko/559b: AVBRUTEN
output/ko/560:  KLAR
```

`output/korningar/559b/rapport.md` — alla fyra delar (AIU, AIV, AIW, AIX) har `Status: OK`.

### git log b2d882a..HEAD

```
71fa5ba docs: uppdatera CLAUDE.md och STATUS.md
f4b527d En utdatamapp + DB_POOL_TIMEOUT 30 s (560)
ff220ae Skorstenshojd rester: utanpa-NVI, fallback, testrader (559b)
4419cd9 Skorstenshojd: NVI-forval tar over nock+1 (559)
ecd67ee Natt: example.com i mejl_demo_541 (557)
3257f33 Fasad: morkare tak med pannrader (556)
9046912 docs: uppdatera CLAUDE.md och STATUS.md
8a221f6 555: mejlvakt och testadresser example.com
```
Varje commit tillhor 555-560 eller `docs:`. (558 har KLAR men ingen kodcommit — endast docs sedan tidigare.)

### git diff --stat b2d882a..HEAD -- migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore data/regler/ scripts/hooks/

```
(tomt)
```

### Sviten `bash scripts/svit.sh 561b`

Slutraderna (pytest):
```
FAS A: 13 failed, 3852 passed, 9 skipped, 51 warnings in 1465.02s (0:24:25)
FAS B1: 15 failed, 59 passed, 22 warnings in 126.83s (0:02:06)
FAS B2: 2 passed in 13.64s
```

Slutraden (svit):
```
FAS A RESULTAT: passed=3852 failed=13 errors=0 skipped=9
FAS B1 RESULTAT: passed=59 failed=15 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=61 failed=15 errors=0 skipped=0
SVIT RESULTAT: passed=3913 failed=28 errors=0 skipped=9
SVIT STOPP: skipped=9 failed=28 errors=0
```

passed = 3913, jamfort med 3890: +23 (krav uppfyllt). errors = 0. skipped = 9 (< 10). **failed = 28** — tvingar omkorning per regel 4.

-rs-rader (skipped, Fas A; Fas B hade inga):
```
SKIPPED [4] tests/test_pdf_layout_370.py:260: ingen innervagg
SKIPPED [1] tests/test_kundguide_r5.py:115: qrcode-paketet installerat men ska ej användas
SKIPPED [1] tests/test_rivning_karta_238.py:240: flygbildslaget provas bara med KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_karta_238.py:256: flygbildslaget provas bara med KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_pilot_laddning_257.py:112: laddning_syns_och_doljs provas bara med KARTBAKGRUND=flygbild
SKIPPED [1] tests/test_rivning_karttext_260.py:35: session 268: HTML-default ar gratt; "gult"-texten satts dynamiskt av map.js vid KARTBAKGRUND=flygbild
```

Fas B-servern (per `scripts/svit.sh:155`) startades med `MEJL_TRANSPORT="${MEJL_TRANSPORT:-mock}" bash scripts/server.sh start KUNDFLODE=1` — inget MEJL_TRANSPORT i parent env → effektivt `mock`. `server.sh:58-59` kompletterar `MEJL_TRANSPORT=mock` nar KUNDFLODE=1 och ingen transport satts. Sviten gick igenom bada faser utan `SVIT STOPP: fas B kunde inte starta...`-raden.

### Fallna testfiler (ur Fas A + B1 FAILURES-sektionerna)

Fas A (13 tester i 7 filer):
- `tests/test_mejl_g4.py` — 3 tester: test_g4d_cr_lf_i_epost_ger_400 (503 vs 400), test_g4e_per_dygn_429 (503 vs 429), test_g4f_okand_run_id_ger_404 (503 vs 404)
- `tests/test_mejl_d4.py` — 3 tester: test_skicka_400_ej_bekraftat, test_skicka_400_ogiltig_epost, test_skicka_429_for_manga_per_arende (alla 503 vs forvantat)
- `tests/test_regelgaranti_434.py` — 1: test_sparr1_inga_okanda_regelforekomster. `startklart/generators/fasadritning.py:1704 (NVI) 'nvi-hojd kan inte beraknas for utanpaliggande '` saknas i `_kanda_forekomster.json` (ny strang fran 559b)
- `tests/test_sparr_saknad_m2m3.py` — 3: alla 503 "Mejlutskick ar inte konfigurerat" vs forvantat
- `tests/test_mejl_h5.py` — 1: test_h5a_amne_innehaller_a_med_prickar (503 vs 404)
- `tests/test_nedladdningslank_194.py` — 1: test_over_4_8_MB_ger_lank_och_inga_bilagor (503 vs 200)
- `tests/test_mejl_text_plain.py` — 1: test_forhandsvisa_och_skicka_text_plain_lika (503 vs 200)

Fas B1 (15 tester i 3 filer):
- `tests/test_mejl_kund_542.py` — 7 tester (alla 503 "Mejlutskick ar inte konfigurerat" vs 200)
- `tests/test_mejl_kund_541.py` — 7 tester (alla 503 vs 200 eller 4xx)
- `tests/test_skorsten_nock_475.py` — 1: test_playwright_dolt_falt_haller_sig_inom_reglagets_intervall_dator (kand flaky sedan 475)

### Omkorning (regel 4)

Fas A-filerna korde separat med vanlig lokal server (`bash scripts/server.sh start`, samma lage som sviten Fas A, dvs utan KUNDFLODE/MEJL_TRANSPORT):

```
$ bash scripts/k.sh python3 -m pytest tests/test_mejl_g4.py tests/test_mejl_d4.py \
      tests/test_regelgaranti_434.py tests/test_sparr_saknad_m2m3.py \
      tests/test_mejl_h5.py tests/test_nedladdningslank_194.py \
      tests/test_mejl_text_plain.py -q -rs
...
13 failed, 42 passed, 1 warning in 4.56s
```

**Alla 13 Fas A-fallna faller igen** (deterministiskt: 555:s mejlvakt kraver `MEJL_TRANSPORT in ('rest','smtp','mock')` men testerna patchar bara `MEJL_AKTIV`, och `_regelgaranti_434` saknar den nya NVI-strangen i `_kanda_forekomster.json`).

Per spec-regel (4): **STOPP — inget mot servern, bara AJG.** Fas B1-filerna (test_mejl_kund_541/542, test_skorsten_nock_475) och de krav-filer som skulle korts separat med KUNDFLODE=1 kordes inte.

### Dessa maste ga grona (ej kord — AJC STOPP fore produktion/kundflodesomgangen)

EJ KORD. Alla filer i 554 AHX + `tests/test_mejl_vakt_555.py`, `tests/test_tak_fyllning_556.py`, `tests/test_skorsten_hojd_559.py`, `tests/test_hojdreglage_449.py`, `tests/test_skorsten_nock_475.py`, `tests/test_output_dir_560.py`, `tests/test_db_pool_timeout_560.py` — korde inte eftersom AJC STOPP intraffade redan vid sviten + omkorning.

### Lokala serverloggen — 0 riktiga mejl

Servern stoppad (`bash scripts/server.sh stop`) efter omkorningen.

## AJD — deploy (EJ KORD, AJC STOPP)

EJ KORD. Spec-regeln efter AJC STOPP (regel 4): "inget mot servern, bara AJG". Inga kommandon mot servern korda. Nyckelord: migrations. (EJ KORD.)

## AJE — kontroll efter deploy (EJ KORD, AJC STOPP)

EJ KORD. Ingen deploy — ingen kontroll mot produktion. Nyckelord: e2e_prod_561b. (EJ KORD.)

## AJF — dokumenten (EJ KORD, AJC STOPP)

EJ KORD. Ingen deploy — STATUS.md/CLAUDE.md inte uppdaterade i denna session. Nyckelord: COMMITS. (EJ KORD.)

## AJG — avslut (OK)

```
$ bash scripts/k.sh python3 scripts/granska.py --session 561b --bas b2d882a
SKREV /Users/max/StartKlart/output/granskning/561b.md
```

Granskningsrapport: `output/granskning/561b.md`. SAKERHET: tom (inga traffar).
PRODUKTIONSKOMMANDON: (inga) — inga kommandon mot 89.167.47.25 korda, i enlighet med AJC STOPP.

Servern lokalt stoppad:
```
$ bash scripts/k.sh bash scripts/server.sh stop
```

Nyckelord: granska.

## Forslag

1. **555 mejlvakt bryter befintliga tester.** `startklart/routes/mejl.py:174` kraver nu `MEJL_TRANSPORT in ('rest','smtp','mock')`, men dessa tester patchar bara `MEJL_AKTIV`:
   - `tests/test_mejl_g4.py`, `tests/test_mejl_d4.py`, `tests/test_mejl_h5.py`,
     `tests/test_sparr_saknad_m2m3.py`, `tests/test_nedladdningslank_194.py`,
     `tests/test_mejl_text_plain.py`, `tests/test_mejl_kund_541.py`, `tests/test_mejl_kund_542.py`.
   Fix (ny spec): lagg `patch('startklart.routes.mejl.MEJL_TRANSPORT', 'mock')` i alla dessa test-fixturer, eller satt `MEJL_TRANSPORT=mock` i miljön nar pytest startar (Fas A). Testerna i 555 patchar MEJL_TRANSPORT korrekt — aldre tester behover samma lyft.
2. **559b regelforekomst saknas i spar-registret.** `startklart/generators/fasadritning.py:1704` har `'NVI-hojd kan inte beraknas for utanpaliggande '` som `_sparrar/kanda_forekomster.json` inte kanner till. `test_regelgaranti_434::test_sparr1_inga_okanda_regelforekomster` faller. Fix: lagg till posten i `_kanda_forekomster.json` (kraver "Regelandring godkand: ...").
3. **Spec-anpassning for Fas A mejl-tester.** svit.sh startar Fas A-servern utan `MEJL_TRANSPORT`. Antingen satt `MEJL_TRANSPORT=mock` for hela sviten (Fas A och Fas B), eller andra testerna (Forslag 1). Fortsatt deploy av 555 utan rattning av dessa stoppar framtida sviter.
4. **Spec 561b vs verklighet.** Produktion ska ha `MEJL_TRANSPORT=rest`, men pytest kan inte lita pa produktionens env. Den lokala sviten behover ha mock till stor del.

## HEAD

- HEAD lokalt: `71fa5baf7b764d2b60833ca5bf58b05527f811ec`
- origin/main: `71fa5baf7b764d2b60833ca5bf58b05527f811ec`
- VPS: EJ KORD (ingen deploy, ingen git pull mot servern — AJC STOPP).
