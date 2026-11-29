# Kort granskning session 554

## COMMITS
b2d882a docs: uppdatera CLAUDE.md och STATUS.md

## FALLNA KOMMANDON
- 2026-11-16T12:04:42Z exit=6 curl -s -o /dev/null -w %\{http_code\}\\n https://startklart.se/health
- 2026-11-16T12:09:46Z exit=1 python3 /Users/max/StartKlart/output/e2e_prod_554/kor.py
- 2026-11-16T12:11:51Z exit=1 python3 /Users/max/StartKlart/output/e2e_prod_554/kor.py
- 2026-11-16T12:13:57Z exit=1 python3 /Users/max/StartKlart/output/e2e_prod_554/kor.py
- 2026-11-16T12:14:55Z exit=1 python3 /Users/max/StartKlart/output/e2e_prod_554/kor.py
- 2026-11-16T12:16:13Z exit=1 python3 /Users/max/StartKlart/output/e2e_prod_554/kor.py
- 2026-11-16T12:17:35Z exit=1 python3 /Users/max/StartKlart/output/e2e_prod_554/kor.py

## SVITEN
- 2026-11-16T11:44:43Z  3840 passed, 9 skipped, 51 warnings in 1453.57s (0:24:13)
- 2026-11-16T11:44:48Z  3840 passed, 9 skipped, 51 warnings in 1453.57s (0:24:13)
- 2026-11-16T11:44:49Z  3840 passed, 9 skipped, 51 warnings in 1453.57s (0:24:13)
FLER AN 1 SKIPPAD

## TESTANDRINGAR
(inga)

## BORTTAGNA ELLER SKIPPADE
(inga)

## STATUS PER BETECKNING
## AHX — forkontroll (OK, 1 AVVIKELSE)
AVVIKELSE: 1 fallet test i Fas B1 (ligger utanfor undantagslistan). `tests/test_skorsten_nock_475.py::test_playwright_dolt_falt_haller_sig_inom_reglagets_intervall_dator`:
## AHY — deploy (OK, 1 AVVIKELSE)
AVVIKELSE: ingen bestandig volym for `output/kund_lankar/` eller korningsmapparna (kand sedan 536c). Inte STOPP.
## AHZ — kontroll efter deploy (OK, (h) och (k) AVVIKELSE)
AVVIKELSE: `/api/produkter/skorsten/modeller`-svaret innehaller inga dop_sha256/dop_url-falt, sa jamforelsen mot registret kan inte goras utan DB-tillgang. Hashen ar identisk med den som session 524 (g) verifierade mot registret via SELECT, vilket indikerar att filen ar oforandrad sedan dess.
## AIA — dokumenten (OK)
## AIB — avslut (OK)

## FORSLAG
1. **Dod kod Alt A** kvarstar fran 548 Forslag 1: `_SKORSTEN_FOTAVTRYCK_TAK_M = 0.50` i `startklart/generators/fasadritning.py:25` + default i `_takbelaggning_hojd`:317-318. Kraver att `tests/test_nvi3000_407.py::_exempel` far `skorsten_bredd_m` i anropet. Utok tillatna testandringar i nasta spec.
2. **Pre-existing bug i `startklart/config/__init__.py:26`** kvarstar fran 548 Forslag 2: `OUTPUT_DIR` pekar pa `startklart/output/` i stallet for repo-rotens `output/`.
3. **Volym for output** pa produktionen saknas fortfarande (kand sedan 536c AFX): `docker-compose.yml:7` har bara `volumes:`-rubriken utan bestandig mount for `output/kund_lankar/`. Reservlanken `/h/kund/<token>` forsvinner vid container-recreate.
4. **(h) sha256-check mot registret** gar inte att verifiera i e2e-skriptet utan DB-tillgang. `/api/produkter/skorsten/modeller` kan utokas med `dop_sha256` sa framtida kontroll efter deploy kan bekrafta registret via API i stallet for SELECT.
5. **(k) arende.json i zip** ingar inte i kundens zip (bara PDF+kundguide). Om det ska finnas dar: komplettera `startklart/mejl/upload.py`/`zip`-byggarna. Annars: strykning fran kommande spec-krav.
