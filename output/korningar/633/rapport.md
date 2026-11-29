# Session 633 — Deploy av 631, 632, 632b (kopieringsskydd steg 1 del A+B)

Max 'DEPLOY_GODKAND' i chatten. Specen `output/spec/633_deploy_skydd_631_632b.md` (3917 B, kontrollerad).

Loggkrav: ja. Nyckelordskrav: ja. Granskningskrav: ja.

Serverns HEAD V = `d9baa85` (ur output/korningar/625/rapport.md). HEAD vid start lokalt = origin/main = `862e549`.

## AYF — forkontroll — STOPP

- `git log --oneline d9baa85..HEAD` = 8 commits, alla ar 627/627b/628/631/632/632b (bakgrunden tillater dessa):
  ```
  862e549 Skydd 632b: tak-undantag for e2e
  ffc360d Skydd 632 AXW: tak per pilotkod (40 gen/dygn, 12 kommuner/dygn, 429 i eldstad.js)
  6f8657d Skydd 632 AXV: kommunkrav-vitlista (bara fasad*-nycklar till klient, _grund 404)
  ce13f2d Skordare 631 AXS: kod-id i PDF (contextvar + generatorer)
  6685b1a Skordare 631 AXR: sparlogg per generering
  e40cc41 Skordare 631 AXQ: pilotsparr pa oppna routes
  34fc6fa Skordare 627b: innehallskontroll alla vagar + avvisning filtyper/vagar
  0d3cb2e Skordare 3b: gzip-sitemaps, robots per URL, WebSearch-vag, 0114 (627)
  ```
- `git diff --stat d9baa85..HEAD -- migrations/ requirements.txt docker-compose.yml Dockerfile .dockerignore data/regler/ scripts/hooks/`:
  ```
  (tomt)
  ```
- `output/ko/632b/`: `KLAR` finns; `output/korningar/632b/rapport.md` sista raden = `SAMLAT` (OK).
- `bash scripts/svit.sh 633` (EXAKT EN GANG, PID 7609, /tmp/svit_633.log):
  ```
  FAS A RESULTAT: passed=4240 failed=20 errors=0 skipped=10
  FAS B1 RESULTAT: passed=55 failed=19 errors=0 skipped=0
  FAS B2 RESULTAT: passed=2 failed=0 errors=0 skipped=0
  FAS B RESULTAT: passed=57 failed=19 errors=0 skipped=0
  SVIT RESULTAT: passed=4297 failed=39 errors=0 skipped=10
  SVIT STOPP: skipped=10 failed=39 errors=0
  ```
- STOPP-regeln (passed >= 4300 OCH (failed == 0 ELLER failed <= 2 med 362/475)): INTE uppfylld.
  - Forvantat: passed >= 4300, failed == 0 (eller <= 2 i tests/test_etiketter_overlapp_362.py / tests/test_skorsten_nock_475.py)
  - Fick: passed=4297 (3 for lite), failed=39, inga ar 362 eller 475.
- Dominerande felmonster: 25 av 39 fall ger `422 {"detail":[{"type":"missing","loc":["query","request"],...}]}` fran mejl/kundflode-endpoints (sannolikt bruten Request-signatur efter 631 AXQ pilotsparr). Daremot ar detta ej undersokt vidare (Fel: redovisa, ratta inte).
- Fallna testfiler:
  ```
  tests/test_mejl_g4.py (3 fall), tests/test_mejl_d4.py (5),
  tests/test_kundflode.py (1), tests/test_sparr_saknad_m2m3.py (3),
  tests/test_mejl_h5.py (1), tests/test_mejl_vakt_555.py (4),
  tests/test_cacheversion_519.py (1), tests/test_mejl_text_plain.py (1),
  tests/test_nedladdningslank_194.py (1), tests/test_mejl_kund_541.py (10),
  tests/test_mejl_kund_542.py (10), tests/test_amne_548.py (2)
  ```
  Summa 42 radmarkoringar, 39 unika fall (test_amne_548.py:142 pa tva parameteriseringar), 25 ger "query.request Field required".
- `tests/test_cacheversion_519.py:46`: `cacheversion 20261123 ar aldre an senaste js/css-commit 20261125` — static/index.html ej uppdaterad fore deploy.
- Ingen separat gron-korning gjord (huvudregelns STOPP forhindrar deploy).

Status: STOPP (AYF — sviten uppfyller inte kravet, passed=4297 < 4300 och failed=39 > 2 med tester utanfor 362/475).

Nyckelord: passed.

## AYG — miljo och deploy — EJ KORD (AYF STOPP, inget mot servern)

Status: EJ KORD (AYF STOPP). Nyckelord: migrations.

## AYH — kontroll efter deploy — EJ KORD (AYF STOPP, inget mot servern)

Status: EJ KORD (AYF STOPP). Nyckelord: e2e_prod_633.

## AYI — dokumenten

- STATUS.md uppdaterad med Session 633 (STOPP i AYF). Ingen deploy. SPAR_SALT och TAK_UNDANTAG ej satta pa servern (AYG ej kord).
- Inget pa servern andrat. HEAD lokalt/origin oandrat sedan 632b.

Status: OK (dokument uppdaterade). Nyckelord: COMMITS.

## AYJ — avslut

- `scripts/granska.py --session 633 --bas d9baa85` kord.

Status: OK. Nyckelord: granska.

## Forslag

- Rotorsak till 25 "query.request Field required" bor utredas i 631 AXQ (startklart/routes). Sannolik orsak: `request: Request`-parameter utan `from fastapi import Request` eller med dubbel-import. Pafallande att bade kundflode- och mejl-endpoints paverkas → centralt stalle (middleware eller dependency).
- `test_cacheversion_519` blockerar deploy sa lange static/index.html:s `?v=20261123` inte bumpas efter senaste JS/CSS-commit (20261125). Bump i egen patch fore nasta deploy.
- Fallna tester bor rattas i en separat session fore ny deploy av skyddet.

## HEAD

- HEAD lokalt: `e87cc3e` (efter docs: uppdatera CLAUDE.md och STATUS.md)
- origin/main: `e87cc3e`
- VPS: ej kontrollerad (AYG/AYI-server-git-pull ej korda, AYF STOPP)
