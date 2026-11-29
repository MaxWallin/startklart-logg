# Session 575 — Deploy av 572, 572b, 574, 574b (Sollentuna, Jarfalla, Lidingo i piloten; planritning: rod cirkel bort i forhandsvisningen, Innervagg-etikett utanfor, alltid PDF med rubrik i vald skala)

Spec `output/spec/575_deploy_572_574b.md` (3615 B). Max DEPLOY_GODKAND i prompten. Bas V = `ed078f4` (raden VPS i output/korningar/573/rapport.md).

## AOT — forkontroll

**STOPP** — SVIT RESULTAT: passed=4073 failed=2; test_cacheversion_519 failar deterministiskt bade i sviten och vid omkorning (session 574 andrade `static/js/eldstad.js` 2026-11-20 men bumpade inte `?v=` i `static/index.html`, som star kvar pa `20261119a`). Per STOPP-regel (554 AHX punkt 4): fallen testfil som faller igen vid omkorning = STOPP, inget mot servern, bara AOX. AOU/AOV/AOW kors darfor inte.

- **Koen (orsaksbakgrund):**
```
output/ko/572/KLAR  (rapport.md: SAMLAT: STOPP, slutford i 572b - godkand per spec)
output/ko/572b/KLAR (rapport.md: SAMLAT: OK)
output/ko/574/KLAR  (rapport.md: SAMLAT: OK)
output/ko/574b/KLAR (rapport.md: SAMLAT: OK)
```
- **git log --oneline V..HEAD (V=ed078f4):**
```
314703b Planritning: rubrik med vald skala (574b)
3d72146 Planritning: cirkel bort, Innervagg-etikett utanfor, alltid PDF (574)
62ad37a Tester: pilotlistor 8 kommuner (572b)
07aa286 Kommunprofiler steg 2: Sollentuna, Jarfalla, Lidingo (572)
```
Alla 4 commits tillhor 572/572b/574/574b (inga docs-commits mellan V och HEAD).
- **git diff --stat V..HEAD -- migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore data/regler/ scripts/hooks/:**
```
(tomt)
```
- **Sviten:** `bash scripts/svit.sh 575` (pgrep tomt fore start; en 'FAS A START' i loggen).
```
SVIT MEJL_TRANSPORT=mock
FAS A RESULTAT: passed=3997 failed=2 errors=0 skipped=9
FAS B1 RESULTAT: passed=74 failed=0 errors=0 skipped=0
FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
FAS B RESULTAT: passed=76 failed=0 errors=0 skipped=0
SVIT RESULTAT: passed=4073 failed=2 errors=0 skipped=9
SVIT STOPP: skipped=9 failed=2 errors=0
```
passed 4073 > 3930, skipped 9 (<=10), failed 2 (>0).
- **Fallna tester i fas A:**
```
tests/test_etiketter_overlapp_362.py::test_iphone_oinzoomat_vast_doljer_innervagg  (kant instabil, far ga gront pa omkorning max 2)
tests/test_cacheversion_519.py::test_v_nyare_an_senaste_js_css_commit
  AssertionError: cacheversion 20261119 ar aldre an senaste js/css-commit 20261120
  assert '20261119' >= '20261120'
```
- **Omkorning av fallna testfiler (lokal server, MEJL_TRANSPORT=mock, samma lage som sviten):**
```
MEJL_TRANSPORT=mock python3 -m pytest tests/test_cacheversion_519.py tests/test_etiketter_overlapp_362.py -q -rs
...
tests/test_cacheversion_519.py:46: AssertionError
1 failed, 5 passed in 51.25s
```
`test_etiketter_overlapp_362` passerade pa omkorning (AVVIKELSE, tillaten per spec). `test_cacheversion_519::test_v_nyare_an_senaste_js_css_commit` fortsatter falla deterministiskt — enligt spec = STOPP.

Status: **STOPP**. Nyckelord: passed.

## AOU — deploy

**EJ KÖRD** — AOT STOPP (test_cacheversion_519). Per spec regler: inget mot servern efter STOPP, bara AOX. Ingen SSH, ingen tagg, ingen build.

## AOV — kontroll efter deploy

**EJ KÖRD** — AOT STOPP. Ingen requests mot produktion, inga renderingar, inga e2e-skript.

## AOW — dokumenten

**EJ KÖRD** — AOT STOPP. Rapport.md (denna fil) skrivs; STATUS.md och CLAUDE.md uppdateras inte med deploy-info (ingen deploy gjord). Ingen `ssh git pull` mot VPS — VPS-HEAD oforandrad fran 573-rapporten (`ed078f4`, bara docs). Produktion fortsatter kora commit `832b109` (deploy 573).

## AOX — avslut

- Se nedan. Granska kors mot bas V (`ed078f4`).

Nyckelord: granska.

## Förslag

- **Rot till STOPP:** Session 574 (`3d72146`, 2026-11-20) andrade `static/js/eldstad.js` (rod cirkel bort) och `static/index.html` (Innervagg-etikett, alltid PDF) utan att bumpa `?v=20261119a` -> `20261120a` (eller senare). `tests/test_cacheversion_519.py::test_v_nyare_an_senaste_js_css_commit` fangade det, men 574-koen stangdes med SAMLAT: OK anda. Tva mojliga rattningar: (a) en ny session 575 (eller 574c) som bumpar `?v=` i hela `static/index.html` till `20261120a` plus bevisrad i test — da kan deploy gora om; (b) enbart rattning av 575 omfang: bumpa `?v=` och vara klar. Alternativ (a) rekommenderas eftersom 574:s js-andring annars sitter kvar med samma cache-nyckel for kunder i produktion aven efter deploy.
- **Framtida:** Lagga `test_cacheversion_519` som obligatorisk pre-commit-hook pa alla commits som ror `static/js/` eller `static/css/` — da fangas det i 574 i stallet for i 575.

## HEAD

- HEAD lokalt (main): `314703b`.
- origin/main: `314703b`.
- VPS: ej kontrollerad (AOW ej kord; VPS-HEAD oforandrad fran 573-rapporten `ed078f4`, bara docs efter commit `832b109` som produktionen kor).
